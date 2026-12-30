# P161 病态拟合实验
双击 index.html 完全离线。真实双精度 Vandermonde 多项式最小二乘比较。
## 三个核实参照与需求
- [MIT 18.335J Week 4](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-4/)：正规方程平方条件数、QR数值稳定性。
- [UIC MCS572: Householder QR](https://homepages.math.uic.edu/~jan/mcs572f16/mcs572notes/lec22.html)：反射构造及过定约束最小二乘。
- [BYU ACME Conditioning and Stability](https://labs.acme.byu.edu/Volume1/Conditioning_Stability/Conditioning_Stability.html)：实际公开实验任务要求改变多项式阶数，对照正规方程/QR逼近，需求证据。
## 模型与方法
d=2…10，N=d+1列、M=d+6行，等距节点在[1−Δ,1+Δ]，Δ=.001…1。Aᵢⱼ=xᵢʲ，已知系数βⱼ=(−1)ʲ/(j+1)，右端用同一个浮点A·β生成，无额外噪声（仍有舍入）。正规方程真实形成AᵀA与Aᵀb，部分选主元高斯消元再三角回代；Householder直接对A列向量施加反射，同步作用于b，然后回代上三角系统。算法不使用现成求解库、没有用真系数冒充，不做缩放/正则化或列主元。正规方程容差16ε max(M,N) max|AᵀA|；QR容差16ε max(M,N)||A||_F。低于其阈值即返回拒绝状态，不提供伪系数；这是数值启发式，不是严格实际矩阵秩，拒绝次数也依赖不同容差尺度。未实际计算奇异值或条件数；正规方程平方条件数是理论说明。误差=||βhat−β||₂/||β||₂，残差=||Aβhat−b||₂/||b||₂；均对原矩阵。误差图中拒绝以叉标记，非误差数值。
## 固定实测
node experiment.cjs 固定20条件（d3/5/8/10×Δ .8/.2/.05/.01/.001），两法共40结果，原始统计含各系数、残差、容差、拒绝原因，evidence/experiment.csv。正规方程6次返回、14次拒绝，QR14次返回、6次拒绝；6次双方成功中QR系数误差更小。d5 Δ.2时正规方程相对系数误差6.2476e−5、相对残差1.2326e−10；QR误差1.0612e−11、残差6.8827e−16。反例：d8 Δ.05时QR残差3.0236e−16却系数误差.0097287，约1%；残差小并不保证系数准确。d10 Δ.001两法均拒绝，QR并不能消除病态。数据与方法表现只限此确定性测试与双精度实现，真实噪声拟合、正交基/尺度重整、SVD/pivoted QR、误差分析均未覆盖。界面31半宽扫描用于逐阶探索，固定原始表另保留。
## V0–V3实际执行
V0先写6测试再实现两法，含非零残差独立简单手算与奇异拒绝；V1参数、已知解对照表；V2固定20组与误差扫描及矩阵CSV；V3真实离线Chromium退化、CSV、空值、1440桌面和320手机。
node build.cjs；node --test test.cjs（6/6）；CHROME_BIN=/path/to/chromium python browser_test.py。evidence有实验数据与日志、实际双宽截图，待独立复核。
