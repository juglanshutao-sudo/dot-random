# 每边一次（P240）
双击 index.html。无向多重图含自环，节点1–24、边≤160，重复边按输入行编号，自环贡献2度。非零度子图连通是必要条件，奇度0回路或2开放通路；无边约定节点0零长度回路，孤立节点忽略。Hierholzer用边ID去重和栈回溯，真实边序。四节点全部64简单图独立穷举沿边DFS验证存在性和路径，模型另检验自环、重边、空图。参考需求：NetworkX 实现及孤立节点约定 https://networkx.org/documentation/stable/_modules/networkx/algorithms/euler.html；NetworkX教学实例 https://networkx.org/nx-guides/content/algorithms/euler/euler.html；Bonn图论及欧拉定理 https://www.or.uni-bonn.de/tspbook/book.pdf。
V0 独立边DFS测试先红；V1 模型；V2 编号边路径与度数；V3双宽离线Chromium真实操作。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
