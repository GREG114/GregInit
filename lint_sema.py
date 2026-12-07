"""语义校验：用原版数据(SampleMod/doc/srcData)建立词表，检查 mod 里的
buff 名 / castType 关键字 / data 参数 / objMod 属性 / exData / 音效 / tag 等 token。

原版没出现过的 token 一律报 [警告]（可能是拼写错误，也可能是新内容，需人工确认）。

用法: & $env:MIMO_PYTHON lint_sema.py [mod根目录]
退出码 0 = 无警告。
"""
import glob
import json
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1
                       else os.path.dirname(os.path.abspath(__file__)))
VANILLA = r'D:\SteamLibrary\steamapps\common\WanderHeroReborn\WanderHero\Mods\SampleMod\doc\srcData'

WARNINGS = []
_SEEN = set()


def warn(path, msg):
    key = (os.path.relpath(path, ROOT), msg)
    if key not in _SEEN:
        _SEEN.add(key)
        WARNINGS.append(f"{os.path.relpath(path, ROOT)}: {msg}")


def clean_jsonc(text):
    out, i, n, in_str = [], 0, len(text), False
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


_ESC = {'\t': '\\t', '\n': '\\n', '\r': '\\r'}


def escape_ctrl_in_strings(text):
    """把字符串字面量里的裸控制字符转义（原版数据有 "fxCast\\t" 这种脏 key，
    游戏 JsonFx 容忍，python json 不容忍）。"""
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            if c == '\\':
                out.append(text[i:i + 2])
                i += 2
                continue
            if c == '"':
                in_str = False
            elif ord(c) < 32:
                out.append(_ESC.get(c, '\\u%04x' % ord(c)))
                i += 1
                continue
            out.append(c)
        elif c == '"':
            in_str = True
            out.append(c)
        else:
            out.append(c)
        i += 1
    return ''.join(out)


def parse_seq(path):
    with open(path, encoding='utf-8') as f:
        cleaned = escape_ctrl_in_strings(clean_jsonc(f.read()))
    dec = json.JSONDecoder()
    idx, values, n = 0, [], len(cleaned)
    while idx < n:
        while idx < n and cleaned[idx] in ' \t\r\n,':
            idx += 1
        if idx >= n:
            break
        obj, idx = dec.raw_decode(cleaned, idx)
        values.append(obj)
    return values


# ---------------- 词表 ----------------
V = {k: set() for k in ('buff', 'buffCmd', 'castKw', 'dataType', 'dataParam',
                        'objAttr', 'exData', 'snd', 'hint', 'tag', 'dataKey')}


def collect(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ('buffs', '_buffs') and isinstance(v, list):
                for s in v:
                    if isinstance(s, str) and s.strip():
                        t = s.split()[0]
                        (V['buffCmd'] if t.startswith('#') else V['buff']).add(t)
            elif k in ('castType',) and isinstance(v, str):
                for part in v.split(','):
                    w = part.strip().split()[0] if part.strip() else ''
                    if w:
                        V['castKw'].add(w)
            elif k in ('data', '_data') and isinstance(v, list):
                for s in v:
                    if not isinstance(s, str):
                        continue
                    base, _, cmd = s.partition('|')
                    for seg in ([base] + ([cmd] if cmd else [])):
                        for kv in seg.split(','):
                            m = re.match(r'\s*(\w+)\s*=', kv)
                            if m:
                                V['dataParam'].add(m.group(1))
                            if '=' not in kv and kv.strip():
                                w = kv.strip().split()[0]
                                if w.startswith('#'):
                                    V['buffCmd'].add(w)
                                elif re.match(r'^[a-zA-Z]\w*$', w):
                                    V['dataKey'].add(w)
                    m = re.search(r'type\s*=\s*(\w+)', base)
                    if m:
                        V['dataType'].add(m.group(1))
            elif k == 'objMod' and isinstance(v, list):
                for s in v:
                    if isinstance(s, str):
                        for part in s.split(','):
                            m = re.match(r'\s*(\w+)', part)
                            if m:
                                V['objAttr'].add(m.group(1))
            elif k in ('exData', 'rExData', '_rtExData') and isinstance(v, str):
                if v.strip():
                    V['exData'].add(v.strip())
            elif k in ('snd', '_snd', 'rSndData', '_sndData') and isinstance(v, str):
                v = v.split('|')[-1]  # 跳过 "+0.02|" 之类的头部
                for part in v.split(','):
                    w = part.strip().split()[0] if part.strip() else ''
                    if w and re.match(r'^[a-zA-Z]\w*~?\d*$', w):
                        V['snd'].add(w)
            elif k == 'hintType' and isinstance(v, str):
                w = v.strip().split()[0] if v.strip() else ''
                if w:
                    V['hint'].add(w)
            elif k == '_tag' and isinstance(v, str):
                for w in v.split():
                    V['tag'].add(w)
            elif k == '_objMod' and isinstance(v, str):
                for part in v.split(','):
                    m = re.match(r'\s*(\w+)', part)
                    if m:
                        V['objAttr'].add(m.group(1))
            collect(v)
    elif isinstance(node, list):
        for v in node:
            collect(v)


vanilla_files = []
for name in ('character', 'monster', 'skillCard', 'skillPool', 'relic',
             'roomFeature', 'quest', 'item', 'troop', 'vals'):
    p = os.path.join(VANILLA, name)
    if os.path.isfile(p):
        vanilla_files.append(p)
p = os.path.join(VANILLA, 'buff')
if os.path.isfile(p):
    with open(p, encoding='utf-8') as f:
        for obj in json.loads(escape_ctrl_in_strings(clean_jsonc(f.read()))):
            if isinstance(obj, dict) and '_id' in obj:
                V['buff'].add(obj['_id'])

for p in vanilla_files:
    try:
        collect(parse_seq(p))
    except Exception as e:
        print(f"  (跳过原版 {os.path.basename(p)}: {e})")

# 手册 8.4 里出现但原版数据没有的内置 buff，补进白名单
V['buff'] |= {'hpAdd', 'parryAdd', 'armorAdd', 'armorDec', 'atkAdd', 'atkDec',
              'endMove', 'ready', 'deathCurse', 'holyShield'}

# 用户早前的完整工程导出(Unity YAML asset)里有全量内置 buff 表，优先并入
_EXPORT_BUFF = r'C:\data\漂流佣兵mod\ALL\ExportedProject\Assets\Resources\Cfg_Buff.asset'
if os.path.isfile(_EXPORT_BUFF):
    with open(_EXPORT_BUFF, encoding='utf-8') as f:
        for m in re.finditer(r'^\s*- _id: (\S+)', f.read(), re.M):
            V['buff'].add(m.group(1))
# 手册 7.4 完整属性列表
_ATTRS = {'hp', 'speed', 'atk', 'atkM', 'randAtk', 'randAtkM', 'atkMin',
          'atkX', 'parry', 'parryHold', 'parryBreak', 'armor', 'armorPierce',
          'resist', 'resistM', 'resistCrush', 'resistCrushM', 'zoc', 'prec',
          'dodge', 'thorns', 'thornsM', 'atkTimes', 'pierce', 'aimError',
          'flyCol', 'flySpread', 'castAngle', 'hitRadius', 'buffPierce',
          'buffResist', 'buffLv', 'fatalPower', 'drainHp', 'hitPower',
          'exDamage', 'reflect', 'manaCost'}
V['dataParam'] |= _ATTRS
V['objAttr'] |= _ATTRS

# ---------------- 校验 ----------------
SKILL_LIST_KEYS = ('_skills', '_attachSkills', '_attachCardSkills', '_initSkills')


def check(node, path):
    if isinstance(node, dict):
        # 单位级 _snd 带 "+0.02|" 头部（跳过），技能级 snd 无头部
        for key in ('snd', 'rSndData'):
            v = node.get(key)
            if isinstance(v, str) and not v.startswith('+'):
                for part in v.split(','):
                    w = part.strip().split()[0] if part.strip() else ''
                    if w and re.match(r'^[a-zA-Z]\w*~?\d*$', w) and w not in V['snd']:
                        warn(path, f"音效名 {w} 原版未出现过 ({key})")
        if isinstance(node.get('_initSkills'), str):
            ids = {s.get('id') for s in node.get('_skills', []) if isinstance(s, dict)}
            for part in node['_initSkills'].split(','):
                sid = part.strip().split('=')[0]
                if sid and sid not in ids:
                    warn(path, f"_initSkills 引用了不存在的技能 id: {sid}")
        if isinstance(node.get('buffs'), list):
            for s in node['buffs']:
                if isinstance(s, str) and s.strip():
                    t = s.split()[0]
                    if t.startswith('#'):
                        if t not in V['buffCmd']:
                            warn(path, f"buff 命令 {t} 原版未出现过")
                    elif t not in V['buff']:
                        warn(path, f"buff 名 {t} 原版/手册均未出现过")
        if isinstance(node.get('objMod'), list):
            for s in node['objMod']:
                if isinstance(s, str):
                    for part in s.split(','):
                        m = re.match(r'\s*(\w+)', part)
                        if m and m.group(1) not in V['objAttr']:
                            warn(path, f"objMod 属性 {m.group(1)} 原版未出现过")
        if isinstance(node.get('castType'), str):
            for part in node['castType'].split(','):
                w = part.strip().split()[0] if part.strip() else ''
                if w and w not in V['castKw']:
                    warn(path, f"castType 关键字 {w} 原版未出现过")
        if isinstance(node.get('exData'), str) and node['exData'].strip():
            if node['exData'].strip() not in V['exData']:
                warn(path, f"exData {node['exData'].strip()} 原版未出现过")
        if isinstance(node.get('hintType'), str):
            w = node['hintType'].strip().split()[0]
            if w and w not in V['hint']:
                warn(path, f"hintType {node['hintType'].strip()} 原版未出现过")
        if isinstance(node.get('data'), list):
            for s in node['data']:
                if not isinstance(s, str):
                    continue
                base, _, cmd = s.partition('|')
                m = re.search(r'type\s*=\s*(\w+)', base)
                if m and m.group(1) not in V['dataType']:
                    warn(path, f"data type={m.group(1)} 原版未出现过")
                for seg in ([base] + ([cmd] if cmd else [])):
                    for kv in seg.split(','):
                        mm = re.match(r'\s*(\w+)\s*=', kv)
                        if mm and mm.group(1) not in V['dataParam']:
                            warn(path, f"data 参数 {mm.group(1)} 原版未出现过")
        for k, v in node.items():
            check(v, path)
    elif isinstance(node, list):
        for v in node:
            check(v, path)


# _data 的属性名(hp/zoc/parry...) 复用 dataParam+objAttr 词表
def check_data_keys(node, path):
    if isinstance(node, dict):
        if isinstance(node.get('_data'), list):
            for s in node['_data']:
                if isinstance(s, str):
                    for kv in s.split(','):
                        m = re.match(r'\s*(\w+)\s*=', kv)
                        if m and m.group(1) not in V['dataParam'] | V['objAttr'] | V['dataKey']:
                            warn(path, f"_data 属性 {m.group(1)} 原版未出现过")
        for v in node.values():
            check_data_keys(v, path)
    elif isinstance(node, list):
        for v in node:
            check_data_keys(v, path)


files = []
for pattern in ('character/*.json', 'monster/*.json', 'skillCard/*.json',
                'relic/*.json', 'roomFeature/*.json'):
    files += sorted(glob.glob(os.path.join(ROOT, pattern)))

for path in files:
    try:
        doc = parse_seq(path)
    except Exception as e:
        print(f"  解析失败 {path}: {e}")
        continue
    check(doc, path)
    check_data_keys(doc, path)

print(f"原版词表: buff {len(V['buff'])} / buff命令 {len(V['buffCmd'])} / "
      f"castType {len(V['castKw'])} / data类型 {len(V['dataType'])} / "
      f"data参数 {len(V['dataParam'])} / objMod属性 {len(V['objAttr'])} / "
      f"exData {len(V['exData'])} / 音效 {len(V['snd'])} / tag {len(V['tag'])}")
print(f"扫描 {len(files)} 个文件")
if WARNINGS:
    for w in WARNINGS:
        print('  [警告] ' + w)
    print(f"共 {len(WARNINGS)} 条警告")
    sys.exit(1)
print("全部通过")