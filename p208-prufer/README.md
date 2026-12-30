# 树叶序列机
n=2–32（UI≤20），标签0…n−1。编码校验n−1条边、无自环/重复、连通，故树；反复删除最小编号叶并记录邻点。解码出现次数+1作度，逐项取最小度1点连当前符号，并递减；末两点连接。n=2允许空序列。实际步骤可推进；编码移除后的边显示，解码增添的边显示。
## 验证
已知路径、星形语义与n2边界；穷举n2..5所有Prüfer序列155个（1+3+16+125），decode→encode完全一致，独立边数、唯一边及每点degree=1+出现次数校验。非法环、不连通、重复边、序列长度/符号拒绝。3组Node及1440/320实际离线操作。
## 参照/需求
- MIT 18.212 https://math.mit.edu/~apost/courses/18.212_2021/lectures/18212_lecture19.pdf ：最小叶编码。
- Colorado CSCI2824 https://home.cs.colorado.edu/~srirams/courses/csci2824-spr14/trees-31.html ：标号树与Prüfer。
- MSU Math481公开作业 https://users.math.msu.edu/users/magyarp/Math481/Old.html ：编码解码及度数关系练习。
## 迭代
V0测试先写失败；V1真实双向算法、穷举；V2图与步骤；V3非法/失效及1440/320实测。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测非独审。
