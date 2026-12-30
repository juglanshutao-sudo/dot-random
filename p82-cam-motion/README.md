# P82 凸轮笔尖图解
双击 index.html 即可离线。教学的理想径向直动尖顶从动件，不做可制造性、实际接触或机械安全设计。
## 核实参照和需求
- [Iowa State University: Cams](https://www.engineering.iastate.edu/~gkstarns/me325/cam1.pdf)：凸轮匀速、位移图和常见运动规律教学。
- [CMU: Chapter 6 Cams](https://www.scs.cmu.edu/~rapidproto/mechanisms/chpt6.html)：升程、休止、回程及运动关系与几何构造。
- [Ohio University ME301 Kinematics & Dynamics of Machines](https://people.ohio.edu/williams/html/PDF/NotesBook3011.pdf#page=163)：真实课程的凸轮从动件运动曲线示例及位移、速度、加速度、跃度学习需求。
## 模型与范围
理想尖顶沿固定+y方向，上升h、上休止、回程h、低休止，凸轮绕原点逆时针转动θ。每运动段归一角 u=局部角/段角。摆线 F=u−sin(2πu)/(2π)；简谐 F=(1−cosπu)/2；升程 s=hF、回程 s=h(1−F)。角速度为 rpm×6 °/s，所以速度和加速度分别对 F 的 u 一阶和二阶导数乘相应的 u 对 t 导数。几何轮廓的本体极角φ=90°−θ，半径Rb+s，转动θ后尖顶接触+y轴。默认Rb30,h20,升程100°，高休止60°，回程120°，低休止80°，60rpm。升程中点位移10mm，摆线速度144mm/s，加速度0。简谐与休止接缝加速度不连续；边界返回右侧值，360°与0°周期相同；曲线以0.5°离散绘画，连接线不能当真实接缝时间动力学。
基圆5–150mm、升程0–100mm、升/降程5–350°、高休止0–350°，总和≤360°，转速0–600rpm。零转速仍可手动查看几何位置，速度加速度为0。仅抽象尖顶轮廓，不检查压力角、曲率/凸性、形状制造性、滚子包络、弹簧动态、接触应力及故障。
## V0–V3实做
V0 先写模型测试，后实现两种曲线、导数和几何；V1 轮廓随角度真实旋转与尖顶移动；V2 三条运动曲线、阶段及选角数据；V3 无效输入、真实Chromium验证滑块、休止、周期、模式、零转速和390px。发现周期末简谐加速度边界后补测试先红、后修右侧周期一致，7/7。
node build.cjs；node --test test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。日志及真实桌面手机截图 evidence。待独立复核。
