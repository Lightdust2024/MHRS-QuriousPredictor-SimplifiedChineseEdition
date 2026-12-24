# 怪异炼化结果是如何重建的

游戏可执行文件是加壳的，因此没有对其代码进行反汇编。这里的一切都来自通过 REFramework 脚本（mhrise-set-builder 中的 `tools/probes`）进行的黑盒观察：从已知生成器状态出发调用游戏自身的函数，并比较输入与输出。

## 随机生成器（`via.Random`）

* 状态：4 × u32，以 `StateId`（一个 GUID）暴露。
* `genU32()`：`t = x ^ (x << 15); x, y, z = y, z, w; w = w ^ (w >> 21) ^ t ^ (t >> 4); return w`。
* `genF32()` = `genU32() / 2^32`。
* `FacilityDataManager._RandomManual` 包含 56 个生成器（枚举 `RandomSeedManual`）。`GuiCustomBuildup.calcRandomSeed(cost)` 使用 `32 + type + tier * (3 - type)`，其中 `tier = trunc((cost - 10) / 2)`（0..5；否则为生成器 18）。枚举名称**并不**描述这套算术。Normal/Skills+/Slots+ 的步长分别为 3/2/1，Stability 始终使用 35。费用 12 在全部四个选项中共用生成器 35。通过阅读游戏的选择器以及一次只推进生成器 35 的 Kaiser Crown X 普通炼化得到确认：`(2751145438,2451486738,3155500154,666053897)` -> `(3155500154,666053897,364268471,3611330697)`，结果只有防御 +16。计划必须按生成器分组，并带着各自的选项和费用逐步推进。全部 56 个状态以 GUID 列表的形式保存在 `FacilityDataManager.SaveData` 中。

每次加权抽取都会调用一次 `genU32()`，并用 `u % sum(weights)` 选取。

## `ArmorCustomBuildupData.createResult(cost, …, buildupType, seed)`

表：`CustomBuildupArmorCategoryLotUserData`（每表的类别权重，Def/Res/Slot/Skill 为 `[40, 30, 10, 20]`）、`CustomBuildupArmorLotUserData`（每类别下的炼化项目权重）、`CustomBuildupBaseUserData`（费用、数值、数值权重）、`CustomBuildupEquipSkillDetailUserData`（按费用划分的技能池）、`PlEquipSkillBaseData`（技能最大等级，从 0 开始）。

`remaining = cost`；最多重复 52 次抽取：

1. 当已有 6 个条目时，第 7 个是 *fill*（填充）：费用 `<= remaining` 的最高费用防御炼化，不进行抽取（但其数值索引仍会抽取）。如果防御合计变为 0，则移除所有防御条目并继续抽取；否则本次炼化结束。
2. 类别：每种类型的开头几次抽取是强制的（见下表），其余为抽取。Stability 会把技能结果变成防御。
3. 具体项目：按强制 id 列表，或在该类别中权重 > 0 的条目里抽取（Stability 只取正费用的条目）。只有一个候选时不消耗抽取。
4. 数值索引：只有当不止一个数值权重非零时才抽取。
5. 技能：`+1` 从费用等于该炼化费用的技能中选取（`u % n`）；`-1` 从防具自身的技能中选取一个（`u % n`）。
6. 以下情况视为被拒绝（已消耗的抽取不退回）：费用 > remaining；对某技能 `-1` 的次数超过该技能在防具上的等级；技能 `+1` 超过该技能的最大等级；防具的技能槽已满时，对防具原本没有的技能进行 `+1`（一件防具可容纳 5 个技能：防具自身的技能，加上每个新增技能条目各一个；再次提升已添加的技能是允许的）。当强制 Skills+ 选出的技能恰好是强制 `-1` 刚移除的技能时，会重新抽取。同一个技能在一次炼化中可以被 `+1` 多次。
7. 被接受的条目会减少 `remaining`。如果某一组合计为 0（全部防御、某一项耐性、某一个技能），则整组移除并退还其费用。
8. 当 `remaining <= 0` 时本次炼化结束。被丢弃的组合会退还费用，这可能使 `remaining` 低于 0（某技能的强制 `-1`，费用 -10，被之后对它的 `+1`，费用 6，所抵消）：此时炼化也在此结束（在游戏中的 Flaming Espinas Grip 上以 Slots+ 观察到；`tests/test_real_rolls.py`）。

| 类型 | 强制抽取 |
| --- | --- |
| 0 Augment | Def（抽取）、Skill（抽取） |
| 1 Skills+ | Skill −1（149）、耐性惩罚 −7（抽取属性）、技能 +1，费用 9/12/15 |
| 2 Slots+ | Skill −1（149）、Def −25（61）、插槽 +1/+2（139/140） |
| 3 Stability | Def（抽取）；之后没有 Skill，也没有负向项目 |
