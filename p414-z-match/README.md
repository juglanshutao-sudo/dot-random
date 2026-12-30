# 前缀尺 Z

模式与正文精确匹配，展示每一位置的最长公共前缀和真实Z盒。

Z[0] 定义为0；其余位置为和前缀相同的最长长度。窗口[l,r)右端不含。分隔符为独立 Symbol，与任何输入码点不同；列出的 ⟂ 只是显示标记。重叠匹配保留，区分大小写，按Unicode码点而非字节或字素计，不做规范化。空模式拒绝。

公开需求：UC Davis算法课程明确教授Z值与线性匹配，Cal Poly课程讲授Z分数。

核实参照：
- https://courses.cs.vt.edu/cs5124/Fall2004/handouts/fundamental_preprocessing.pdf
- https://users.csc.calpoly.edu/~dekhtyar/448-Fall2015/lectures/lec03.448.pdf
- https://web.cs.ucdavis.edu/~gusfield/cs122f10/videolist.html

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。