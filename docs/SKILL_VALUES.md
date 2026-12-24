# 技能数值参考

游戏消息常常只描述效果而不给出数字。`skill_values.py` 在原始消息旁提供手写的数值补充。这些只是参考事实，绝不会作为炼化预测、配装搜索或排名的输入。

补充说明在请求时加载，并兼容现有的 version-10 缓存。即使显示语言改变，英文游戏名称仍用于标识技能。数值补充现提供英文、葡萄牙文和简体中文；其他语言回退到英文。如果某个技能的最大等级与参考不一致，则省略其补充说明。

## 覆盖范围与来源

[完整审计](SKILL_AUDIT.md) 逐一复核了全部 147 个装备技能。其中记录了 64 个数值补充（3 个仍不完整）、68 个主要数值已写在游戏文本中的技能、11 个分类效果以及 4 个仍在等待数值验证的参考项。下表列出最初的补充；完整的最新名单和来源见审计。可在应用中使用 **缺失/部分数值** 查看这七个不完整的参考项。

2026-11-24 对照 Sunbreak 参考资料核查；不是 demo 技能表的副本。

| 技能 | 收录的数值 | 参考来源 |
| --- | --- | --- |
| Ammo Up | 按弹药类型区分的弹匣增量、+2 合计值以及 Wyvern 例外 | [GameWith](https://gamewith.jp/mhrize/article/show/265095) |
| Bloodlust | 感染时的加成、恢复的会心率与持续时间 | [Sunbreak.txt](https://kuroyonhon.com/mhrisesb/program/skill.php) |
| Mail of Hellfire | 红色状态下的攻击/防御，蓝色状态下的属性/耐性 | [GameWith](https://gamewith.jp/mhrize/article/show/350349) |
| Dereliction | 1/2/3 只怪异化时的攻击与属性 | [GameWith](https://gamewith.jp/mhrize/article/show/349065) |
| Coalescence | 攻击、属性、异常状态与持续时间 | [技能研究](https://bozumemo.blogspot.com/2022/07/skill-attribute-MHRS.html) |
| Furious | 防御、耐性、无限耐力持续时间 | [GameWith](https://gamewith.jp/mhrize/article/show/349784) |
| Blood Rite | 回复比例 | [数据挖掘](https://www.reddit.com/r/MonsterHunterMeta/comments/vhyq1g/) |
| Burst | 按武器组区分的五连击合计与重置时间 | [武器测试](https://a-to-monhan.com/2022/07/04/sukiru-rengeki/)、[GameWith 交叉核对](https://gamewith.jp/mhrize/article/show/348712) |
| Strife | 低/高红血时的加成 | [GameWith](https://gamewith.jp/mhrize/article/show/376787) |
| Blood Awakening | 阶段阈值/持续时间以及近战/弓/弩的加成 | [GameWith](https://gamewith.jp/mhrize/article/show/402807) |
| Frenzied Bloodlust | 额外翔虫持续时间 | [MHRise Recipe](https://mhrise.com/data/4105.html) |
| Grinder (S) | 斩味修正、触发档位与持续时间 | [斩味测试](https://k-k-kohei.com/2022/08/06/mhrsb-skill-grinder_s/) |
| Bladescale Hone | 触发概率、斩味、弹药与瓶效果 | [GameWith](https://gamewith.jp/mhrize/article/show/348711) |
| Wind Mantle | 回复速度的阶段与持续时间 | [Sunbreak.txt](https://kuroyonhon.com/mhrisesb/program/skill.php) |
| Powder Mantle | 所有武器的触发命中数与颜色时序 | [GameWith](https://gamewith.jp/mhrize/article/show/376785) |
| Frostcraft | 按武器/弹药区分的可用最高槽位阶段倍率 | [Sunbreak.txt](https://kuroyonhon.com/mhrisesb/program/skill.php) |
| Dragon Conversion | 基础耐性、转换比例与蓝色增益 | [GameWith](https://gamewith.jp/mhrize/article/show/386545) |
| Heaven-Sent | 发动时间、伤害减免与斩味回复 | [GameWith](https://gamewith.jp/mhrize/article/show/395777) |
| Berserk | 基础扣血与切换时的血量转换 | [Sunbreak.txt](https://kuroyonhon.com/mhrisesb/program/skill.php) |

这些补充覆盖已复核的各等级效果，而非所有隐藏机制。没有补充说明的技能保留其游戏内说明。特别地，不要从弓的数值推断弩的属性数值，也不要在 Frostcraft 槽位下降后仍使用满槽加成。Burst 的数值是总加成，不是叠加在首次命中加成之上。补充中没有重复的条件仍会显示现有游戏文本。

回归检查会区分最终版游戏的 Mail of Hellfire 攻击加成（15/25/35）与早期 demo 参考值、Dereliction 的 2 级属性序列（7/12/15），以及 Burst 在双剑和远程武器上的不同结果。
