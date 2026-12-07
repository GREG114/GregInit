"""校验 MOD 数据：JSONC 语法、_id 重复、图片资源引用、_data 等级数。

用法: & $env:MIMO_PYTHON lint.py [mod根目录]   (不带参数默认脚本所在目录)
退出码 0 = 没有问题。
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1
                       else os.path.dirname(os.path.abspath(__file__)))

PROBLEMS = []
WARNINGS = []
_WARN_SEEN = set()


def problem(path, msg):
    PROBLEMS.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def warn(path, msg):
    key = (os.path.relpath(path, ROOT), msg)
    if key not in _WARN_SEEN:
        _WARN_SEEN.add(key)
        WARNINGS.append(f"{os.path.relpath(path, ROOT)}: {msg}")


# 游戏反序列化 schema（从 Assembly-CSharp.dll 的 SoulsGame.Json_* 类反射导出）
XOBJ = {'_id', '_name', '_desc', '_pfb', '_img', '_cardImg', '_cardBg', '_imgFaceR',
        '_colorHue', '_spine', '_trueName', '_sort', '_tag', '_weight', '_powerCost',
        '_showSize', '_colSize', '_equipType', '_data', '_sndType', '_snd', '_rtData',
        '_reAction', '_skills', '_initSkills', '_ai', '_ai1', '_ai2', '_initCardsGrp',
        '_campSkillDesc', '_campSkillFail', '_campSkillCmd', '_initGender', '_initPersonality',
        '_initAge', '_initAgeMax', '_initFeatures', '_idleMove', '_sndData',
        'rName', 'rDesc', 'rWikiTips', 'rMaxLv', 'rTagMatchHero', 'rTagMatchUnit',
        'rTagMatchMon', 'rSndData'}
SKILL = {'id', 'name', 'desc', 'tag', 'screenFx', 'fxCast', 'fx', 'fxHit', 'fxKeep',
         'fxEnd', 'fxStart', 'snd', 'castType', 'data', 'exData', 'hintType', 'wikiTips',
         'ani', 'camShake', 'objMod', 'buffs', '_rtData', '_rtObjMod', '_rtBuffs', '_rtExData',
         '_rtAniData', '_rtCamShakeData', '_fxData', '_sndData', 'rName', 'rDesc', 'rExData',
         'rAniData', 'rCamShakeData', 'rFx', 'rFxCast', 'rFxHit', 'rFxKeep', 'rFxEnd',
         'rFxStart', 'rSndData', 'rMaxLv'}
ROOF = {'_id', '_name', '_desc', '_tag', '_weight', '_lvCmds', '_attachSkills',
        '_attachCardSkills', 'rName', 'rDesc'}
QUEST = {'_id', '_name', '_desc', '_bgm', '_tag', '_weight', '_gameLv', '_only1', '_timeOut',
         '_noGiveUp', '_dungeon', '_reward', '_condition', '_check', '_cmdEnd', '_cmdFail',
         '_monNumRand', '_eliteNumRand', '_monPosRand', '_monList', '_troops', '_monDrop',
         '_eliteDrop', '_bossDrop', '_goldGround', '_commonItems', '_rareItems', '_chest',
         '_chestItems0', '_chestItems1', '_chestItems2', '_defBg', '_collectItems',
         '_pathFeatureRate', '_roomFeatureRate', '_bossFeatureRate', 'rName', 'rDesc'}
SCHEMA_DIRS = {'character': XOBJ, 'monster': XOBJ, 'roomFeature': ROOF, 'quest': QUEST}
SKILL_LIST_KEYS = {'_skills', '_initSkills', '_attachSkills', '_attachCardSkills'}


def clean_jsonc(text):
    """剥掉 // 与 /* */ 注释(跳过字符串内容)，再去掉尾逗号。"""
    out = []
    i, n, in_str = 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == '\\' and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
        elif c == '/' and i + 1 < n and text[i + 1] == '/':
            while i < n and text[i] != '\n':
                i += 1
            continue
        elif c == '/' and i + 1 < n and text[i + 1] == '*':
            j = text.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        out.append(c)
        i += 1
    return re.sub(r',(\s*[}\]])', r'\1', ''.join(out))


def parse(path):
    with open(path, encoding='utf-8') as f:
        raw = f.read()
    cleaned = clean_jsonc(raw)
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e1:
        pass
    # event/quest 文件是「多个 JSON 数组用逗号分隔」的顶层序列
    dec = json.JSONDecoder()
    idx, values, n = 0, [], len(cleaned)
    try:
        while idx < n:
            while idx < n and cleaned[idx] in ' \t\r\n,':
                idx += 1
            if idx >= n:
                break
            obj, idx = dec.raw_decode(cleaned, idx)
            values.append(obj)
    except json.JSONDecodeError:
        problem(path, f"去掉注释/尾逗号后仍不合法: {e1}")
        return None
    return values


def check_unit(obj, path):
    data = obj.get('_data')
    if data is not None:
        n = len(data) if isinstance(data, list) else -1
        if n != 5:
            problem(path, f"_id={obj.get('_id')} 的 _data 应为5级数组, 实际 {n if n >= 0 else type(data).__name__}")
    for key in ('_img', '_cardImg'):
        ref = obj.get(key)
        if isinstance(ref, str) and ref.lower().endswith('.png') \
                and not os.path.isfile(os.path.join(ROOT, ref.replace('/', os.sep))):
            problem(path, f"_id={obj.get('_id')} 的 {key} 资源不存在: {ref}")


def walk(node, path, schema=None):
    if isinstance(node, dict):
        if '_id' in node:
            IDS.setdefault(node['_id'], []).append(path)
            check_unit(node, path)
        if schema is not None:
            for k in node:
                if k not in schema:
                    warn(path, f"未知字段 {k}（游戏会忽略，疑似拼写错误）")
        for k, v in node.items():
            child = SKILL if k in SKILL_LIST_KEYS else schema
            walk(v, path, child)
    elif isinstance(node, list):
        for v in node:
            walk(v, path, schema)


IDS = {}
files = []
for pattern in ('character/*.json', 'monster/*.json', 'item/*.json',
                'roomFeature/*.json', 'skillCard/*.json', 'trueName/*.json',
                'quest/*.txt', 'event/*.txt'):
    files += sorted(glob.glob(os.path.join(ROOT, pattern)))
files.append(os.path.join(ROOT, 'modInfo'))

for path in files:
    if os.path.isfile(path):
        d = os.path.basename(os.path.dirname(path))
        walk(parse(path), path, SCHEMA_DIRS.get(d))

for id_, locs in IDS.items():
    if len(locs) > 1:
        names = ', '.join(os.path.relpath(p, ROOT) for p in locs)
        problem(locs[0], f"_id 重复: {id_} 出现在 {names}")

print(f"扫描 {len(files)} 个文件, {len(IDS)} 个 _id")
if WARNINGS:
    for w in WARNINGS:
        print('  [警告] ' + w)
if PROBLEMS:
    for p in PROBLEMS:
        print('  ' + p)
    print(f"共 {len(PROBLEMS)} 个问题")
    sys.exit(1)

# 语义校验（buff/castType/data/音效等 token 对照原版词表）
import subprocess
sema = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lint_sema.py')
r = subprocess.run([sys.executable, sema, ROOT], capture_output=True, text=True,
                   encoding='utf-8', errors='replace')
print(r.stdout, end='')
if r.stderr:
    print(r.stderr, end='')
print("没有问题" if not WARNINGS else "无硬问题（警告见上）")
sys.exit(r.returncode)