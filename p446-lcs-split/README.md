# 分半寻同

需求证据：Hirschberg 的论文针对完整二次空间 LCS 表提出线性辅助空间方法；RIT 课程任务明确要求比较多种 LCS 实现、递归次数以及见证。此原创工具提供可视分割树、真实见证与长度交叉核查。

实际参考：
- [Hirschberg 1975 原始论文](https://www.cs.emory.edu/~cheung/Courses/253/Syllabus/DynProg/Docs/Hirschberg%3DLinear-space-LCS.pdf)
- [RIT algorithm design project](https://cs.rit.edu/~spr/COURSES/ALG/PROJECT/project.html)
- [Lloyd Allison, Hirschberg Algorithm](https://www.allisons.org/ll/AlgDS/Dynamic/Hirsch/)

直接打开 index.html，输入任何两个最多200 Unicode 码点的字符串。显示按相对顺序的匹配位置及见证、切分记录（前后向行长度及其合计）。左右 A 半段与 B 候选切点配对，最大合计并取最左切点。每个叶子匹配第一次出现的码点；不保证枚举全部等长见证。空串允许。长度由完整矩阵另行检查并返回错误若不一致。本页面保留递归记录和完整矩阵用于教学，不宣称总内存 O(n)；原算法的行缓冲可线性，原始记录以及完整表不属于它的空间保证。

V0先写测试并保留缺模块红。V1实现且真实跑过256随机种子字符串对的完整表长度、见证及索引顺序验证，空串/Unicode/上限额外验证。V2单文件可视界面、交互切分和输入失效。V3实际双宽浏览器操作。
