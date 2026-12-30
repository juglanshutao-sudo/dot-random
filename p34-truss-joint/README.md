# 桁架结点会算台 · P34
离线打开 index.html，编辑 CSV 几何和集中力，指定未知支点作用轴，求解所有杆轴力和反力；全桁架图以绿色/红色表示拉压，选结点看实际自由体向量分量，查看 A·F=b 原矩阵及最终整体力、力矩残差。所有力用 kN、坐标 m，正拉负压；箭头仅方向，图形箭头不与力成比例。可导出原精度 CSV。

## 来源与需求
1. [Engineering Statics, Method of Joints](https://engineeringstatics.org/method-of-joints.html) 逐结点两条力平衡，也指出可同步列全部方程作矩阵解；教学习题的大矩阵人工解算是公开需求。
2. [Engineering Statics, Trusses](https://engineeringstatics.org/Chapter_06-trusses.html) 二力杆、集中荷载、铰接、几何简化；使用理想模型、不误作结构安全。
3. [Engineering Statics, Stability and Determinacy](https://engineeringstatics.org/Chapter_05-stability-and-determinacy.html) 方程和未知数计数不是充分独立性保证；本作以高斯部分主元检查退化。
来源是公开教材例证，不虚构工程师访谈。

## 模型与边界
节点 i、j 的杆，方向余弦 c=(xj−xi)/L，s=(yj−yi)/L。拉为正，同一未知量在 i 行列为(c,s)、j 行列为(−c,−s)。pin 产生 x,y 两未知力，roller-x/y 指轴向支反力一项（不代表具体自由方向命名）。对每节点按 ΣFx=ΣFy=0 装配方阵，b=−外力。只解 m+r=2j 的静定候选，不推断非方阵一定是超静定还是机构。高斯部分主元；绝对主元<1e−10 拒绝，最小/最大消去主元比<1e−5 警示（并非严格矩阵条件数）；整体 ΣFx、ΣFy、ΣM₀ 与结点残差并列。坐标力限定±1e5、杆长≥1e−9，节点 2–12、杆≤24。复杂图形标注可能重叠，可检查精确表格。极近奇异系统不保证有限精度准确，面向静力学教学，完全不分析材料、刚度、屈曲、失稳、承载力等真实安全性能。

## V0–V3
V0 先编写5类测试，缺模型红灯后建立方向余弦、方阵、主元拒绝、整体残差；三角形手解 AB=4kN、AC=BC=−2√13kN，Ay=By=6kN，水平力用力矩平衡独立验证。
V1 完成独立离线页、自定义 CSV、两个静定预设/共线反例、矩阵和自由体、下载原始浮点结果。
V2 Chromium 真运行：读数与矩阵、自由体切换、导出数值容差、奇异拒绝、Warren 图、空输入陈旧缓存清理、390px 无页面横溢、请求离线。作者测试不是独立评审。
V3 杆图区分各方向支承的示意符号、验算卡和教育限制；复现证据保留。
`node build.cjs`、`node --test test.cjs`、`CHROME_BIN=/path/to/chromium python browser_test.py`。证据在 evidence（含桌面和窄屏实际截图）。独立评审待执行，未提交 GitHub。
