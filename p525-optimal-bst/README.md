# 频率择根实验台

需求证据：Jeff Erickson 算法教材 §2.8 给出固定成功查询频率的静态最佳 BST；Knuth 原始论文研究加权路径长度与动态规划（另含失败查找的更一般情形）；DePaul 课程用查询概率计算静态树费用。原创交互工具仅处理固定成功频率，与加权中位数贪心作实证比较，不是动态树。

核实参考：
- [Jeff Erickson Algorithms, §2.8 Optimal Binary Search Trees](https://jeffe.cs.illinois.edu/teaching/algorithms/book/Algorithms-JeffE.pdf)
- [Knuth 1971 Optimum Binary Search Trees](https://users.ime.usp.br/~coelho/mac0323-2019/aulas/aula11/Knuth71.pdf)
- [DePaul Optimal Binary Search Tree](https://ovid.cs.depaul.edu/Classes/CS491-F07/optbin.pdf)

打开 index.html，按升序键编号1–10输入频率0–10000。DP递推 C[l,r]=区间频率总和+左右子树最小成本，显式枚举可能根，平局最小编号。加权中位贪心以第一个累积频率≥总量一半的位置为根，递归左右；总量0取最小编号。两树都逐键真实遍历，从根算1次比较，成本Σ f·比较次数；平均比较仅总频率>0定义。独立枚举所有合法BST形状的深度成本核验最优C。频率不变，仅成功查找；不涉及修改、失败查找、多级缓存及真实运行时间。

54组（n=4/7/10×3模式 uniform/skew/sparse×种子1…6）共枚举310302棵树，DP全与独立枚举一致。中位贪心41组同最优，13组更高；本批累计DP成本8752，贪心9063，单例最大额外101。均仅限该固定样本。原始案例完整输入、树、路径、实际成本与DP表 evidence/experiment.json，node experiment.cjs 重现。

V0测试先行红；V1实际150随机小树以独立显式树结构逐键查找核验，10点Catalan=16796，全零及无效输入；V2单HTML两树可视与过期清除；V3双宽真实离线浏览器。
