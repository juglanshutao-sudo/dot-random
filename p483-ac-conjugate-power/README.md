# 共轭功率曲面 P483
打开 index.html 离线，用理想交流戴维南一端口学复共轭匹配与实功率。
- UCSB [Maximum Power Transfer Theorem](https://web.ece.ucsb.edu/Faculty/rodwell/Classes/ECE218a/notes/impedance_matching.pdf#page=6) RMS电压与共轭条件。
- UTK [AC Power Analysis](https://web.eecs.utk.edu/~dcostine/ECE202/Spring2022/lectures/L42_out.pdf#page=16) 复功率/最大传输教学。
- Rose-Hulman [ES203 Study Guide](https://www.rose-hulman.edu/~berry123/Courses/ES203/ES203_StudyGuide.pdf#page=87) 明确受负载限制的最优问题及RMS与峰值区别。
V=.1–5 V RMS，Rs=1–100 Ω严格正，Xs/Xl∈[-100,100] Ω，Rl=0–1000 Ω。理论最优 Zl=Rs−jXs，Pmax=V²/(4Rs)，实际 P/Pmax 与效率 Rl/(Rs+Rl) 区分。固定 Xl=0 时最优 Rl=√(Rs²+Xs²)，在输入域内。归一化二维功率曲面 r∈[0,4]，净电抗比 x∈[-4,4]，40×40格中心颜色；解析最优叉及当前点（如超范围则文字说明），不代表实际硬件匹配精度。仅理想稳态、纯数学低压相量，不给设备配置或元件选择建议。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
