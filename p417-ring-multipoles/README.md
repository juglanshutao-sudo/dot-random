# 圆环电势多极误差
理想均匀线电荷圆环，半径R，非零总电荷Q，电势单位kQ/R。轴对称，仅需r/R与由z轴量的极角θ。观察点限制r/R≥1.2远离奇点。直接角向中点积分D=平均1/|r*−R*φ|；远场单极=1/r*，加四极=(1−3cos²θ)/(4r*³)附加到单极，来自环方位平均P₂。8192点参考另与4096点比较（非严格误差上界），误差绝对相对该数值参考。极小误差可能受浮点影响。纯理想教学，不作真实应用。
7距离×5极角×3步数=105实际案例，35几何以55位mpmath独立适应积分复算，参考相对最大差2.32e−16，中点复算差4.00e−16。保存各行真数据与误差。角度近四极零时单极自身可很准，不泛化加阶总是较好；近场余项更大，远场受舍入精度限制。V0红、V1模型、V2真实实验和独立高精度复算、V3真双宽测试。
公开需求：Maryland带电环多极展开及截断误差题 https://physics.umd.edu/courses/Phys606/spring_2010/homework_4.pdf#page=1
Oregon State圆环电势及级数展开活动 https://paradigms.physics.oregonstate.edu/act/handout/2077
UT Austin多极展开参照 https://farside.ph.utexas.edu/teaching/jk1/lectures/node32.html
复现 node --test test.cjs；node experiment.cjs；python oracle.py（mpmath）；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
