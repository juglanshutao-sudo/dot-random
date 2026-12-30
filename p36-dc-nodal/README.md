# 直流节点验算台 · P36
双击 index.html。用支路 CSV 编辑带电阻、独立电流源、独立理想电压源的线性直流网络；求解参考地 0 与非地节点电压、所有支路电流及功率、选节点 KCL 逐项、完整 MNA 方阵、CSV。提供分压、非地电压源（超节点等价）、混合源及浮接反例。连接图是网表方向图，不是标准电气符号、真实布线或空间位置；线交叉不是节点，圆点才连接，复杂网络以表格和网表为准。

## 来源与公开教学需求
1. [MIT OpenCourseWare: Circuit Analysis using the Node and Mesh Methods](https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/9d19116cbabeada1c98004a4367a0ee0_nodal_mesh_methd.pdf#page=9)：实际教学练习含电流源节点法，公开需求是列电路方程、理解已知与未知而非虚构使用者调研。
2. [MIT 6.01SC Circuits](https://ocw.mit.edu/courses/6-01sc-introduction-to-electrical-engineering-and-computer-science-i-spring-2011/MIT6_01SCS11_lec07.pdf#page=55)：节点电压法减少未知量；本作通过 B 矩阵统一处理理想源。
3. [All About Circuits: Special cases in nodal analysis](https://www.allaboutcircuits.com/technical-articles/special-cases-in-nodal-analysis/)：两非地节点之间的电压源以超节点及压差约束处理；本作是增广系统等价形式而非受控源全功能仿真。

## 规则
每行 name,type,from,to,value，分隔逗号，无表头。R 电阻值 Ω；I 的值以 from→to 为正 A；V 值为 V_from−V_to (V)。支路的计算 I 也按 from→to，负值真实反向。P=(V_from−V_to)I，吸收为正、供能为负。矩阵未知量为非地电压 v 和理想电压源电流 i_V；装配 [G B; Bᵀ 0] [v;i_V]=[j;e]。电阻 g=1/R 的贡献为对角 +g、非对角 −g；电流源从节点 j 注入为正，电压源的 B 列按 from +1、to −1。地电压0固定。自适应行尺度部分主元，相对主元<1e−12判近奇异；主元比<1e−6显示病态警告，并非严格条件数。仅通过理想电流源连接的浮接网络没有电位锚；必须存在经 R/V 到地的路径。重复/冲突/理想源闭环可能不可唯一求解，程序拒绝，不声称故障具体原因唯一。物理可用范围和电阻、电压、电流上限仅为教学输入限制；最多12个非地节点24支路。受控源、交流/暂态、非线性、电气安全、器件额定与温度不包含。

## 手解与阶段
V0：测试先行，缺模块红灯；7个模型测试。12V分压电路由2kΩ和4kΩ分压得到 8V、2mA，电压源支路按 from→to 为 −2mA，源功率 −0.024W。非地源 V_A−V_B=3、A接2Ω及B接1Ω，解 A=2V,B=−1V，电压源电流−1A；电阻功率总3W由源提供。0V理想源合法，R=0拒绝。
V1：构建内嵌页、自定义网表、节点 KCL、图、矩阵、导出。
V2：Chromium 实测精确分压、非地源、KCL 选择、下载、仅电流源浮接、理想电压源冲突、空网表/无陈旧输出、390px、离线请求；桌面与窄屏截图保存。
V3：完整有符号功率与电压源约束审计、图节点留边避免标签裁切；明示线交叉不是节点。数学与数值教学，不能用于实际设备验收。
复现：`node build.cjs`、`node --test test.cjs`、`CHROME_BIN=/path/to/chromium python browser_test.py`。evidence 保存 red/green 日志和最终截图。作者自测，不等同独立审核。
