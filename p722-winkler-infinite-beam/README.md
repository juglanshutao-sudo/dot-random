# 无限弹性地基梁：集中静载

Winkler 地基理想模型下的位移、弯矩和总反力。

双击 index.html，无联网依赖。

## 原理与范围
EIw⁗+kw=Pδ(x)，β=(k/4EI)^(1/4)，w=P/(8EIβ³)e^(−β|x|)[cos(β|x|)+sin(β|x|)]，M=−EIw″。

理想无限 Euler–Bernoulli 梁、线性双向独立弹簧；向下位移为正，反弯矩按 −EIw″。小变形，仅课堂数学模型，不能用于真实结构设计；图中 βx 从−5到5，位移与弯矩各自归一化。

## 需求依据
UF 教材将地基梁集中载荷列为独立章节，无限模型能检查响应衰减与弹性反力守恒。

## 参考
- [UF 地基梁讲义](https://web.mae.ufl.edu/nkim/egm5533/solution/Chap10Student.pdf)
- [UT Austin Fourier 解](https://users.ices.utexas.edu/~leszek/classes/CSE386L/book.pdf)
- [Ohio University Winkler 模型假设](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=ohiou1183660659&disposition=inline)

## 验证
运行 node test.cjs；运行 CHROME_BIN=实际路径 python browser_test.py。V0 先测试失败；V1 实现模型；V2 数值网格、边界及逆变/独立方程复核；V3 自包含交互。
