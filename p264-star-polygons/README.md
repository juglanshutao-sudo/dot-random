# 星环步距图册
Schläfli n/k构造，n3–48，1≤k<n/2，不含直径往返2点退化。每加k模n形成gcd(n,k)独立循环，各n/gcd点，总n不同无向边。互素单星、多分支为复合图而非严格单星。交叉点不计顶点。实时视图，逐边播放/暂停、编号、部分SVG导出，单位圆弦长度2sin(πk/n)。
- [Handbook of Discrete and Computational Geometry](https://www.csun.edu/~ctoth/Handbook/chap18.pdf#page=6) 规则星多边形互素定义
- [UCSB harmonic pattern dissertation](https://www.mat.ucsb.edu/Dissertations/The_Harmonic_Pattern_Function_Lance_Putnam.pdf#page=128) n/k几何与复合形态
- [St Andrews MacTutor Ludwig Schläfli](https://mathshistory.st-andrews.ac.uk/Strick/schlafli.pdf#page=3) 符号史及星多边形
V0先红全n/k循环覆盖、边数及直径非法；V1模步距与SVG；V2部分播放及循环顺序；V3实际双宽边界n48、标签bbox、复合及部分导出。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。
