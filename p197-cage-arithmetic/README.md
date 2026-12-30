# 算术笼谱
四原创3/4/4/5阶KenKen规则谜题；按格填数、清除、撤销、提示、检测约束。两个格子减大减小、除大除小，顺序无关。随机拉丁方相邻笼，逐笼完整组合枚举和行列约束回溯，生成只接受唯一解。未保证人力不试错即可解。
- [KenKen 官方玩法](https://www.kenkenpuzzle.com/learning) 笼及行列规则。
- [官方 FAQ](https://www.kenkenpuzzle.com/faq) 除减顺序及课堂需求。
- [Education Development Center](https://elementarymath.edc.org/resources/introducing-kenken-puzzles/) 课堂算术逻辑使用需求。
未使用外部关卡和素材。V0先红唯一性、减除与冲突；V1 生成和笼元组精确搜；V2 可编辑/撤销/提示；V3 两宽四关真实操作。node --test test.cjs；python build.py；CHROME_BIN=实际Chromium python browser_test.py。双击离线。
