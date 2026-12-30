# 奇圈证人（P254）
双击 index.html。无向图1–40节点、≤400边，重边允许，自环必奇圈(长度1)。BFS遍历各连通分量，冲突边沿父指针最近共同祖先形成简单奇圈；失败即停，部分节点未访问。穷举五节点全部1024简单图的2^5染色独立oracle、奇圈真实边和长度、闭环唯一节点核验。需求/来源：Princeton BFS BipartiteX https://algs4.cs.princeton.edu/41graph/BipartiteX.java.html；Waterloo课程 https://student.cs.uwaterloo.ca/~cs341/lectures/w22/lec12.pdf；UPenn课程 https://www.cis.upenn.edu/~cis1210/current/lectures/notes.pdf。
V0 穷举与证书校验先红；V1模型；V2 真实色标与奇圈证书；V3双宽浏览器。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
