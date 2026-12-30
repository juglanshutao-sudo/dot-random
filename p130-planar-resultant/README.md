# P130 参考点力矩图
双击 index.html 离线教学平面外力系等效简化、力矩和力偶。
## 三条核实参照及需求
- [Engineering Statics: Statically Equivalent Systems](https://engineeringstatics.org/statically-equivalent-systems.html)：任一点的合力及等效力矩简化。
- [Engineering Statics: Equivalent Transformations](https://engineeringstatics.org/equivalent-tranformations.html)：力移动、Varignon定理、力偶及公开例题。
- [Engineering Statics: Couples](https://engineeringstatics.org/Chapter_04-couples.html)：在线交互例题要求改变力矩参考点并观察自由力偶不变，实际教学需求。
## 模型
+x向右、+y向上，逆时针正。每个力输入作用点(x,y)与Fx,Fy。合力 R=(ΣFx,ΣFy)，关于参考点 A 的力矩 M_A=Σ[(x−Ax)Fy−(y−Ay)Fx]+自由力偶。原点矩 M_O，移点关系 M_A=M_O−AxRy+AyRx。若R非零，等效单力线上距离A最近点 r=A+(M_A/|R|)(Ry/|R|,−Rx/|R|)；沿其方向R，满足叉积矩。若R为零且M非零，纯力偶无单一作用线；两者均零为平衡。用8ε乘分量尺度区分机器误差的极小残差与物理非零；力尺度为各力模长和，力矩尺度为各叉积乘积绝对值和与自由力偶之和，报告原始数值不归零。作用线若太远图中不画、有限数值仍显示；接近数值边界时舍入不应被当作真实力差。位置和力箭头分别缩放，位置采用等xy尺度，箭头长度不是原坐标单位。
例如F(3,4)作用于(2,1)，原点矩5Nm，R=5N。相反两竖直力±25N、间隔4m，合力0，力偶100Nm与参考点无关；同一直线上相反力为平衡。输入1–10力，点和参考±20m，力分量±1000N，自由矩±10000Nm。仅刚体力系数学等效，无内部应力、约束反力或实体结构承载安全。
## V0–V3实做
V0六条先红后绿手算/参考点平移/纯力偶/作用线/非法测试；V1力点编辑、矢量图及作用线；V2各项矩与参考变换残差；V3真实离线Chromium一般/纯力偶/平衡、参考点变动、增删、空值清空和390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。证据 evidence，待独立复核。
