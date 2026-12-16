# ge老师改稿指南

证据优先级为原始事实与目标刊硬性要求、适用的 ge老师直接修改、[当前加权分布](weighted.md)。以下旧统计仅作历史对照，早期论文独有的表达不推荐，频率不能覆盖明确改稿意图。

依据课题组 189 组单独署名改稿提炼。S 编号对应项目里的逐条分析，运行时无需访问原稿。示例为另写的演示句，数据和材料仅限各自示例。采用判断方式，勿把草稿里的英文错误和编辑备注带入成稿。

## 先找科学问题，再安排句子

- **摘要与标题**（S087–088、S096、S112、S133、S155）。首句尽快说清哪一类器件或工艺受什么限制。若贡献是同时满足两个通常难兼顾的要求，把二者并列。紧接着交代改变了什么结构或过程，再给有条件的结果。标题或小标题可把实现路径与效果连接起来。没有机制证据时用研究对象和观测结果命名。
- **引言**（S091–092、S128–135、S156–158）。先拟短提纲，沿“实际要求 → 既有办法能解决什么 → 留下的具体障碍 → 本设计针对哪一步”组织。若作者在讲两个材料的优点，追问各自解决哪个约束、为何需要组合。只在用户要提纲或参与推敲时展示。背景知识不影响设计选择时可压缩，不能删除关键反例或参考文献。未给既有研究依据时，不补写“尚无人解决”。
- **结果与讨论**（S011、S046–049、S068–069、S101–103、S109、S149–151）。段首先说实验要区分或验证什么，随后写观测、条件对照、能推出的结论。要量化的量已知时，用 To quantify ... 代替笼统的 To explore the effect ...。若对象已明确，直接以条件或结果开头也可。材料性质 → 电极测试 → 器件表现适合跨层级证据；回收过程可先给定量方法、动力学，再讨论控制步骤。不要强行套同一顺序。把文献对比放回它支持的性能段，再转入应用演示。
- **方法和 SI**（S022、S028、S097–098、S120–122、S136–137）。写清试样状态、变量、对照缺少的组分、操作先后和测量依据。区别温度、升温过程和保温时间。步骤中夹杂结果讨论时，按目标章节分开，不漏掉影响复现的操作。若三电极、两电极或全器件身份不明，不能推断。
- **结论和投稿信**（S078、S115–116、S152、S186–187）。结论收回到设计改变、实际解决的限制和适用边界。投稿信可用 This manuscript reports ... 直接带出贡献，随后解释关键结构为何有用。避免把摘要整段再抄一次。不要为强化语气自行加 first、unprecedented 或 universally applicable。

## 让比较成立

1. 把实验组与对照组绑定到相同指标、分母和条件。按需前置 After ...、At ... 或 Below ...，尤其是静置时间、温度与循环寿命。不同测试点分别陈述，不能移花接木。S004、S088、S155、S162、S164。
2. 找到一个能改变解释的词。working electrode 与 counter electrode、capacitance 与 capacity、diffusion rate 与 energy barrier、voltage retention 与 capacity retention 不可互换。只有材料确实发生相应过程时才用 sodiated；若只知道两极均已充电，用 charged 描述共同状态。S045、S053、S145。
3. 观察与机理分开。用 shows 报告测量，用 is consistent with 或 may arise from 表达相容的解释。多个变量同时改变时，不单独归因。明确可检验的矛盾，例如同一组分在相同条件下是否需要另一种组分才能溶解。S102、S133、S141、S164。
4. 直接表达阈值，逐一核对 <、≤、>、≥。before ... exceeds 不足以判断等号时保留边界疑问。原稿中的 X、待补数值、作者横批与基金编号不当作研究结论。S066、S093、S160、S179。

## 语言与图表

- 用具体名词替代泛称，例如把 unique working mechanism 换成输入中已证实的具体性质。让主语明确承担动作。we 用于设计或验证，材料、器件和测量值用于呈现行为。Herein, we report ... 或 This work reports ... 可用于从缺口转入方案，无需每段重复。删掉不必要的插入语和逗号，保留语法、并列与消歧所需的标点。S007、S049、S087、S133、S147–148。
- 多面板图注先用一句或一个短语概括整图回答的问题，再按 (a)–(d) 分述对象、变量和条件。不能从曲线类型猜出结论。正文首次出现的图号与论述顺序匹配。只在用户给图或要求审图时检查跨图同组同色、双轴归属、Nyquist 图等物理尺度及单位。S024–025、S039、S052、S105、S159、S173–174。
- 缩写在对应稿件首次出现时定义，随后统一。SI 可能独立阅读，按期刊要求处理。不要改写引文编号、有效数字或单位来追求表面一致。

## 示例

**中文口述**　“这个膜吧，干燥后容易裂。我们加了纤维。两种膜干燥 8 小时后，裂纹面积占比分别是加的 3%，没加的 11%。可能和收缩有关，没测。”

**英文结果**　To assess whether fiber addition reduced cracking during drying, we compared films prepared with and without fibers. After 8 h of drying, the cracked area fraction was 3% for the fiber-containing film and 11% for the fiber-free film. Whether this difference arose from changes in shrinkage remains unclear.

**英文原稿**　The device is very stable. It retained 91% of its initial capacity after 800 cycles at 40 °C. It delivered 120 mAh g⁻¹ at 80 °C.

**摘要结果句**　The device retained 91% of its initial capacity after 800 cycles at 40 °C and delivered a specific capacity of 120 mAh g⁻¹ at 80 °C.

**图注输入**　“a 是压延前后电极截面，b 是电阻随压延压力变化。”

**图注**　Effect of calendering on electrode morphology and resistance. (a) Cross sections of the electrodes before and after calendering. (b) Electrode resistance as a function of calendering pressure.
