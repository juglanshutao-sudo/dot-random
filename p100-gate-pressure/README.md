# P100 静水闸板图解
双击 index.html 完全离线。倾斜平面矩形闸板单侧静水合力与压力中心教学。
## 三条核实来源和需求
- [University of Illinois TAM210 Lecture39](https://courses.physics.illinois.edu/tam210/sp2018/Lectures/Lect39_revised.pdf#page=4)：矩形闸板梯形压力分布、宽度积分、合力作用线。
- [University of Texas Austin: Forces on Flat Gates](https://caee.webhost.utexas.edu/prof/kinnas/319LAB/slides_s23/flat_gates_c.pdf#page=7)：平面矩形板、压力中心与微分条带。
- [University of Texas Austin CE319F Lab2 Hydrostatic Forces](https://caee.webhost.utexas.edu/prof/kinnas/319LAB/Lab/lab%202-HydroStatic%20Forces/Lab2Statics.htm)：公开实验任务要求计算和测量不同水深平面静水压力，实证教学需求。
## 模型
单侧静止、均质不可压流体；两侧相同大气压，另一侧无流体，考虑净表压。板长 L、宽 b、顶端深度 h（负值在水面上），倾角α从水平起，沿板 s=0…L。局部深度 h+s sinα，p(s)=ρg max(0,h+s sinα)。湿段起点 a=max(0,−h/sinα)并裁切在L；水平板特殊处理。湿长 ℓ=L−a，湿段顶深 H=max(0,h+a sinα)，平均深度 H+ℓ sinα/2，F=ρg bℓ(H+ℓ sinα/2)。压力中心 s_cp=a+ℓ[H/2+ℓ sinα/3]/[H+ℓ sinα/2]，合力关于板顶矩 F s_cp，垂直板面方向。F=0时压力中心无定义。横向宽度为纸面外方向，由对称性合力位于中宽。图均为示意；实体水箱几何未设置，上色仅深度区域，为压力分布图而不是结构设计图。
默认垂直L3,b2,h0,ρ1000,g9.81，合力88.29kN，压力中心沿板2m，矩176.58kNm；顶深−1m，湿段起点1，湿长2，合力39.24kN，CP=1+4/3m；水平顶深2m，合力117.72kN，CP=1.5m。独立10000点中点积分验证倾斜、部分浸没与整浸没条件。L/b .1–50m，h−50…100m，α0…90°，ρ100–2000kg/m³，g .1–20m/s²。忽略流动、波浪、瞬态、两侧液体、板变形、连接、密封、材料强度及实际安全载荷，纯教学模型。
## V0–V3实做
V0 6条解析/独立积分/边界测试先失败再实现；V1 倾板及液面、压力方向和合力示意；V2 压力面积图、湿面积积分及CP与形心；V3 真实Chrome验证全浸/分浸/水平/干燥、角度输入/非法清空、390px。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含日志及桌面/移动真实截图。待独立复核。

v0.1.1：视觉复核发现压力坐标轴的开放路径默认填充为黑色三角形，改为 fill=none，图例调整为橙色CP和紫色湿面积形心虚线；不改变任何数学模型。真实入口增添坐标轴填充断言，旧版红→新版绿；六项模型及双屏截图重跑。
