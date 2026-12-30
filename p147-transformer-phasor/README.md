# P147 变压相量台
双击 index.html 离线，理想交流变压器同名端、匝比和反射阻抗教学。
## 真实核实参照及需求
- [University of Illinois ECE330 Lecture 11](https://courses.physics.illinois.edu/ece330/fa2017/lectures/Lecture%2011.pdf#page=7)：理想变压器阻抗反射到原边。
- [Southern Illinois University Lesson 8: Transformer Theory](https://www.engr.siu.edu/staff2/spezia/Web332b/Lecture%20Notes/Lesson%208_et332b.pdf#page=4)：匝比和阻抗折算。
- [Nilsson/Riedel Electric Circuits 9E (UPRM teaching copy)](https://ece.uprm.edu/~jrosado/oldexams/3105/Materiales/Book-Electric-Circuits-9th-ed-J.-Nilsson-S.-Riedel-Prentice-Hall-2011.pdf#page=368)：教材相量变压器公开练习例题要求计算复负载情况下原副边和同名端参考量，教学需求。
## 模型
理想交流稳态，两电压正端均同名点；原边 I₁进入同名端，副边 I₂由同名端流出到负载，所以 a=N1/N2>0 时 V2=V1/a，I2=V2/ZL，I1=I2/a；若都定义流入同名端，副边电流相差负号。反射复阻抗 Zin=a²(R+jX)，角度不改变。负载理想无损变压器 S1=V1 conj(I1)=V2 conj(I2)=S2，以RMS相量。输入角轴为全局实轴。开路时I1=I2=0，ZL/Zin∞，仍有V2；零源也相角不可定义。复功率及独立用Zin求原边电流检查。默认N1/N2=2，V1=100∠0°V，ZL=6+j8Ω，V2=50V,I2=3−j4A,I1=1.5−j2A，Zin=24+j32Ω，P150W,Q200var。容性Q负；纯电抗P理想0。相量图电压和电流独立比例，箭头按参考方向而非时域瞬时流向；较长先画，重合短矢量可见。
范围匝数1–1000整数，原边RMS0–500V，角度±180°，R0–100000Ω、X±100000Ω，负载模长≥.01Ω以避免理想短路奇异（开路单独处理）。开路忽略负载输入。仅理想无损变压器数学模型，无励磁/漏感/铁芯损耗/磁饱和/温升及真实市电、设备规格选型、接线或任何安全保证。
## V0–V3实做
V0先六项测试后实现真正复数相量/功率；V1同名端/两电流参考图和双相量；V2负载/反射阻抗表及复功率、I1交验；V3真实Chrome升降压、感容、开路、零源、无效/390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据 evidence，待独立复核。

v0.1.1：视觉复核发现两个电流参考方向共用一个SVG路径时首支箭头不显示，拆成两条路径保证原、副边均显示独立箭头；新增浏览器DOM断言旧版红、新版绿。数学模型未改，实Chrome双宽截图和6项模型测试重跑。
