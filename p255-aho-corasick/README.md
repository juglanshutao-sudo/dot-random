# 多词同扫（P255）
双击 index.html。Aho–Corasick Trie、BFS失败指针，输出继承，真实单次扫描逐步轨迹。Unicode码点原样、不归一化、下标0起半开；重叠全部输出，重复模式各自编号，空模式拒绝，空文本有效。最多30模式/64码点，文本1000码点。400组独立逐模式逐位置枚举核对。参考需求：Cambridge有限状态技术 https://www.cambridge.org/core/books/abs/finitestate-techniques/ahocorasick-algorithm/A12DB330C6EED71290F8F32A10207AF9；Wisconsin技术报告 https://research.cs.wisc.edu/techreports/1986/TR661.pdf；Aalto多模式搜索实验 https://users.aalto.fi/~tarhio/papers/jea.pdf。
V0 逐位置oracle先红；V1模型；V2真实失败指针及命中表；V3双宽离线真实浏览器。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
