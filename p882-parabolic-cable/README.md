# P882 悬索的水平力：水平投影均布荷载

直接打开 `index.html`。调整跨度 L、垂度 h、沿水平投影的均布竖向荷载 w、截面位置 x/L；同时观察等比例曲线、张力分布、索长和左右支座力。与 P404 的自重悬链线不同，这里 w 的分母是水平长度，不是弧长。

## 公共资料和现实需求
- University of Colorado Boulder [Single Cable, Uniform Load](https://civil.colorado.edu/~hearn/cable/CableSingleUniform.pdf)，给出等高支撑、均布载荷、截面拉力和支座反力的分析示例。
- Caltech [ME35a 静力学期末复习](https://www.its.caltech.edu/~me35a/Final_preparation.pdf#page=6)，均布水平荷载、水平张力和切向张力的教学材料。
- Texas A&M [ARCH 331 Architectural Structures lecture notes](https://faculty.arch.tamu.edu/anichols/courses/architectural-structures/notes-331/files/01_package_L8tKauA-1-200.pdf#page=86)，悬索几何与索长、张力分布教学依据。
- Colorado [Structural Analysis Lecture Notes](https://ceae.colorado.edu/~saouma/files/Saouma-Structural-Analysis-Lecture-Notes.pdf#page=189) 推导水平投影分布荷载的微分方程。悬索静力平衡、受力图的教学是真实公开需求，非工程验算服务或真实结构设计任务。

## 假设和推导
两端等高、完全柔性、只承受轴向拉力，w>0 恒定沿水平投影分布。坐标 x 从左支座向右，y从最低点向上。R_A=R_B=wL/2，H=wL²/(8h)。切开左段，切面拉力向右为正；V=wx−R_A；T=√(H²+V²)，斜率 y'=V/H。y=4h(x/L−1/2)²。几何弧长 S=L/2[√(1+u²)+asinh(u)/u]，u=4h/L。
教材公式和画图边界一致：x=0、L 时 y=h；中点 y=0，T=H，V=0；对称点 V 互为相反数。索长用解析式并独立 Simpson 数值积分验证。所有 kN、kN/m 与 m 都为教学输入的单位。未包含材料伸长、弯曲刚度、风载、索自重修正、预应力、施工、安全系数和强度验算，不可用于实际工程。

## 测试
node test.cjs 预先编写并红绿验证，共 1299 项（对称、受力、导数、独立弧长积分和边界）通过，最大数值比较差约 4.60e−11。node build.cjs 复建单文件；node dom_smoke.cjs 的 mock DOM 控件、剪切点与预设通过，只是非浏览器测试。CHROME_BIN=/path/to/chromium python browser_test.py 可作实际 1440/320 离线浏览器检验；当前作者的真实浏览器进程启动受环境限制，未声称截图或实际布局通过。
