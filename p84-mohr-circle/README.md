# P84 应力双角圆 v0.1.0
双击 index.html 离线教学。平面应力坐标变换、莫尔圆和主方向。
## 核实参照与需求
- [Engineering LibreTexts: Chapter 12 Stress Transformation](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/12%3A_Stress_Transformation)：明确课程要求用公式和莫尔圆求最大、最小主应力及指定面的应力。
- [Cal Poly Humboldt: Stress Transformations](https://eng.libretexts.org/Courses/California_State_Polytechnic_University_Humboldt/Mechanical_Behavior_of_Material/Chapter_5%3A_Stress_Transformations)：莫尔圆中心、半径、双倍角与应力变换示例。
- [Roylance: Tensor Transformations](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_of_Materials_%28Roylance%29/03%3A_General_Concepts_of_Stress_and_Strain/3.03%3A_Tensor_Transformations)：张量变换及主应力特征值、莫尔圆几何。
## 模型及约定
原始σx、σy、τxy∈[-1000,1000] MPa，法向拉正，+τ为+x面沿+y、+y面沿+x。坐标轴逆时针转θ（-180°至180°），C=(σx+σy)/2，d=(σx−σy)/2，R=hypot(d,τxy)，u=d cos2θ+τxy sin2θ，v=−d sin2θ+τxy cos2θ。σx′=C+u，σy′=C−u，τx′y′=v。莫尔图τ轴向上，所以x′面点顺时针转2θ；y′面配对点为(σy′,−τx′y′)。图以C为中心局部缩放，竖虚线经C标示τ正向，不是σ=0纵轴。方向不同的教材可能画τ正向下；不要混用。
主应力面内σ1,2=C±R；最大面内切应力R，主方向 θp=.5 atan2(τxy,d)，正最大切应力方向 θp−45°。若R=0，主方向和切应力取向无唯一性，不显示虚假方向。平面应力σz=0，绝对最大三维切应力为 max(σ1,σ2,0)−min(σ1,σ2,0)的一半。默认σx80,σy20,τxy40，C50,R50，σ1=100,σ2=0，θp≈26.565°；θ=45°时σx′90,σy′10,τ′−30。等双轴50/50/0，面内R=0而三维最大切应力25。校验迹、行列式、圆半径。应力箭头示意方向与相对尺寸，不是实际构件，也不含失效准则、材料、应力集中或真实安全评估。
## V0–V3 实际迭代
V0测试先于模型，6/6覆盖手算、角度、主方向、纯等轴和不变量。V1应力单元旋转与莫尔圆双角联动。V2主方向快捷、面内/三维区分和残差。V3参数失效、非法角度回退、真实Chromium角度/主方向/最大面内切应力/等双轴/纯剪/空值及390px验证。
node build.cjs；node --test test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。证据见 evidence，待独立复核。
