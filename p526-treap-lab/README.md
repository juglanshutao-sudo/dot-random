# 随机树拆合台

需求证据：Seidel 与 Aragon 原始随机搜索树研究；Illinois CS473 课程讨论 Treap 的 split/join 与最坏情况；CMU 15-499 讲解 split/join 作为增删原语。原创离线回放台采用持久化递归切分合并，便于真实保留每一步结构。

核实参考：
- [Seidel, Aragon Randomized Search Trees](https://faculty.washington.edu/aragon/pubs/rst96.pdf)
- [Illinois Algorithms Lecture 10 Treaps](https://courses.grainger.illinois.edu/cs473/fa2013/notes/10-treaps.pdf)
- [CMU 15-499 Parallel Algorithms Treaps](https://www.cs.cmu.edu/afs/cs/academic/class/15499-s09/www/scribe/lec10/lec10.pdf)

打开 index.html，种子0…2^32−1；每行 '+ 键'、'- 键'、'? 键'、'split 键'，也支持分号分隔。键−999…999，100操作、活跃键≤32。成功插入通过固定LCG取新优先级，重复键不消耗种子，无重复。小顶堆优先级同值用键排序；保持BST顺序。split 将所有键分为 <k 和 ≥k，展示两树再 merge 返回原集合；删除合并两子树。查看实际查找路径与状态，输入变化后旧回放消失。不宣称固定种子有普遍随机平衡、真实速度。

V0先写测试红；V1实际4800步随机操作，独立 Set + LCG + 按优先级重建唯一Cartesian BST核验每步树结构和split两侧；V2真实离线HTML回放与状态失效；V3双宽实际浏览器。
