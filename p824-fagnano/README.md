# 最短内接三角形 · Fagnano
锐角三角形 ABC 中，每条边取一点的内接三角形最短周长由垂足三角形达到。反射固定点到两边后，折线路径下界为 2h_A sin A，锐角时可达。外侧高足在钝角情形仍绘制但不声称最短；退化不定义。需求：[Wolfram Demonstrations](https://demonstrations.wolfram.com/FagnanosProblem/) 交互教学；[University of Crete Fagnano](https://users.math.uoc.gr/~pamfilos/eGallery/problems/Fagnano2.html) 反射证明；[University of Eastern Finland billiards](https://www.cs.uef.fi/matematiikka/kurssit/Billiards-geometry/Chapter3.pdf) 反射路径与最短周长。
V0 未实现测试失败，V1 等边精确及钝角退化排除；V2 独立公式与随机比较；V3 离线控制、最优按钮、退化和窄屏。node test.cjs; node verify.cjs; python build.py; CHROME_BIN=... python browser_test.py。
