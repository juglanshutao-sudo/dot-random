# 棱镜最小偏向角 P498
离线打开 index.html。理想两面折射、相同外介质的棱镜角度与最小偏向课堂教学。
- Arizona [Qualification of Optical Materials](https://wp.optics.arizona.edu/jcwyant/wp-content/uploads/sites/13/2016/08/Qualification-of-Optical-Materials-Notes.pdf#page=13) 对称最小偏向和光路可逆解释。
- Rose-Hulman [Prism laboratory theory](https://www.rose-hulman.edu/Class/phao/PH/JOW/Ph113%20Labs/Physics_lab_manual/chapter_5/prism-1/prism-1.html) 真实课程测角理论需求。
- MSU [Dispersing Prisms notes](https://web.pa.msu.edu/courses/2011fall/phy431/LecNotes/PHY431-Notes-DispersionPrismsAberrations.pdf#page=3) 两面折射公式。
1≤n₀<n₁≤3、A=10–80°、i=0–89.9°，外介质两侧相同。r1=asin(sin i/η)，r2=A−r1；允许有符号r2和出射角为负，表示相对于第二面法线的方向。|η sin r2|>1发生全反射，1e−12容差标临界掠射且不算正常透射。对称路径ηsin(A/2)<1（扣除1e−12容差），否则不存在正常透射；若最小i*>89.9°，仅理论报告不自动设入参。仅理想两面几何，未判定有限棱镜实际入射点、边长、光束和能流；图独立展示最小点对称几何，不代表当前 i。无真实光学设备操作。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
