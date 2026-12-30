# 集合分组索引
集合分割的规范限制增长字符串（RGS）把不可区分组变成唯一表示，可用于组合对象索引和枚举。Knuth文档讨论按块数反排名，DTU资料给出RGS语义，Waterloo JIS研究Bell数计数的组合对象。此工具覆盖全部块数、不含重复组标号；元素1…n、n=0–25，标签从0开始，数值字典序，0起排名。剩余 r、有 k 组时可加到任一旧组或建立新组，因此 F(r,k)=kF(r−1,k)+F(r−1,k+1)。Bell=F(n,0)。rank累加更小旧标签的完成数；unrank根据区间大小跳过分支。BigInt准确计数，空集合仅1种。不是整数拆分，也不是聚类统计。
## 迭代
V0 先写独立将任何新元素加入实际组数组或新组的全枚举、按数值字典序排序断言，缺模型失败；V1 n0–8共5296真实分组全部rank/unrank及25点独立Bell二项递推核验；V2 双向编码、分组见证与跳过数表；V3 真实离线1440/320，边界及空集合、大BigInt、无效/清旧状态，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://www-cs-faculty.stanford.edu/~knuth/papers/poly-Bernoulli.pdf — 固定块数反排名（本文覆盖所有块数，自己的递推）。
- https://www.imm.dtu.dk/~paupo/publications/Sivatki2005aa-Synthesis-driven%20Derivation%20of-.pdf — RGS规范与Bell计数。
- https://cs.uwaterloo.ca/journals/JIS/VOL26/Beyene/beyene13.html — 集合分割与Bell对象研究。
