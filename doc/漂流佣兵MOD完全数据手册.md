# 漂流佣兵 MOD 完全数据手册

> 基于 `Cfg_XObj.asset`（250个条目）和游戏文本数据整理
> 用途：帮助你自定义生成佣兵、角色和敌人

---

## 目录

1. [TAG体系与职业分类](#1-tag体系与职业分类)
2. [主角职业模板（5种）](#2-主角职业模板)
3. [同伴角色模板（19个）](#3-同伴角色模板)
4. [佣兵单位模板（31种）](#4-佣兵单位模板)
5. [敌人模板（含8大种族）](#5-敌人模板)
6. [Boss模板](#6-boss模板)
7. [属性数值曲线总览](#7-属性数值曲线总览)
8. [技能系统详解](#8-技能系统详解)
9. [Mod制作JSON模板](#9-mod制作json模板)
10. [装备类型参考](#10-装备类型参考)
11. [音频/音效参考](#11-音频音效参考)

---

## 1. TAG体系与职业分类

TAG是游戏的核心分类系统，决定角色定位、关联遗物、抽卡分组等。

### 1.1 主分类TAG

| TAG | 含义 | 说明 |
|-----|------|------|
| `hero` | 同伴 | 酒馆招募的角色 |
| `unit0` | 初级佣兵 | 最廉价的佣兵 |
| `unit1` | 中级佣兵 | 正规军佣兵 |
| `unit2` | 高级佣兵 | 精锐佣兵 |
| `mon` | 敌人 | 怪物/敌人 |
| `boss` | Boss | Boss敌人 |
| `summon` | 召唤物 | 召唤单位，回合结束不返回 |
| `vip` | 特殊单位 | 兽耳娘/精灵/老法师 |

### 1.2 职业定位TAG

| TAG | 含义 | 英文 | 特点 |
|-----|------|------|------|
| `melee` | 战士 | Melee | 近战输出，冲锋型 |
| `guard` | 守护者 | Guard | 防御型，格挡+反击 |
| `range` | 射手 | Range | 远程输出 |
| `aoe` | 法师 | Mage/AOE | 范围魔法攻击 |
| `assist` | 支援者 | Assist | 辅助/治疗/增益 |

### 1.3 特殊TAG

| TAG | 含义 |
|-----|------|
| `leader` | 可作为主角职业使用 |
| `elite` | 精英怪 |
| `zaku` | 杂兵（最弱级别） |
| `hide` | 隐藏（不直接显示） |
| `blessed` | 不会因战斗死亡 |
| `copyOff` | 技能不会刷到其他随机角色身上 |
| `initial` | 第一回合必定上手 |
| `keep` | 回合结束后不会弃牌 |
| `spNpc` | 月份更替时刷新到世界中 |

### 1.4 佣兵系遗物联动TAG

| TAG | 含义 |
|-----|------|
| `um` | 联动 melee 佣兵系遗物 (unit melee) |
| `ug` | 联动 guard 佣兵系遗物 (unit guard) |
| `ur` | 联动 range 佣兵系遗物 (unit range) |
| `uao` | 联动 aoe 佣兵系遗物 (unit aoe) |
| `uas` | 联动 assist 佣兵系遗物 (unit assist) |

### 1.5 种族TAG（敌人分类）

| TAG | 种族 |
|-----|------|
| `goblin` | 哥布林 |
| `seaCreature` | 海洋生物 |
| `wild` | 野兽 |
| `bug` | 虫类 |
| `orc` | 兽人 |
| `skeleton` | 骷髅/不死 |
| `chaos` | 混沌 |
| `golem` | 石像鬼 |
| `spider` | 蜘蛛 |
| `boneBeast` | 骨兽 |
| `undeadLord` | 不死领主 |
| `giant` | 巨人 |
| `ghost` | 幽灵 |
| `robot` | 机器人 |
| `darkKnight` | 黑暗骑士 |
| `bandit` | 盗贼 |
| `townGuard` | 城镇守卫 |

---

## 2. 主角职业模板

5种主角职业，每种有独特的基础数值和3个被动技能。

### 2.1 流浪战士 (hero_player_melee)

- **TAG**: `hero leader melee`
- **装备**: `2Hand mArmor ring necklace shoe helm misc`（双手武器/轻甲）
- **称号**: leaderClassMelee → "流浪战士"
- **初始卡组**: melee
- **描述**: 以猎杀魔物和讨伐山贼为生的冒险者，拥有精湛剑术和冒险经验

| 等级 | HP | 机动(ZOC) | 格挡 | 必伤 |
|------|-----|-----------|------|------|
| Lv1 | 100 | 480 | 3 | 1 |
| Lv2 | 200 | 480 | 6 | 2 |
| Lv3 | 400 | 480 | 12 | 4 |
| Lv4 | 800 | 480 | 24 | 8 |
| Lv5 | 1600 | 480 | 48 | 16 |

**技能**:
- **基础冲锋** (charge): `type = charge, atk = 6/12/24/48/96`
- **跳斩** (skill_1): 友军击中目标后跳向目标，多段斩击 `atkTimes = 3, atk = 3/6/12/24/48`
- **疾风剑技** (skill_2): 每打出2张攻击牌，追加旋风 `pierce=100, flyCol=120, atk = 4/8/16/32/64`
- **回旋飞刃** (skill_3): 移动时向周围投掷飞刃 `pierce = 2, flyCol=50, castAngle = 240, atk = 3/6/12/24/48`

**营地技能**: 下场战斗全体友军移速+20%

---

### 2.2 秩序守护者 (hero_player_guard)

- **TAG**: `hero leader guard`
- **装备**: `1Hand hArmor shield ring necklace shoe helm misc`（单手武器/重甲/盾牌）
- **称号**: leaderClassGuard → "秩序守护者"
- **描述**: 以守护秩序与公义为己任的冒险者，拥有毫不动摇的坚定信念

| 等级 | HP | 机动 | 格挡 | 必伤 | 反击 |
|------|-----|------|------|------|------|
| Lv1 | 120 | 480 | 6 | 1 | 2 |
| Lv2 | 240 | 480 | 12 | 2 | 4 |
| Lv3 | 480 | 480 | 24 | 4 | 8 |
| Lv4 | 960 | 480 | 48 | 8 | 16 |
| Lv5 | 1920 | 480 | 96 | 16 | 32 |

**技能**:
- **基础冲锋**: `type = charge, atk = 3/6/12/24/48, chargeTime = 1.35`
- **掩护** (skill_1): 进入战场的友军+格挡 `parryAdd 3/6/12/24/48`
- **格挡精通** (skill_2): 格挡+值 `parryAdd 4/8/16/32/64`
- **不屈** (skill_3): HP<50%时每回合恢复HP `hpAdd 4/8/16/32/64`

**营地技能**: 随机升级1个等级低于等于自身的持盾民兵

---

### 2.3 游击射手 (hero_player_range)

- **TAG**: `hero leader range`
- **装备**: `range lArmor ring necklace shoe helm misc`（远程武器/中甲）

| 等级 | HP | 机动 | 格挡 | 必伤 |
|------|-----|------|------|------|
| Lv1 | 60 | 480 | 2 | 1 |
| Lv2 | 120 | 480 | 4 | 2 |
| Lv3 | 240 | 480 | 8 | 4 |
| Lv4 | 480 | 480 | 16 | 8 |
| Lv5 | 960 | 480 | 32 | 16 |

**技能**:
- **基础冲锋**: `type = charge, atk = 6/12/24/48/96, chargeTime = 1.35`
- **敏锐射手** (skill_1): 向友军击中的目标追加射击 `zoc = 1600, atk = 3/6/12/24/48`
- **暗器投掷** (skill_2): 每打出3张攻击牌，获得手里剑
- **箭雨突击** (skill_3): 移动时向前方发射大量箭矢

**营地技能**: 下场战斗全体友军+3精准

---

### 2.4 旅行法师 (hero_player_aoe)

- **TAG**: `hero leader aoe`
- **装备**: `sp robe ring necklace shoe helm misc`（法器/法袍）

| 等级 | HP | 机动 | 格挡 | 必伤 |
|------|-----|------|------|------|
| Lv1 | 40 | 480 | 2 | 1 |
| Lv2 | 80 | 480 | 4 | 2 |
| Lv3 | 160 | 480 | 8 | 4 |
| Lv4 | 320 | 480 | 16 | 8 |
| Lv5 | 640 | 480 | 32 | 16 |

**技能**:
- **基础冲锋**: `type = charge, atk = 4/8/16/32/64`
- **瞬发火球** (skill_1): 向友军击中的目标发射火球
- **能量涌动** (skill_2): 每打出2张非攻击牌，攻击牌+必伤
- **天火坠落** (skill_3): 行动结束时随机在周围落下火球

**营地技能**: 下场战斗全体友军+40范围

---

### 2.5 战术专家 (hero_player_assist)

- **TAG**: `hero leader assist`
- **装备**: `sp robe ring necklace shoe helm misc`

| 等级 | HP | 机动 | 格挡 | 必伤 |
|------|-----|------|------|------|
| Lv1 | 60 | 480 | 2 | 1 |
| Lv2 | 120 | 480 | 4 | 2 |
| Lv3 | 240 | 480 | 8 | 4 |
| Lv4 | 480 | 480 | 16 | 8 |
| Lv5 | 960 | 480 | 32 | 16 |

**技能**:
- **团队作战** (skill_1): 全体攻击+1/2/4/8/16，格挡+1/2/4/8/16
- **游击战术** (skill_2): 格挡+2/4/8/16/32，机动+1/2/3/4/5
- **连续作战** (skill_3): 让行动结束的友军再次行动，上限1/2/3/4/5次

**营地技能**: 随机升级1个等级低于等于自身的法师学徒

---

## 3. 同伴角色模板（19个）

### 3.1 近战系同伴 (melee)

| ID | 名称 | 职业 | 称号 | HP(Lv1) | 特殊属性 |
|----|------|------|------|---------|----------|
| hero_myra | 麦拉 | 佣兵 | 佣兵 | 100 | manaCost=1 |
| hero_doreen | 朵琳 | 拳斗士 | 拳斗士 | 100 | manaCost=1 |
| hero_sorith | 索莉丝 | 大剑 | 大剑 | 100 | pierce=1 |
| hero_ratna | 拉忒娜 | 女武神 | 女武神 | 100 | pierce=1 |

**麦拉 (hero_myra)**:
- 斗志高涨: 每击中1个不同敌人+攻击
- 少女怪力: 在场时攻击牌伤害+%
- 裂地一击: 向友军击中的目标打出斩击

**朵琳 (hero_doreen)**:
- 看破: 显示敌人弱点，+%暴击伤害
- 神速: 每打出技能牌，攻击+，移速+%
- 战斗直觉: 向友军击中的目标追加突击

**索莉丝 (hero_sorith)**:
- 龙之力量: 击飞敌人额外造成伤害(exDamage)
- 炙热龙血: 每打出攻击牌，攻击+，施法+
- 龙吼: 行动结束时敌人生命-，护甲-

**拉忒娜 (hero_ratna)**:
- 连携突击: 向附近友军攻击的方向追加突击
- 斩铁: 每打出攻击牌，全攻击牌攻击+
- 剑刃旋风: 突击时持续发动旋风斩

### 3.2 防御系同伴 (guard)

| ID | 名称 | 职业 | HP(Lv1) | 特殊属性 |
|----|------|------|---------|----------|
| hero_licia | 莉茜娅 | 骑士 | 120 | parryHold=0.5, pierce=1 |
| hero_valar | 瓦蕾尔 | 圣骑士 | 120 | parryHold=0.5, pierce=1 |
| hero_tiara | 缇娅拉 | 怪物猎人 | 120 | parryHold=0.5, pierce=1 |
| hero_tyslyl | 缇丝莱尔 | 元素斗士 | 120 | parryHold=0.5, pierce=1 |

**莉茜娅 (hero_licia)**: 格挡+7(Lv1), thorns=2
- 连锁: 击中自己的敌人减速+%眩晕
- 铁壁: 每打出防御牌全体友军+格挡
- 巨盾守护: 全体友军+护甲

**瓦蕾尔 (hero_valar)**: 格挡+6(Lv1), thorns=2
- 圣盾: 全体获得圣盾层
- 守护之剑: 防御牌角色+魔法
- 裁决之剑: 击中敌人时额外召唤圣剑

**缇娅拉 (hero_tiara)**: 格挡+6(Lv1), thorns=2
- 嘲讽: 嘲讽所有敌人，每个提供+格挡
- 反击阵型: 每打出防御牌全体+反击
- 先制攻击: 靠近的敌人遭到戳刺

**缇丝莱尔 (hero_tyslyl)**: 格挡+8(Lv1), thorns=2
- 结晶再生: 被击中时+格挡
- 大地掌控: 防御牌使敌方移速-，射击-
- 爆岩拳: 每被击中2次发动范围攻击

### 3.3 远程系同伴 (range)

| ID | 名称 | 职业 | HP(Lv1) |
|----|------|------|---------|
| hero_calarel | 凯拉芮尔 | 游侠 | 60 |
| hero_virfy | 薇尔菲 | 毁灭者 | 60 (armor=2) |
| hero_raicys | 瑞西丝 | 战斗女仆 | 60 |

**凯拉芮尔 (hero_calarel)**:
- 敏锐射手: 向友军击中的目标追加射击
- 精灵箭术: 攻击/防御牌+攻击+扩散
- 反射: 友军被击中时向敌人还击

**薇尔菲 (hero_virfy)**:
- 剑雨齐射: 向移动友军位置持续射击
- 粒子切割: 攻击/防御牌+必伤+穿透
- 扩展剑装: 射击+3/6/9/12/15

**瑞西丝 (hero_raicys)**:
- 狙击: 显示敌人弱点+%暴击伤害
- 联动狙击: 攻击牌击中敌人后追加射击
- 一起射击: 朝附近友军攻击方向追加射击

### 3.4 法系同伴 (aoe)

| ID | 名称 | 职业 | HP(Lv1) |
|----|------|------|---------|
| hero_allosa | 阿洛莎 | 炎之舞者 | 40 |
| hero_elanil | 艾兰诺 | 冰雪王女 | 40 |
| hero_gricoria | 格莱柯瑞娅 | 影之血族 | 40 |
| hero_anma | 安玛 | 死光魔女 | 40 |

**阿洛莎 (hero_allosa)**:
- 野火蔓延: 火球爆炸后形成烈焰地带，持续2回合
- 燎原之火: 攻击/防御牌+魔法+范围
- 导引火球: 向移动友军停下位置发射火球

**艾兰诺 (hero_elanil)**:
- 冰晶碎片: 击中敌人时向两侧脱落碎片
- 寒冰凝聚: 攻击牌击中敌人冻结，触发2/4/6/8/10次
- 导引冰枪: 向移动友军停下位置发射冰枪

**格莱柯瑞娅 (hero_gricoria)**:
- 鲜血狩猎: 每2个敌人+1/2/4/8/16魔法
- 血族: 攻击/防御牌+魔法+吸血
- 凋零血咒: 叠加血咒层，下回合每层-1生命

**安玛 (hero_anma)**:
- 强化光线: 魔法+2/4/8/16/32，弹射+1/2/3/4/5
- 能量聚焦: 攻击/防御牌+魔法+穿透
- 能量锁链: 在最近友军和自己间形成能量锁链

### 3.5 支援系同伴 (assist)

| ID | 名称 | 职业 | HP(Lv1) | 特殊 |
|----|------|------|---------|------|
| hero_nirya | 妮莉娅 | 神眷之子 | 60 | blessed |
| hero_haalyn | 海琳 | 吟游诗人 | 60 |
| hero_uhlen | 乌伦 | 秘药剂师 | 60 |
| hero_yoglyn | 约格琳 | 新生魅魔 | 60 |

**妮莉娅 (hero_nirya)**: blessed(不会死亡)
- 治疗: 战场友军每回合治疗生命
- 神佑: buff/辅助牌+全体治疗
- 救赎之光: 友军HP<35%时治疗

**海琳 (hero_haalyn)**:
- 风林之曲: 入场时全体攻击+，必伤+
- 翼之歌: buff/辅助牌+移速+射击
- 传说之歌: 入场时+行动力，抽牌

**乌伦 (hero_uhlen)**:
- 腐云: 击中敌人爆出腐云-护甲
- 淬毒: 技能牌额外-护甲
- 蛇毒: 友军击中敌人麻痹1回合

**约格琳 (hero_yoglyn)**:
- 魔魅诱惑: 周围敌人陷入睡眠
- 美色: buff/辅助牌使敌方攻击-，魔法-
- 衰弱无力: 友军击中敌人叠加攻击-，魔法-

---

## 4. 佣兵单位模板（31种）

### 4.1 初级佣兵 (unit0) — 酒馆最廉价

| ID | 名称 | 职业 | HP(Lv1) | 格挡 | 其他 |
|----|------|------|---------|------|------|
| zaku_base_spear | 持矛民兵 | melee | 15 | 2 | zoc=160 |
| zaku_base_shield | 持盾民兵 | guard | 18 | 4 | parryHold=0.5, thorns=1 |
| zaku_base_sling | 投石民兵 | range | 9 | - | zoc=90 |
| zaku_base_mana | 魔法学徒 | aoe | 9 | - | zoc=90 |

### 4.2 中级佣兵 (unit1) — 正规军

**近战 (melee)**:

| ID | 名称 | HP(Lv1) | 格挡 | 其他 |
|----|------|---------|------|------|
| zaku_melee_sword | 双手剑士 | 30 | 3 | manaCost=2 |
| zaku_melee_hammer | 战锤勇士 | 30 | 4 | manaCost=2, atkMin=1 |
| zaku_melee_axe | 巨斧战士 | 30 | 2 | manaCost=2 |

**防御 (guard)**:

| ID | 名称 | HP(Lv1) | 格挡 | 其他 |
|----|------|---------|------|------|
| zaku_guard_longsword | 持盾剑士 | 36 | 5 | parryHold=0.5, thorns=1 |
| zaku_guard_spear | 持矛步兵 | 36 | 6 | parryHold=0.5, thorns=1, pierce=1 |
| zaku_guard_shortsword | 巨盾卫士 | 36 | 7 | parryHold=0.5, thorns=1 |

**远程 (range)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| zaku_range_dagger | 飞刀手 | 18 | 90 |
| zaku_range_shortbow | 短弓射手 | 18 | 90 |
| zaku_range_longbow | 长弓射手 | 18 | 90 |

**法师 (aoe)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| zaku_aoe_fanArrow | 魔弹法师 | 12 | 90 |
| zaku_aoe_explode | 爆裂法师 | 12 | 90 |
| zaku_aoe_arcArrow | 支援法师 | 12 | 90 |

**辅助 (assist)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| zaku_assist_sleep | 幻术士 | 18 | 90 |
| zaku_assist_blood | 血术士 | 18 | 90 |
| zaku_assist_curse | 咒术士 | 18 | 90 |

### 4.3 高级佣兵 (unit2) — 精锐

**近战 (melee)**:

| ID | 名称 | HP(Lv1) | 格挡 | 特殊 |
|----|------|---------|------|------|
| unit_melee_lanceKnight | 骑士 | 45 | 4 | armor=1, pierce=1 |
| unit_melee_hammerKnight | 钉锤骑士 | 45 | 6 | armor=1 |

**防御 (guard)**:

| ID | 名称 | HP(Lv1) | 格挡 | 特殊 |
|----|------|---------|------|------|
| unit_guard_lavaGolem | 熔岩傀儡 | 54 | 7 | armor=2, thorns=1 |
| unit_guard_iceGolem | 寒冰傀儡 | 54 | 9 | armor=2, thorns=1 |

**远程 (range)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| unit_range_drawfCrossbow | 矮人弩手 | 27 | 90 |
| unit_range_drawfFirearm | 矮人炮手 | 27 | 90 |
| unit_range_elfLongbow | 精灵长弓手 | 27 | 90 |
| unit_range_elfMagicBow | 精灵魔射手 | 27 | 90 |

**法师 (aoe)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| unit_aoe_arcMageLight | 光系大法师 | 18 | 90 |
| unit_aoe_arcMageWind | 风系大法师 | 18 | 90 |

**辅助 (assist)**:

| ID | 名称 | HP(Lv1) | zoc |
|----|------|---------|-----|
| unit_assist_foxgirlHealer | 狐娘祭司 | 27 | 90 |
| unit_assist_foxgirlSinger | 狐娘竖琴手 | 27 | 90 |

### 4.4 VIP单位

| ID | 名称 | HP(Lv1) | 格挡 | zoc |
|----|------|---------|------|-----|
| unit_vipFoxgirl | 兽耳娘 | 30 | 6 | 240 |
| unit_vipElf | 精灵 | 30 | 2 | 240 |
| unit_vipElder | 老法师 | 20 | - | 240 |

---

## 5. 敌人模板

### 5.1 敌人命名规则

- 基础怪: `mon_种族名+数字` (如 mon_goblin1)
- 变体A: `mon_种族名+数字_A` (不同技能变体)
- 变体B: `mon_种族名+数字_B` (不同技能变体)
- 精英怪: 数字4-5通常为精英，tag含`elite`
- 杂兵怪: 数字1-3通常为杂兵，tag含`zaku`

### 5.2 敌人种族总览

| 种族 | 基础名称 | 杂兵数 | 精英数 | 变体数 |
|------|----------|--------|--------|--------|
| goblin | 哥布林 | 5种 | 2种(SA/SP) | 各有A/B变体 |
| seaCreature | 海洋生物 | 3种 | 2种 | 各有A/B变体 |
| wild | 野兽 | 3种 | 2种 | 各有A/B变体 |
| bug | 虫类 | 3种 | 2种 | 各有A/B变体 |
| orc | 兽人 | 3种 | 2种 | 各有A/B变体 |
| skeleton | 骷髅 | 3种 | 2种 | 各有A/B变体 |
| chaos | 混沌 | 3种 | 2种 | 各有A/B变体 |
| golem | 石像鬼 | 3种 | 2种 | 各有A/B变体 |

### 5.3 哥布林系详解（示例）

**哥布林杂兵 (mon_goblin1)** — 哥布林
- TAG: `mon goblin zaku melee`
- powerCost: 1（生成消耗1点）
- Lv1数据: hp=10, randAtk=3
- 基础技能: 冲刺攻击 `type = charge, atk = 1/2/4/8/16`
- 被动: 软弱 — 友军被杀时5%概率眩晕

**哥布林投手 (mon_goblin3)** — 哥布林投手
- TAG: `mon goblin zaku range`
- Lv1数据: hp=10, randAtk=3
- 基础技能: 投掷飞刀 `type=castDir, atk=2/4/8/16/32, atkTimes=4`
- 被动: 惊慌 — 被击中时精准大幅下降

**哥布林萨满 (mon_goblin4)** — 哥布林萨满（精英）
- TAG: `mon goblin elite range`
- Lv1数据: hp=20, randAtkM=3, parry=3, atkMin=1
- 基础技能: 奥术射击 `type=castDir, atkM=3/6/12/24/48, atkTimes=3`
- 被动: 群体嗜血 — 己方全体攻击+2/4/8/16/32
- 特殊: 每3回合召唤2个哥布林

**哥布林巫医 (mon_goblin5)** — 哥布林巫医（精英）
- TAG: `mon goblin elite range`
- Lv1数据: hp=20, randAtkM=3, parry=3, atkMin=1
- 被动: 树皮术 — 己方全体护甲+2/4/8/16/32
- 特殊: 群体治疗 — 回合开始己方全体生命+2/4/8/16/32

**哥布林巨汉 (mon_goblin2sp)** — 隐藏精英
- TAG: `mon hide melee`
- powerCost: 10（非常强大）
- Lv1数据: hp=150, randAtk=6
- 基础技能: 冲撞 `type = charge, hitPower = 240, atk = 7/14/28/56/112`

### 5.4 其他种族示例

**海洋生物 (seaCreature)**:
- 鱼人 (mon_merman1): melee杂兵, 咸鱼突刺(必伤+)
- 巨龟 (mon_giantTurtle): melee杂兵, 天生甲壳(护甲+8~128)
- 蛙人 (mon_frogman1): range杂兵, 应激反应(被击中随机跳跃)
- 鱼人头领 (mon_merman2): melee精英, 致命投掷+首领之怒
- 蛙人头领 (mon_frogman2): range精英, 跳跃回避+恢复青春

**野兽 (wild)**:
- mon_wild1-3: melee杂兵
- mon_wild4: melee精英
- mon_wild5: range精英

**虫类 (bug)**:
- mon_bug1: melee杂兵(蚂蚁)
- mon_bug2: melee杂兵
- mon_bug3: range杂兵
- mon_bug4: range精英
- mon_bug5: melee精英

**兽人 (orc)**:
- mon_orc1-3: melee/range杂兵
- mon_orc4: melee精英
- mon_orc5: range精英

**骷髅 (skeleton)**:
- mon_skeleton1-3: melee/range杂兵
- mon_skeleton4: melee精英
- mon_skeleton5: range精英

**混沌 (chaos)**:
- mon_chaos1-3: melee/range杂兵
- mon_chaos4: range精英
- mon_chaos5: melee精英

**石像鬼 (golem)**:
- mon_golem1-3: melee/range杂兵
- mon_golem4: range精英
- mon_golem5: melee精英

### 5.5 特殊敌人

| ID | 名称 | TAG | powerCost | 说明 |
|----|------|-----|-----------|------|
| mon_spider1-3 | 蜘蛛 | spider elite | 3 | 精英级蜘蛛 |
| mon_boneBeast1-3 | 骨兽 | boneBeast elite | 3 | 精英级骨兽 |
| mon_undeadLord1-3 | 不死领主 | undeadLord elite | 3 | 精英级不死 |
| mon_giant1-3 | 巨人 | giant elite | 3 | 精英级巨人 |
| mon_ghost1-3 | 幽灵 | ghost elite | 3 | 精英级幽灵 |
| mon_robot1-3 | 机器人 | robot elite | 3 | 精英级机器人 |
| mon_darkKnight1-3 | 黑暗骑士 | darkKnight elite | 3 | 精英级暗骑 |
| mon_pumpkin | 南瓜 | other elite range | 3 | 精英级 |
| mon_troll | 巨魔 | other elite melee | 3 | 精英级 |
| mon_lizardman | 蜥蜴人 | other elite range | 3 | 精英级 |
| mon_slimeSmall | 史莱姆(小) | other zaku melee | 1 | 杂兵 |
| mon_slime | 史莱姆 | other elite melee | 3 | 精英级 |
| mon_strangeBird | 怪鸟 | other elite melee | 3 | 精英级 |
| mon_chaosTentacle | 混沌触手 | other elite range | 3 | 精英级 |
| mon_curseDoll | 诅咒人偶 | other elite range | 3 | 精英级 |
| mon_beastMan | 兽人 | other elite range | 3 | 精英级 |
| mon_yeti | 雪人 | other elite melee | 3 | 精英级 |
| mon_badNoble | 堕落贵族 | elite melee | 3 | 精英级 |
| mon_guard1-3 | 城镇守卫 | townGuard elite | 3 | 精英级 |
| mon_bandit1-3 | 盗贼 | bandit elite | 3 | 精英级 |

---

## 6. Boss模板

| ID | 名称 | TAG | 说明 |
|----|------|-----|------|
| boss_ogre | 食人魔 | mon boss | |
| boss_ancientBug | 远古虫 | mon boss | 召唤ancientBugSummon |
| boss_giantSnake | 巨蛇 | mon boss | |
| boss_werewolf | 狼人 | mon boss | |
| boss_skeletonKing | 骷髅王 | mon boss | |
| boss_chaosBeast | 混沌兽 | mon boss | |
| ancientBugSummon | 远古虫召唤物 | mon melee | boss_ancientBug的召唤物 |

Boss的AI使用`_ai`, `_ai1`, `_ai2`控制不同阶段行为，例如：
```yaml
_ai:
- atk, atk, stay, cast     # 阶段1：攻击、攻击、停留、施法
- cast, cast, stay, atk    # 阶段2
- atk, stay, cast, rand    # 阶段3
```

杂兵的AI简单：`- rand 65`（随机行动，65%概率攻击）

---

## 7. 属性数值曲线总览

### 7.1 主角职业HP曲线对比

| 等级 | 流浪战士 | 秩序守护者 | 游击射手 | 旅行法师 | 战术专家 |
|------|----------|------------|----------|----------|----------|
| Lv1 | 100 | 120 | 60 | 40 | 60 |
| Lv2 | 200 | 240 | 120 | 80 | 120 |
| Lv3 | 400 | 480 | 240 | 160 | 240 |
| Lv4 | 800 | 960 | 480 | 320 | 480 |
| Lv5 | 1600 | 1920 | 960 | 640 | 960 |

**规律**: 每级HP翻倍，守护者=1.2x，法师=0.4x

### 7.2 佣兵等级HP倍率

| 等级 | unit0 | unit1 | unit2 |
|------|-------|-------|-------|
| Lv1 | 基础值 | 2x基础 | 3x基础 |
| Lv2 | ~1.5x | ~2x | ~3x |
| Lv3 | ~2x | ~3x | ~4x |
| Lv4 | ~2.5x | ~4x | ~6x |
| Lv5 | ~3x | ~5x | ~8x |

### 7.3 常见属性缩放规律

**HP翻倍规律**: 大多数角色每级HP×2（1→2→4→8→16倍）

**格挡缩放**:
- 初级佣兵: +1/级 (2→3→4→5→6)
- 中级佣兵: +2~3/级
- 高级佣兵: +4~6/级
- 主角: ×2/级 (3→6→12→24→48)

**攻击缩放**: 大约每级×2

### 7.4 完整属性列表

| 属性 | 中文 | 英文 | 说明 |
|------|------|------|------|
| hp | 生命 | HP | 生命值 |
| speed | 移速 | Speed | 移动速度 |
| atk | 攻击 | Attack | 物理攻击 |
| atkM | 魔法 | Magic | 魔法攻击 |
| randAtk | 力量 | Strong | 力量(影响暴击) |
| randAtkM | 智力 | Mental | 智力(影响魔法暴击) |
| atkMin | 必伤 | Min DMG | 最低伤害 |
| atkX | 强化 | Power | 攻击强化 |
| parry | 格挡 | Block | 格挡值 |
| parryHold | 固守 | Fort | 固守比例 |
| parryBreak | 击破 | Break | 击破格挡 |
| armor | 护甲 | Armor | 护甲值 |
| armorPierce | 穿甲 | Crush | 穿甲 |
| resist | 物抗 | Resist | 物理抗性(%) |
| resistM | 魔抗 | ResistM | 魔法抗性(%) |
| resistCrush | 物穿 | Keen | 物理穿透 |
| resistCrushM | 魔穿 | Dispel | 魔法穿透 |
| zoc | 机动 | ZOC | 控制区域/射程 |
| prec | 命中 | Hit Rate | 命中率 |
| dodge | 闪避 | Dodge | 闪避率 |
| thorns | 反击 | Thorns | 反击伤害 |
| thornsM | 反震 | MCounter | 魔法反击 |
| atkTimes | 射击 | Shoot | 攻击次数 |
| pierce | 穿透 | Pierce | 穿透层数 |
| aimError | 精准 | Accuracy | 精准度 |
| flyCol | 尺寸 | Size | 弹幕尺寸 |
| flySpread | 扩散 | Spread | 弹幕扩散 |
| castAngle | 角度 | Angle | 施法角度 |
| hitRadius | 范围 | AOE | 范围伤害半径 |
| buffPierce | 术式 | Afflict | Buff穿透 |
| buffResist | 免疫 | Immune | Buff免疫 |
| buffLv | 施法 | Spell | 施法等级 |
| fatalPower | 暴击 | Critical | 暴击伤害 |
| drainHp | 吸血 | Drain | 吸血比例 |
| hitPower | 击飞 | Impact | 击飞力度 |
| exDamage | 特异 | Special | 特异伤害 |
| reflect | 弹射 | Bounce | 弹射次数 |
| manaCost | 能耗 | Cost | 召唤消耗 |

---

## 8. 技能系统详解

### 8.1 技能结构

每个角色/敌人有以下技能槽：
- `base` / `charge`: 基础技能（拉拽/冲锋时触发，不在卡面显示）
- `skill_1`: 技能1
- `skill_2`: 技能2
- `skill_3`: 技能3
- `skill_4`+: 更多技能

### 8.2 技能触发类型 (castType)

| castType | 触发时机 | 说明 |
|----------|----------|------|
| `cast` | 冲锋/攻击 | 基础攻击触发 |
| `objHit` | 命中时 | 友军/自身命中敌人时触发 |
| `objKill` | 击杀时 | 击杀敌人时触发 |
| `objAction` | 行动时 | 角色开始行动时 |
| `objEnter` | 入场时 | 进入战场时 |
| `objStay` | 停留时 | 停在原地时 |
| `objStop` | 停止时 | 停止移动时 |
| `newTurn` | 新回合 | 每回合开始时 |
| `endTurn` | 回合结束 | 回合结束时 |
| `cardUse` | 打出卡牌 | 打出技能卡时 |
| `objHit self` | 自身被击中 | 自己被敌人击中时 |

**目标选择**:
- `aimTarget`: 瞄准目标
- `aimSelf`: 瞄准自身
- `aimEnemy`: 瞄准敌人
- `aimAlly`: 瞄准友军
- `aimCasterDir`: 瞄准施法者方向

**条件判断**:
- `caster isAlly`: 施法者是友军
- `caster isEnemy`: 施法者是敌人
- `caster isSelf`: 施法者是自己
- `target isAlly`: 目标是友军
- `target isEnemy`: 目标是敌人
- `selfNotFrozen`: 自身未被冻结
- `self hp < 50%`: 自身HP低于50%
- `!turnCount 1`: 非第1回合
- `turnCountInv 3`: 每3回合触发
- `rate 0.05`: 5%概率触发
- `selfAiAwake`: AI觉醒状态

### 8.3 技能数据类型 (data type)

| type | 说明 | 参数示例 |
|------|------|----------|
| `charge` | 冲锋攻击 | atk, chargeSpeed, chargeEnd, chargeTime, hitPower |
| `castDir` | 方向投射 | atk, atkM, passBlock, pierce, flyCol, flySpeed, flySpread, castAngle, aimError, playTime, atkTimes, trigger, triggerPeriod |
| `castPos` | 位置投射 | atk, atkM, passBlock, atkTimes, playTime |
| `buff` | 增益效果 | hitRadius(范围), passBlock |
| `summon` | 召唤 | summon=id, hitRadius, atkTimes, playTime |

**投射物参数**:
- `passBlock=abyss`: 穿透深渊地形
- `passBlock=abyss wall block`: 穿透深渊+墙壁+障碍
- `pierce=100`: 穿透100层
- `flyCol=120`: 弹幕碰撞半径120
- `flySpeed=1600`: 弹幕速度
- `flySpread=3`: 扩散数
- `castAngle=240`: 扇形角度
- `aimError=7.5`: 瞄准误差
- `trigger=1000`: 触发距离
- `triggerPeriod=2`: 触发间隔

### 8.4 Buff效果列表

| Buff | 说明 |
|------|------|
| `hpAdd N` | 恢复N点生命 |
| `parryAdd N` | 格挡+N |
| `armorAdd N` | 护甲+N |
| `atkAdd N` | 攻击+N |
| `weak` | 衰弱(攻击-，魔法-) |
| `faint` | 眩晕 |
| `paralysis` | 麻痹 |
| `sleep` | 催眠 |
| `frozen` | 冻结 |
| `web` | 蛛网(减速) |
| `poison` | 毒素 |
| `burning` | 燃烧 |
| `blind` | 致盲 |
| `holyShield` | 圣盾 |
| `bloodCurse` | 凋零血咒 |
| `phantom` | 幻象 |
| `stoneSkin` | 石头皮肤 |
| `bloodPower` | 嗜血 |
| `deathCurse` | 死亡宣告 |
| `chaos` | 混乱 |
| `ready` | 蓄力(准备) |

**Buff命令语法**:
- `#self aimError +10`: 自身精准+10
- `#card addCard range_shuriken`: 添加手里剑卡到手牌
- `#msg ta ta no zaku@Laugh1`: 播放语音消息
- `atkAdd 2 0`: 攻击+2（0为buff位）
- `hpAdd 4`: 生命+4

### 8.5 技能卡数据格式

技能卡使用`|`分割基础数据和命令触发数据：
```
manaCost=2, range=1600, atk=18, playTime=0.1 | objKill drawCardDrop 1, hitCard isSelf, trigger < 1
```

| |之前 = 基础数据 | |之后 = 命令触发数据（按顺序判断） |
|---|---|---|

### 8.6 特效系统

**粒子特效** (内置id):
- `parCast_move`: 冲锋施法特效
- `parCast_magic_earth`: 土系魔法
- `parCast_magic_fire`: 火系魔法
- `parCast_magic_arcane`: 奥术魔法
- `parCast_magic_poison`: 毒系魔法
- `parCast_area_arcane`: 奥术范围
- `parHit_base_gold`: 金色击中
- `parHit_punch_gold`: 拳击击中
- `parHit_arcane`: 奥术击中
- `parHit_poison`: 毒素击中
- `parHit_rock`: 岩石击中
- `parHit_buffHeal`: 治疗击中
- `parKeep_base_fire`: 火焰持续
- `parKeep_base_earth`: 大地持续

**发射物模板**:
```
fly 模板名 图片名 锚点 列 行 帧数 循环 发光 颜色
```
示例:
- `fly fly_arrow 16/96 1 1 1 false true #ffff20ff` — 箭矢
- `fly fly_dagger 16/96x0.75 1 1 1 false true #ff2020ff` — 飞刀
- `fly fx_rock Ox0.5 1 1 1 false false` — 岩石
- `fly_rot gfx_slashCircle Ox1 1 1 1 false true #ffffdfff` — 旋转斩击
- `flyBack_rotR fly_shuriken Ox0.65 1 1 1 false true #ffff20ff` — 回旋手里剑

**颜色格式**: `#RRGGBBAA` (16进制)

---

## 9. Mod制作JSON模板

### 9.1 同伴/佣兵模板

```json
{
    "_id": "hero_my_custom_hero",
    "_name": "自定义角色名",
    "_desc": "角色描述",
    "_tag": "hero melee",
    "_pfb": "hero",
    "_img": "yourMod_ic.png",
    "_cardImg": "yourMod_card.png",
    "_showSize": 44,
    "_colSize": 40,
    "_weight": 1,
    "_sort": 0,
    "_trueName": "职业称号",
    "_equipType": "2Hand mArmor ring necklace shoe helm misc",
    "_sndType": "FCS20",
    "_snd": "+0.03|enter Start1.wav/Start2.wav",
    "_data": [
        "hp = 100, zoc = 480, parry = 3, atkMin = 1",
        "hp = 200, zoc = 480, parry = 6, atkMin = 2",
        "hp = 400, zoc = 480, parry = 12, atkMin = 4",
        "hp = 800, zoc = 480, parry = 24, atkMin = 8",
        "hp = 1600, zoc = 480, parry = 48, atkMin = 16"
    ],
    "_skills": [
        {
            "id": "base",
            "fxCast": "parCast_move",
            "fxHit": "parHit_base_gold",
            "snd": "hit slash~3, miss miss~3",
            "data": [
                "type = charge, atk = 6",
                "type = charge, atk = 12",
                "type = charge, atk = 24",
                "type = charge, atk = 48",
                "type = charge, atk = 96"
            ]
        },
        {
            "id": "skill_1",
            "name": "技能名称",
            "desc": "技能描述 #1 2 #2 4 #4 8 #8 16 #16 32",
            "fxCast": "parCast_magic_fire",
            "fxHit": "parHit_base_gold",
            "snd": "cast castBeam, hit hitFire",
            "castType": "objHit, aimTarget, caster isAlly, target isEnemy, selfNotFrozen, skillCastType",
            "data": [
                "type = castDir, passBlock=abyss, atk = 10, playTime=0.5",
                "type = castDir, passBlock=abyss, atk = 20, playTime=0.5",
                "type = castDir, passBlock=abyss, atk = 40, playTime=0.5",
                "type = castDir, passBlock=abyss, atk = 80, playTime=0.5",
                "type = castDir, passBlock=abyss, atk = 160, playTime=0.5"
            ]
        },
        {
            "id": "skill_2",
            "name": "Buff技能",
            "desc": "每回合+{0}格挡 #$@0_1",
            "castType": "newTurn, aimSelf",
            "data": ["type = buff"],
            "buffs": [
                "parryAdd 3",
                "parryAdd 6",
                "parryAdd 12",
                "parryAdd 24",
                "parryAdd 48"
            ]
        }
    ],
    "_initSkills": "skill_1=0, skill_2=0",
    "_initCardsGrp": "melee",
    "_campSkillDesc": "营地技能描述"
}
```

### 9.2 敌人模板

```json
{
    "_id": "mon_my_custom_monster",
    "_name": "自定义怪物名",
    "_desc": "怪物描述",
    "_tag": "mon goblin zaku melee",
    "_img": "goblin_01",
    "_cardImg": "goblin_01",
    "_showSize": 40,
    "_colSize": 36,
    "_powerCost": 1,
    "_weight": 0,
    "_data": [
        "hp = 10, randAtk = 3",
        "hp = 20, randAtk = 6",
        "hp = 40, randAtk = 12",
        "hp = 80, randAtk = 24",
        "hp = 160, randAtk = 48"
    ],
    "_snd": "hit goblin_hit~2, hitL goblin_hitL~2, die goblin_die",
    "_skills": [
        {
            "id": "base",
            "fxCast": "parCast_move",
            "fxHit": "parHit_base_gold",
            "snd": "hit stab~3, miss miss~3",
            "castType": "cast",
            "data": [
                "type = charge, atk = 1, chargeSpeed = 1200, chargeEnd = 2",
                "type = charge, atk = 2, chargeSpeed = 1200, chargeEnd = 2",
                "type = charge, atk = 4, chargeSpeed = 1200, chargeEnd = 2",
                "type = charge, atk = 8, chargeSpeed = 1200, chargeEnd = 2",
                "type = charge, atk = 16, chargeSpeed = 1200, chargeEnd = 2"
            ]
        },
        {
            "id": "skill_1",
            "name": "被动技能",
            "desc": "技能描述",
            "castType": "objHit, aimSelf, target isAlly, caster isEnemy, !self hasBuff faint, rate 0.05",
            "data": ["type = buff"],
            "buffs": ["faint"]
        }
    ],
    "_ai": ["rand 65"]
}
```

### 9.3 关键数值参考

**powerCost参考**:
- 1: 最弱杂兵（哥布林、鱼人等）
- 2: 中等杂兵
- 3: 精英怪
- 10: 超强精英（哥布林巨汉SP）

**manaCost参考**（佣兵）:
- 0: 初级佣兵(VIP单位)
- 1: 初级佣兵(unit0)
- 2: 中级佣兵(unit1)
- 3: 高级佣兵(unit2)

**zoc(机动)参考**:
- 90: 远程单位（射手/法师/辅助）
- 160: 中距近战单位
- 240: VIP单位
- 480: 主角/同伴

---

## 10. 装备类型参考

| TAG | 中文 | 说明 |
|-----|------|------|
| `1Hand` | 单手武器 | 单手剑/锤等 |
| `2Hand` | 双手武器 | 双手剑/大斧等 |
| `range` | 远程武器 | 弓/弩/枪等 |
| `sp` | 法器 | 法师专用 |
| `staff` | 大法杖 | 法师专用 |
| `shield` | 盾牌 | 守护者专用 |
| `clothes` | 衣服 | 基础防具 |
| `hArmor` | 重型护甲 | 高防御 |
| `lArmor` | 中型护甲 | 中等防御 |
| `mArmor` | 轻型护甲 | 低防御高机动 |
| `robe` | 法袍 | 法师专用 |
| `helm` | 帽子 | 头部防具 |
| `ring` | 戒指 | 饰品 |
| `necklace` | 项链 | 饰品 |
| `shoe` | 鞋子 | 脚部防具 |
| `misc` | 饰品 | 通用饰品 |

---

## 11. 音频/音效参考

### 11.1 内置音效ID

**施法音效**:
- `cast castArcane` — 奥术施法
- `cast castWater` — 水系施法
- `cast castRock` — 岩石施法
- `cast castHeal` — 治疗施法
- `cast castWind` — 风系施法
- `cast castBeam` — 光线施法
- `cast castRock` — 岩石施法

**击中音效**:
- `hit slash~3` — 斩击(~3表示随机播放3个变体)
- `hit stab~3` — 刺击
- `hit punch~3` — 拳击
- `hit hitArcane` — 奥术击中
- `hit hitWater` — 水系击中
- `hit hitRock` — 岩石击中
- `hit hitFire` — 火焰击中
- `hit pierce~3` — 穿透击中

**闪避音效**:
- `miss miss~3` — 闪避
- `miss missArrow~3` — 箭矢闪避
- `miss missMagic` — 魔法闪避
- `miss swingH~3` — 挥空

**怪物音效**:
- `goblin_hit~2` — 哥布林被击中
- `goblin_hitL~2` — 哥布林被重创
- `goblin_die` — 哥布林死亡
- `giant_hit~2` — 巨型怪被击中
- `giant_die` — 巨型怪死亡

**Buff音效**:
- `cast buff_parryAdd` — 格挡增加
- `cast buff_hpRegen` — 生命恢复

### 11.2 音频文件命名

Mod音频文件需放在资源目录的`CV`文件夹中，格式：
```
_snd: "+0.03|enter Start1.wav/Start2.wav, atk Atk1.wav/Atk2.wav, die Die.wav"
```

**音效状态**:
- `enter` — 入场
- `enterBad` — 入场(HP不足)
- `atk` — 攻击
- `atkL` — 强攻击
- `atkSA` — 超强攻击
- `hit` — 被击中
- `hitL` — 被重创
- `die` — 死亡
- `cheer` — 欢呼
- `select` — 选中
- `thanks` — 感谢
- `lvUp` — 升级

### 11.3 CV类型

女性: FCS1~27
男性: MCS1~16

---

## 附录A: 数值设计速查

### 快速创建角色公式

**近战DPS (melee)**:
```
HP: 100 × 2^(Lv-1)
格挡: 3 × 2^(Lv-1)
必伤: 1 × 2^(Lv-1)
基础攻击: 6 × 2^(Lv-1)
```

**坦克 (guard)**:
```
HP: 120 × 2^(Lv-1)
格挡: 6 × 2^(Lv-1)
反击: 2 × 2^(Lv-1)
```

**远程DPS (range)**:
```
HP: 60 × 2^(Lv-1)
格挡: 2 × 2^(Lv-1)
```

**法师 (aoe)**:
```
HP: 40 × 2^(Lv-1)
格挡: 2 × 2^(Lv-1)
```

**辅助 (assist)**:
```
HP: 60 × 2^(Lv-1)
格挡: 2 × 2^(Lv-1)
```

### 佣兵数值参考

**unit0 (初级)**:
```
近战: HP=15, zoc=160, 格挡=2
防御: HP=18, zoc=160, 格挡=4, 固守=0.5, 反击=1
远程: HP=9, zoc=90
法师: HP=9, zoc=90
```

**unit1 (中级)**:
```
近战: manaCost=2, HP=30, zoc=160, 格挡=3~4
防御: manaCost=2, HP=36, zoc=160, 格挡=5~7, 固守=0.5, 反击=1
远程: manaCost=2, HP=18, zoc=90
法师: manaCost=2, HP=12, zoc=90
辅助: manaCost=2, HP=18, zoc=90
```

**unit2 (高级)**:
```
近战: manaCost=3, HP=45, zoc=160, 格挡=4~6, 护甲=1, 穿透=1
防御: manaCost=3, HP=54, zoc=160, 格挡=7~9, 护甲=2, 固守=0.5, 反击=1
远程: manaCost=3, HP=27, zoc=90
法师: manaCost=3, HP=18, zoc=90
辅助: manaCost=3, HP=27, zoc=90
```

### 敌人数值参考

**杂兵 (zaku)**:
```
哥布林系: HP=10~20, randAtk=3~6
鱼人系: HP=15~25, randAtk=4~8
兽人系: HP=12~30, randAtk=3~10
```

**精英 (elite)**:
```
杂兵精英: powerCost=3, HP=20~40, randAtkM=3~6
高级精英: powerCost=3+, HP=40~80, 特殊技能
```

---

> 本文档基于Cfg_XObj.asset (250条目)、ChineseSimplified.asset (10267行)、
> character.json (4290行)及游戏Mod注释文件整理
> 最后更新: 2025年
