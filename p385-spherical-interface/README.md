# 球面折射偏差谱
理想凸球面界面、中心在顶点右侧R，沿+x平行光入射。归一孔径u=y/R；交点x=Ru²/(1+√(1−u²))，折射角满足n₁u=n₂sin t。法线指向第二介质，向量Snell求折射方向，差系数以有理化避免小折射率差相消。精确截距x−y dx/dy，近轴截距Rn₂/(n₂−n₁)，正向实交点，负向虚交点。全反射显示反射方向而不提供折射焦点；临界值按Number.toString规范十进制n₁u与n₂乘积判别，角度仍浮点。同折射率无限远，无有限焦点。只单界面局部光线，不代表真实球体其它界面。
3半径×6折射率对×7归一孔径=126合成光线；90透射、12全反射、3临界、21同折射率。60位mpmath独立角度法方向分量最大差2.0e−16、截距相对最大差4.65e−16。各行真实数值及相对偏差保存 evidence/experiment.json 和summary.csv；相对偏差定义(精确−近轴)/|近轴|，不能推断所有光学系统。R改变同形缩放，不是独立物理规律。
公开需求：Tennessee几何像差教具的Snell光线追迹与近轴/边缘交点 https://labs.phys.utk.edu/mbreinig/phys421/modules/m4/Geometrical%20aberrations.html
Tennessee球面界面向量追迹 https://labs.phys.utk.edu/mbreinig/phys421/modules/m2/A%20ray%20at%20a%20sperical%20interface.html
CUNY球面折射公式 https://hedberg.ccnysites.cuny.edu/viewers/ebook.php?course=introphysics&l=cal&topic=ray-optics
V0红、V1模型、V2真实数据与独立算法、V3真实双宽。node --test test.cjs；node experiment.cjs；python oracle.py（mpmath）；node build.cjs；CHROME_BIN=实际路径 python browser_test.py。作者验证。
