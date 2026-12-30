# 双电容电荷重分配
两理想电容固定上/下端符号，初始上端q=CV，隔离系统总上端电荷守恒，假定有松弛机制达最终共电压Vf=ΣCV/ΣC。静电储能差ΔU=½ C₁C₂/(C₁+C₂)(V₁−V₂)²，直接计算差而非相近储能相减；有符号转移q=Ceq(V1−V2)，正代表C1上端向C2上端转移正电荷差。规范Number十进制BigInt计算电荷加权和与电压差，再转浮点。若初始能量零，则比例未定义。纯无损连接的理想瞬态不能保证趋静；模型只比较初末平衡态、不模拟瞬态，不指导实际操作。
公开需求：UC Davis两初带电电容题 https://zhu.physics.ucdavis.edu/Physics9C-C_2021/Physics%209C_EM%20by%20Tom%20Weideman.pdf#page=88
Princeton双电容能量悖论 https://kirkmcd.princeton.edu/examples/twocaps.pdf#page=1
UT Austin共同电压与电荷守恒 https://farside.ph.utexas.edu/teaching/302l/lectures/node46.html
V0红、V1模型、V2电荷与能量图、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
