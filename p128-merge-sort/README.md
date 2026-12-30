# 归并层析台
打开 index.html；输入1–48条 A:B 整数记录(−999..999)，逗号分隔。用(A,B)字典序稳定归并，两个键完全相同取左侧；原始ID标记展示相对顺序，ID不参与实际比较。严格逆序按同一复合键，等值不计。自底向上 width=1,2,4... 实际逐段归并，右取较小项时左边剩余数量是跨段逆序数；每次真实合并保存局部段/输出与全局快照。快照用于教具，不宣称真实算法空间成本。
## 验证
手算[2:1,1:2,2:1,1:1] → ID [3,1,0,2] 严格逆序4；100固定随机数组与独立数组排序(加原ID保证稳定)和O(n²)逐对逆序oracle全部一致，并逐层计数和等于总数；非法格式/空模型边界。3组Node测试，离线真实双宽浏览器调整步骤和校验。
## 参照/需求
- Cornell CS2110 https://courses.cis.cornell.edu/courses/cs2110/2026sp/lectures/lec07/ ：稳定归并与相等选左。
- Princeton Inversions https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Inversions.html ：严格逆序定义。
- CSU公开Assignment3 https://www.cs.colostate.edu/~cs320/Fall21/more_assignments/PA3/ ：归并计算逆序作业，真实教学需求。
## 迭代
V0测试先写未实现失败；V1稳定双键模型和独立oracle；V2真实层/左右和输出；V3失效状态及离线实操。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测非独立审查。
