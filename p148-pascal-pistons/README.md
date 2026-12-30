# P148 液压等积图
双击 index.html 离线。理想液压活塞帕斯卡力放大与排量约束，纯数学教学。
## 三个核实参照及需求
- [OpenStax University Physics 1: Pascal's Principle and Hydraulics](https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics)：等高、无摩擦活塞压力增量传递及面积比。
- [University of Illinois Physics 101 lecture handout](https://courses.grainger.illinois.edu/phys101/sp2020/handouts/handout18.pdf#page=8)：公开课堂题要求比较双活塞输入输出功和位移，是实际教学需求证据。
- [DePaul PHY171 Lecture18](https://condor.depaul.edu/asarma/Teaching/Winter2012/PHY171/LEC171/feb29Lec18post.pdf#page=11)：不可压缩液体的输入下压与输出上升的排量关系。
## 理想假设与结果
封闭不可压液体，准静态、忽略损失/泄漏/活塞质量和液位高度差，压强为施力造成的增量Δp，不是绝对总压强。A1/A2为有效作用面面积。F1输入下压增量，F2输出可平衡的向上力增量。Pascal原理 Δp=F1/A1=F2/A2，F2=F1·A2/A1；体积守恒 A1 s1=A2 s2，s2=s1 A1/A2。理想机械功 W1=F1s1=W2=F2s2。输入位移和力为给定的准静态参数，不模拟唯一动态响应；F1=0但s1≠0时仅展示几何运动约束和零附加功，不能推断自发举升。默认A1 10cm²,A2 50cm²,F1 100N,s1 10cm：压力100kPa，F2 500N，s2 2cm，排量100cm³，功10J。交换面积则力变小、位移增大。1cm²=1e−4m²，1cm=1e−2m，排量cm³。两柱宽按√面积作圆活塞直径比例，位移使用统一比例自动缩放，不是实物尺寸；力箭头相对缩放。当前进度仅参数上比例位置展示，不代表真实时间。
参数A1/A2 1–100cm²、F1 0–1000N、s1 0–50cm。该范围是纯数学演示，不是实际安全范围。无实际压力源、管路、密封/摩擦、能量损失、液体静压差、压力容器、载荷结构、材料、装置行程限制或实际机械选型/安全使用建议。
## V0–V3
V0六条测试先失败再实现力/排量/功。V1两个活塞运动和力箭头。V2输出表与压力、排量、功残差，面积交换和进度。V3真实Chrome比例/进度/反转/零源/空值与390px。node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence含日志及截图，待独立复核。
