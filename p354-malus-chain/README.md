# 偏振链光强实验
理想线偏振片，非偏振入射首片减半，线偏振入射首片也按Malus律。后续逐片乘 cos²轴差、输出偏振方向沿该片轴。轴角模180°；以Number.toString规范十进制计算精确角差，近90°采用余角正弦，真正正交严格零。三片0°/45°/90°非偏振透射I₀/8，而双片0°/90°零。强度任意单位，零光强百分比图置零，比例未定义。忽略真实损耗、不完全偏振等。
公开需求：Fullerton 三片实验 https://physics.fullerton.edu/department/lab-schedules/lab_pages/optics/227_06_polarization/227L_Lab_6_Polarization_S22.pdf#page=5
Harvard Malus及三片演示 https://sciencedemonstrations.fas.harvard.edu/presentations/malus-law
Tennessee课堂多片实验 https://labs.phys.utk.edu/mbreinig/phys222core/Labs/summerlabs/Lab%205.html
V0红、V1模型、V2轴图/逐片表、V3真双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
