# P162 阶梯行星轮系
双击 index.html 完全离线。理想同模数、单组阶梯行星轮运动学教学。
## 三条核实参考与需求
- [MIT FUNdaMENTALs Topic 6: Epicyclic Drives](https://pergatory.mit.edu/resources/FUNdaMENTALs%20Book%20pdf/FUNdaMENTALs%20Topic%206.PDF#page=34)：载架参考系与齿轮系运动比、公开教学实例。
- [CMU Chapter7 Gears](https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt7.html)：复合普通齿轮同轴与周转轮系相对运动、实际课堂例题求未知转速。
- [Epicyclic Gear Train Synthesis](https://komunikacie.uniza.sk/pdfs/csl/2015/03/07.pdf)：Willis公式与二自由度周转轮系运动关系。
## 模型
一个太阳轮S与阶梯行星的大/小轮中P外啮合，Q与内齿圈R内啮合。P/Q同一轴刚连；各齿轮同模数，节圆中心距 S+P=R−Q（省略m/2），因此R=S+P+Q。固定观察面逆时针为正，n_p为P/Q共同的绝对自转。把各转速减去载架n_c，外啮合 S(n_s−n_c)+P(n_p−n_c)=0，内啮合 R(n_r−n_c)−Q(n_p−n_c)=0。消去行星得 n_r−n_c=−K(n_s−n_c)，K=S·Q/(P·R)。给定太阳/齿圈/载架任意两个速度可唯一求第三及n_p。锁止预置为已知速度=0，不再进行真实锁止力或扭矩分析；若两输入相同则全体刚性同转，相对转速为0（数值以16ε相对尺度判别，仅舍入）。P=Q时退化为简单行星 K=S/R。默认 S24,P30,Q18,R72，K=.2；太阳1200 rpm、齿圈固定时载架200 rpm，行星−600 rpm；载架固定、太阳1200则齿圈−240 rpm，行星−960 rpm。图按同一节圆比例展示两啮合平面及单代表行星，时刻标记为角速度积分（0–1秒），不模拟齿形、装配相位或实际齿轮动态。
各齿数8–400整数、已知速度±5000rpm，求出的第三速度可能超出此输入范围（只数学运动约束）。仅验证节圆中心距条件，不保证实际齿形、干涉、根切、多行星装配条件、强度、润滑、扭矩传递、效率或现实设备安全。
## V0–V3真实执行
V0六条测试先失败后实现双啮合；V1双平面节圆/载架与时刻；V2参考系转速及两啮合残差/锁止；V3真机Chrome齿圈/载架固定、刚体同转、非法几何、时刻、1440及320截图。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含原始日志和截图，待独立复核。
