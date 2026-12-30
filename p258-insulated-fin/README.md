# 绝热端直肋谱
恒k、h，矩形恒截面，稳态一维、绝热端。m=√(hP/kA)，温度比cosh[m(L−x)]/cosh(mL)用指数比避免cosh溢出；轴向热流采用稳定expm1公式。η=tanh(mL)/(mL)，h=0时解析极限1（实际热量比0/0不定义），Q=hPLθbη，热流符号随基温−环境温度。忽略辐射、二维及接触热阻，非真实工程认证。
公开需求及核实参照：
- MIT Unified 18.2绝热端直肋温度/热量练习：https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node128.html
- MIT 2.005 course notes fin efficiency, example heat transfer and material comparison：https://web.mit.edu/snively/www/2_005%20Coursenotes-1.pdf#page=249
- Georgia Tech ME6300 lecture fin efficiency，绝热端曲线：https://minds.gatech.edu/Teaching/ME_6300/Class%20lectures.pdf#page=70
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
