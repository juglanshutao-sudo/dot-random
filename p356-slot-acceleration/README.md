# 旋槽加速度矢量台
固定圆盘中心、径向槽，eᵣ=(cosθ,sinθ),eθ=(−sinθ,cosθ)，相对aᵣeᵣ，牵连向心−rΩ²eᵣ和切向rαeθ，科氏2Ωvᵣeθ。合成分量径向a_rel−rΩ²，切向rα+2Ωvᵣ；转回固定xy。Ω/α逆时针正、径向速度/相对加速度向外正；r=0可给定槽轴方向，不需要自由极坐标方向，科氏仍可非零。图左几何示意非比例，右所有非零矢量同缩放。仅瞬时课堂模型，不涉及真实设备设计与控制。
公开需求：Tennessee旋转圆盘径向槽题 https://rrg.utk.edu/resources/ME231/lectures/ME231_lecture_17.pdf#page=16
Purdue相对运动与科氏符号教学 https://www.purdue.edu/freeform/me274/course-material/animations/newton-particles/
MIT旋转参照与加速度应用 https://ocw.mit.edu/courses/res-tll-004-stem-concept-videos-fall-2013/resources/rotating-frames-of-reference/
V0红、V1分量与零半径、V2同比例矢量、V3实际双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
