# 声波阻抗界面
理想无损平面谐波声压正入射，正实特性阻抗Z1/Z2。声压反射r=(Z2−Z1)/(Z1+Z2)，透射t=2Z2/(Z1+Z2)，反射声压可负；法向粒子速度反射分量还需按传播方向反号。强度幅值p_rms²/Z，R=r²,T=4Z1Z2/(Z1+Z2)²，理论R+T=1。规范Number十进制求阻抗差，近匹配保留微弱反射；各量仍浮点。零入射声压时实际能流零，R/T仍为界面传递系数。纯课堂理想模型，不作真实设备或医疗应用。
公开需求：Maryland波动课程正入射反射能量题 https://physics.umd.edu/courses/Phys273/williams/
Stanford波反射透射推导 https://sepwww.stanford.edu/sep/prof/waves/fgdp8/paper_html/node2.html
UTRGV声压及速度界面连续关系 https://faculty.utrgv.edu/constantine.tarawneh/Acoustics/Handouts/ReviewNotes_Chap6-10.pdf#page=1
V0红、V1数学、V2压力与能流图、V3真双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
