# 自重悬链线反解
理想不可伸长自重柔索，两端等高、无其它荷载，w沿弧长均布。y=a(cosh(x/a)−1)，令u=L/(2a)，s/L=(cosh u−1)/(2u)。二分解2sinh²(u/2)/u=2s/L，避免浅垂COS差消减；比值区间用规范Number十进制整数比较，最后双精度求解。弧长L sinh u/u，水平H=wa，支点T=H cosh u，竖向支承分量w·弧长/2。对照同跨距垂度抛物线与浅垂近似（自重沿弧长与均匀水平投影荷载不是同一模型）。仅抽象数学课堂，不提供真实设施的吊挂、承载或安全设计。
公开需求及来源：Caltech ME35A自重柔索课程 https://www.its.caltech.edu/~me35a/Final_preparation.pdf#page=7
USF本科悬链线弧长数学研究 https://digitalcommons.usf.edu/ujmm/vol4/iss1/4/
Florida Statics自重悬链线与均布水平荷载区别 https://web.mae.ufl.edu/uhk/StaticsPage/Statics.html
V0红、V1反解和边界、V2曲线张力关系、V3真实双宽。node --test test.cjs；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
