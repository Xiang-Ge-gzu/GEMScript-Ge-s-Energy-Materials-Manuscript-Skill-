---
name: origin-scientific-plotting
description: >-
  Automates scientific data processing and publication-grade Origin (.opju)
  graph creation and modification via Python, win32com, and LabTalk (e.g.,
  Raman baseline correction and peak deconvolution, LSV/CV/GCD/EIS plotting,
  zoomed inset layouts, legend/naming standardization). Use this skill whenever
  the user asks to modify, fix, re-plot, or build scientific figures inside an
  Origin (.opju) project file.
---

# Origin Scientific Plotting & Modification Skill

本技能提供一套经过实战验证的 **Python + Origin COM (`win32com`) + LabTalk** 科研绘图自动化工作流，用于在原有 Origin 工程（`.opju`）基础上安全地完成数据核查、基线校正、多峰拟合、电化学曲线重绘、局部放大插图排版及图例规范化。

---

## 1. 核心执行原则与安全规范

1. **先备份、后修改**：覆盖用户原始 `.opju` 文件前，必须先同目录创建安全备份（如 `<原名>_修改前备份.opju`），并在工作簿/图窗层面保留用户原有原始数据与旧图窗，新增清晰命名的修正工作簿和出版级图窗。
2. **沙盒内处理、按需交付**：
   - 将原始数据与 `.opju` 复制到临时目录（`scratch/`）进行计算、建模与绘图；
   - **内部视觉校验**：通过 `expGraph` 导出临时预览图到 `scratch/` 并用视觉工具逐张检查曲线重合度、坐标轴、图例与文字是否重叠；
   - **严守用户交付要求**：除非用户明确要求导出 PNG/TIF，否则**只将更新后的 `.opju` 保存回目标目录，绝不向用户目录倾倒多余 PNG 文件**。
3. **防止后台 Origin 进程堆积死锁**：
   - 优先使用独立实例 `win32com.client.Dispatch("Origin.Application")`（避免单实例 `Origin.ApplicationSI` 被残留进程锁死）；
   - 务必通过 `atexit` 注册退出清理函数，退出前执行 `app.Execute("doc -s;")`（清除未保存弹窗标记）再调用 `app.Exit()`，防止隐藏 `Origin64.exe` 进程达到并发上限导致 `CO_E_SERVER_EXEC_FAILURE`。
4. **正确加载含数据的工程**：
   - 必须调用 **`app.Load(path, False)`**；严禁传 `True`（`True` 表示仅加载空模板，会清空所有工作表数据与曲线）；
   - 若在同一 COM 会话中连续加载第二个 `.opju`，必须先执行 **`app.Execute("doc -s;")`** 清除前一个工程的未保存状态标记，避免隐藏弹窗导致进程挂起。

---

## 2. Origin COM 与 LabTalk 零踩坑工程准则

### 2.1 数据写入与列属性指定
- **逐列写入防转置**：永远使用 **`sh.Columns(ci).SetData(arr_1d.tolist(), 0)`** 逐列写入 1D 列表，切忌直接对 `app.PutWorksheet` 传入 2D 转置数组导致行列颠倒。
- **显式设置 X/Y 列类型**：在 LabTalk 中用数字明确指定列属性，绝不依赖易混淆的 COM 枚举值：
  ```labtalk
  win -a MyBook; page.active = 1;
  wks.col1.type = 4;   // 4 = X 列
  wks.col2.type = 1;   // 1 = Y 列
  ```
- **窗口短名规范**：使用 `newbook` 或 `win -r` 命名工作簿/图窗时，**短名必须为纯字母数字（不含下划线 `_`，长度 ≤ 12 字符）**（例如 `LSVClean`、`Fig2LSV`、`Fig3Raman`），完整的易读标题写入 COM 属性 `.LongName`。

### 2.2 版面、坐标轴与文本排版
- **禁止随意改写 `page.width` / `page.height`**：直接以 `win -t plot origin;` 创建标准全尺寸图页，仅用百分比控制图层框体（如 `layer.left = 18; layer.top = 10; layer.width = 74; layer.height = 74;`），避免单位误判导致画布缩成几毫米。
- **出版级标准轴框配置**：
  - 粗黑全封闭四边框（`layer.x.thickness = 2.5; layer.y.thickness = 2.5; layer.x2.showAxes = 3; layer.y2.showAxes = 3;`），上下右轴隐藏刻度（`x2.ticks = 0; y2.ticks = 0;`）；
  - 统一 `Arial` 粗体标签与标题：文本加粗用 **`\b(...)`**，斜体用 **`\i(...)`**，上标 **`\+(...)`**，下标 **`\-(...)`**；微米/微安符号优先直接写 Unicode **`μ`**（避免 `\g(m)` 在粗体 Arial 中畸变）。
- **像素级左对齐图例**：
  - 改写原生 `legend.text$` 并用 `+ char(10)$ +` 换行（配合 `legend.attach = 2; legend.background = 0;`），避免逐条建文本框导致左缘参差不齐；
  - 图例必须置于图层内部空白区，严禁压线或越出左纵轴。
- **单行单句调用 LabTalk**：Python 中通过封装 `lt(cmd)` 逐条执行干净的 LabTalk 语句（不夹杂 `//` 注释、不堆砌超长多行块），并打印返回 `False` 的警告以便即时排错。

### 2.3 填充面积峰与局部放大插图（Inset）
- **半透明填充子峰**：
  ```labtalk
  layer.plot = 2;
  set %C -c color(195,95,25); set %C -w 750;
  set %C -pf 1; set %C -pfv 2;
  set %C -pfb color(225,130,55); set %C -t 42;
  ```
- **双图层局部放大插图（Inset）**：
  1. 用 `layer -n; page.active = 2;` 新建插图层并 `plotxy ... ogl:=[GraphName]2!;`；
  2. 将插图框置于主图空白区（如 `layer.left = 36; layer.top = 30; layer.width = 33; layer.height = 33;`），与主图图例、主曲线和基线均留足留白；
  3. 用独立 `label -s -n insX` 与 `label -s -n insY`（`insY.rotate = 90; attach = 2;`）显式设置插图横/纵轴标题，精准控制与刻度数字的间距，彻底杜绝文字碰撞。

---

## 3. 典型科研绘图标准化工作流

### 工作流 A：拉曼光谱去基线与宽区间多峰拟合（如水系/共晶电解液 O–H 峰）
1. **数据对齐核查**：将原始 `.txt` 各列与原 `.opju` 列特征逐一比对，确认样品归属，杜绝实验室代号（如 `S1`、`S1-AddB`）混用。
2. **无峰区线性基线扣除**：在两侧真正无峰区间（如 `2450–2680 cm⁻¹` 与 `3690–3820 cm⁻¹`）锚定线性基线，消除斜坡荧光背景。
3. **宽区间联合分峰（剥离邻峰干扰）**：
   - 在宽区间（如 `2700–3800 cm⁻¹`）执行加权非线性最小二乘（Levenberg–Marquardt）联合拟合；
   - 对尖锐分子内振动背景峰（如 `2800–3130 cm⁻¹` 的 $\text{C--H}$ 或共溶剂邻峰）采用 **Pseudo-Voigt** 峰型剥离，对非均匀展宽的氢键 $\text{O--H}$ 子带采用 **4 个高斯峰**（Strong / Medium / Weak H-bond / Free $\text{H}_2\text{O}$），并在 4 个 $\text{O--H}$ 峰内严格归一化面积占比。
4. **双视图交付**：
   - **正文主图（`3000–3800 cm⁻¹`）**：绘制扣除基线及 $\text{C--H}$ 背景后的纯 $\text{O--H}$ 谱线 + 4 个半透明填充高斯子峰 + 黑色虚线累积拟合曲线 + 各峰面积百分比与 $R^2$；
   - **SI 宽区间验证图（`2750–3800 cm⁻¹`）**：绘制扣基线实验谱 + 灰色填充的被剥离 $\text{C--H}$ 背景峰 + 4 个 $\text{O--H}$ 子峰 + 全区间总拟合曲线（展示高 $R^2$），并在工作簿内附 `FitSummary` 汇总表。

### 工作流 B：LSV / 电化学稳定窗口图与局部放大插图
1. **原始数据法医级核查**：逐列比对原始测试文件与原 `.opju` 工作簿在关键电位点（如 `0 V`、`2.0 V`、`3.0 V`）的电流值，排查曲线漏标、图例错位、扫描模式（是否为含回扫的 CV 圈）与单位换算（`A` → `mA` / `μA`，是否除以电极面积）。
2. **正向阳极扫描提取**：若原始数据为 `0 → V_max → 0` 往返扫描，提取纯净正向扫描段（`0 → V_max`）消除交叉回扫环，使氧化分解起始电位与电流对比一目了然。
3. **统一全篇命名与配色**：将原始代号全部替换为论文统一名称（如 `Base-AddA` / `Base` / `Base-AddB`），配色与全文其余子图保持 100% 一致；若存在额外参比电解液（如低浓/高浓对照样），可同时构建精简主图版与完整对照版两张图窗供作者按正文取舍。
4. **主图 + 局部放大插图**：主图采用 `mA` 展示全电位窗趋势，插图采用 `μA` 放大关键工作窗口（如 `1.5–2.5 V`），确保主/插图曲线、图例与坐标轴标题零重叠。

---

## 4. 交付前 8 项视觉与数据自检清单

在将最终 `.opju` 复制回目标文件夹前，必须通过临时预览图逐项核验：
- [ ] **样品归属与图例 100% 匹配**：每条曲线的颜色、图例文字、数值大小与原始数据及论文结论完全一致，无遗漏或错位。
- [ ] **命名规范统一**：所有工作表列长名、图例已由实验室代号统一为论文正式命名，化学式上下标正确。
- [ ] **曲线完整可见**：X/Y 轴范围覆盖全部核心数据特征，未因列类型设错（X 误作 Y）或范围不当导致曲线消失或截断。
- [ ] **拟合优度与物理自洽**：多峰拟合累积曲线与实验谱紧密贴合（$R^2 > 0.99$），无未剥离的邻峰拖尾伪影，子峰百分比之和等于 100%。
- [ ] **零文字碰撞**：主图与插图的坐标轴标题、刻度数字、图例、百分比标注与曲线之间均无重叠或越界。
- [ ] **字体与线宽统一**：全图使用粗体 Arial，边框线宽、数据线宽、虚线样式协调清晰。
- [ ] **安全备份与目录整洁**：原文件已做备份，目标目录无残留临时脚本或未经要求的 PNG 文件。
- [ ] **后台进程零残留**：确认 Origin COM 实例已正常 `Exit()`，无僵尸 `Origin64.exe` 进程残留。
