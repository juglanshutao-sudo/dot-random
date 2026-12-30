# 帕斯卡余数织图
双击 index.html，选择素数2、3、5、7、11；选择行数 pᵈ≤512。帕斯卡递推呈现全部三角系数模p，PNG下载，单个查询0≤k≤n<pᵈ。独立Lucas逐位计算显示进位制数字、二项式余数因子及最终积，与递推表交叉验证；行内非零数乘积∏(aᵢ+1)，pᵈ行总非零数(p(p+1)/2)ᵈ。白灰零余，其他余数各色；每值2×1像素使图案等腰布局，不作连续分形结论。仅固定素数，合数模不支持。
## 核实参考与实际需求
- [Harvey Mudd Lucas theorem Fun Facts](https://math.hmc.edu/funfacts/lucas-theorem/) 定理与行非零数推论，真实数学教学需求。
- [QMUL combinatorics notes](https://webspace.maths.qmul.ac.uk/p.j.cameron/notes/comb.pdf#page=16) 帕斯卡奇偶图、Lucas及图案。
- [AtCoder ABC251 editorial](https://atcoder.jp/contests/abc251/editorial/3995) 算法竞赛与素数模二项式计算需求。
- [University of Lyon Modern Olympiad notes](https://math.univ-lyon1.fr/~ducatez/content/Modern_Olympiad_TN.pdf#page=75) 数论学习。
## V0–V3
V0 递推与Lucas、精确大整数测试先写无模块失败；V1 两种计算及像素；V2 所有5素数最大支持深度的每系数逐项核对、所有行和总计验证，另独立500精确BigInt样本；V3 双宽5素数最小/最大深度实际查询、计数、变更清空、非法及PNG签名、无溢出。复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
