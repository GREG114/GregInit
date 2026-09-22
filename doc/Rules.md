# 漂流佣兵 MOD 开发规则

## 项目概述

漂流佣兵 (Wander Hero) — 回合制战术卡牌RPG。当前项目为 GregInit MOD，用于研究游戏数据结构并创建自定义角色、佣兵和敌人。

## 参考文档

| 文件 | 用途 |
|------|------|
| `doc/漂流佣兵MOD完全数据手册.md` | 完整数据参考（TAG体系、数值曲线、技能系统、JSON模板） |
| `doc/交接上下文.md` | 项目交接上下文（已完成工作、数据来源、关键发现） |
| `doc/更新日志.md` | 最近更新

## 核心数据结构

- **所有 MOD 数据使用 JSON 格式**，不是 Unity YAML
- 数据源: `Cfg_XObj.asset` (250条目) → 提取为 `character.json`
- 中文翻译: `ChineseSimplified.asset` → 用于显示名称对照
- MOD 注释文件位于 `C:\Data\漂流佣兵mod\Template\2-doc\` 下

## 文件结构

```
GregInit/
├── character/    # 角色JSON定义（英雄、佣兵）
├── monster/      # 敌人JSON定义
├── dungeon/      # 地牢配置
├── event/        # 事件配置
├── quest/        # 任务配置
├── textMsg/      # 文本消息
├── trueName/     # 称号配置
├── rmbMenu/      # 右键菜单
├── roomFeature/  # 房间特性
├── GregRes/      # 资源文件（图片、音频等）
├── doc/          # 文档
├── modInfo       # MOD信息文件
├── dbg           # 调试文件
└── dbg.py        # 调试脚本
```

## 开发规则

### 语言

- 所有用户面向的输出使用中文
- 代码注释、JSON字段名保持英文（与游戏一致）

### 角色/敌人创建规范

1. **TAG 必须正确** — 第一个 TAG 是主分类 (hero/mon/unit0/1/2/boss/summon)，随后是职业定位 (melee/guard/range/aoe/assist)
2. **_data 数组** — 5个等级的数据字符串，HP每级翻倍 (×2)
3. **_id 命名约定**:
   - 同伴: `hero_名字` (如 hero_myra)
   - 佣兵: `zaku_职业_武器` 或 `unit_职业_名称`
   - 敌人: `mon_种族+数字` (如 mon_goblin1)
   - Boss: `boss_名称`
4. **图片资源** — MOD 资源文件需带完整扩展名 (如 `xxx.png`)
5. **资源路径** — 图片放在 `GregRes/` 目录下

### 数值设计速查

| 角色类型 | HP基础 | 格挡基础 | zoc |
|----------|--------|----------|-----|
| 近战(melee) | 100 | 3 | 480 |
| 防御(guard) | 120 | 6 | 480 |
| 远程(range) | 60 | 2 | 480 |
| 法师(aoe) | 40 | 2 | 480 |
| 辅助(assist) | 60 | 2 | 480 |
| 初级佣兵(unit0) | 9-18 | 2-4 | 90-160 |
| 中级佣兵(unit1) | 12-36 | 3-7 | 90-160 |
| 高级佣兵(unit2) | 18-54 | 4-9 | 90-160 |

### 敌人 powerCost 参考

- 1 = 最弱杂兵
- 3 = 精英怪
- 10 = 超强精英

### 技能系统要点

- 技能触发 (castType): `cast`, `objHit`, `objKill`, `newTurn`, `objEnter`, `cardUse` 等
- 技能数据类型: `charge`(冲锋), `castDir`(方向投射), `castPos`(位置投射), `buff`(增益), `summon`(召唤)
- Boss 拥有 8-11 个技能，普通角色 2-4 个
- 敌人 _A/_B 变体与基础版共享相同属性，仅技能不同

### 音频资源

- MOD 音频文件放在 `GregRes/CV/` 目录
- 音效格式: `enter`, `atk`, `hit`, `die` 等状态
- CV 类型: 女性 FCS1~27, 男性 MCS1~16

## 已知游戏机制

- 8大敌人类别: goblin, seaCreature, wild, bug, orc, skeleton, chaos, golem
- 每个种族有基础 + _A/_B 变体（共享属性，技能不同）
- TAG 联动系统: `um`/`ug`/`ur`/`uao`/`uas` 对应佣兵系遗物
- 特殊 TAG: `leader`(主角职业), `elite`(精英), `zaku`(杂兵), `hide`(隐藏), `blessed`(不死亡)
