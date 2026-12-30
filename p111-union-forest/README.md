# 森林压缩台
打开 index.html；12个节点，Union(A,B)、Find(A)，可独立切换按规模/路径压缩，不重置当前结构。按规模小根接大根，同规模A根优先；未加权B根接A根。Find保存真实路径并直接重连代表，根维护成员数；非根规模显示空。预设长链先禁用两个优化生成再启压缩，Find(0)后深度11→1；均衡树预设。图为真父指针。
## 验证
手算链父指针压缩、四种策略×100随机合并，独立标签连通基线及根规模/集合数逐次验证；无效编号、重复合并、平局。3组Node测试，实际浏览器操作双尺寸。
## 参照/需求
- Princeton Algorithms §1.5 https://algs4.cs.princeton.edu/15uf/ ：quick-union和weighted path compression。
- CMU15-451 https://www.cs.cmu.edu/~15451-s24/lectures/lecture07-union-find.pdf ：按规模合并、路径压缩机制。
- UW CSE373公开练习 https://courses.cs.washington.edu/courses/cse373/24wi/sections/section07-solutions.pdf ：联合两种优化的树形操作题，教学需求。
## 迭代
V0先写测试失败；V1模型/独立连通校验；V2真实树和父表/预设；V3输入校验、浏览器实操及移动横向滚动。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测非独立评审。
