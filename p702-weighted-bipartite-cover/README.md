# 二部带权顶点覆盖
真实需求：MIT Advanced Algorithms作业提出带权二部顶点覆盖到最小割的约化，区别P397无权最大匹配与P463树覆盖。
- https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2008/7ea8b4f503e45018dcedd7e483a2d560_sol5.pdf 课程题。
- https://www.imada.sdu.dk/u/jbj/DM209/2012lecnotes.pdf 约化与残图。
- https://hochbaum.ieor.berkeley.edu/files/ieor266_11.pdf 节点权与割容量。
每侧0–24点，0–1000整数非负权，无重复边。内部使用总权+1为高容量；Edmonds–Karp增广，残图源侧S，选择L∖S和R∩S。允许零权多解，返回一个最优见证。
V0先写独立顶点子集枚举、缺模块红；V1 588案例0–6点每侧，独立穷举权重和选点覆盖，流与最优权一致；V2显示增广阶段、源侧割和原始边证据；V3实际离线双宽，零权、空侧、错误及陈旧清除。
复现 node test.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
