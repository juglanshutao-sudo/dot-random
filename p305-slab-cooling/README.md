# 平板冷却双模型
理想无限平板半厚L，两面相同对流边界、初始均匀温度、常物性无内热源。Bi=hL/k, Fo=αt/L²；归一化温度θ=(T−T∞)/(Ti−T∞)，中心ξ=0、表面ξ=1。Robin根λₙtanλₙ=Bi，在(kπ,kπ+π/2)二分；Cn=4sinλ/(2λ+sin2λ)，平均温度额外乘sinλ/λ。集总exp(−BiFo)，不适用于所有Bi。
有限N项的绝对截断上界：对k≥N, λ>kπ，|C|≤4/(2kπ−1)。因此尾和≤[4/(2Nπ−1)]exp(−N²π²Fo)/[1−exp(−π²Fo(2N+1))]；中心/平均/表面均适用。以尾界1e−10判断截断是否达标（不包含根/双精度舍入，下溢0只表示极小到数值不可见）。128项参考独立高精度oracle.py用 mpmath 50位、48项独立根二分，在全部35个(Bi,Fo)组合实测最大差4.0331e−16，非独立评审。
真实实验5 Bi×7 Fo×4项数共140，100达到截断界、40未达。Fo=.2，Bi=.01参考中心.99938684/平均.99800671，集总误差−.00138484/−.00000471109；Bi=.1中心误差−.0137998、平均−.00045482；Bi=5误差−.497002/−.281138。有限级数自身近00误差与集总模型偏差明确区分。仅这组无量纲理想条件，不作实际热设计。
公开需求及核实参照：
- South Carolina hosted Incropera/DeWitt plane wall convection boundary series and root equation：https://cse.sc.edu/~gatzke/460/F-Heat%20Conduction.pdf#page=12
- FIU hosted Stanford transient heat transfer lumped capacitance and Bi/Fo notes：https://web.eng.fiu.edu/LEVY/images/Stanford-ME%20Courses/Summary%20notes%20Heat%20Transfer.pdf#page=2
- Purdue ME418 transient conduction course (heat transfer and lumped analysis teaching): https://www.purdue.edu/freeform/me418/wp-content/uploads/sites/30/2024/09/ME-418-Heat-Transfer_Completed.pdf
node test.cjs；node build.cjs；node experiment.cjs；python oracle.py（mpmath）；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
