# 后缀折页索引
非空后缀按Unicode码点数值字典序排序（非UTF-16、非字素、不规范化），空文本允许，空模式拒绝；后缀起点0基，允许重叠。比较模式前缀，lower/upper两个二分找半开范围，原文位置排序输出。朴素逐码点构建现有数组，不宣称优化构建时间；查找比较仅码点测试（不含越尾检测）。模型≤1000，UI≤120码点。
## 验证
banana/ana→1,3；aaaa/aa→0,1,2；emoji例0,2；200固定样例独立切片oracle、ASCII后缀排序和区间长度校验，空/非法边界。3组Node及双宽真实浏览器运行。
## 参照/需求
- Princeton Suffix Arrays https://algs4.cs.princeton.edu/63suffix/ ：公开字符串查找/唯一子串练习，需求证据。
- CMU15-451 https://www.cs.cmu.edu/~15451-f18/lectures/lec24-sufftree.pdf ：两次二分确定全部命中。
- Yale notes https://www.cs.yale.edu/homes/aspnes/pinewiki/SuffixArrays.html ：排序后缀及子串搜索。
## 迭代
V0先写测试失败；V1真实构建/二分及oracle；V2显示排序后缀和每次二分区间；V3输入失效及实际双宽离线浏览器。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
