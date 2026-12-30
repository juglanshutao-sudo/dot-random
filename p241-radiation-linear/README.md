# 辐射切线实验
灰体面与等温大围护，q=σε(T⁴−Te⁴)，q正为输入，负为抽取。σ=5.670374419e−8；绝对温度非负。u=q/(σεTe⁴)，d=ΔT/Te=(1+u)^(1/4)−1，微扰用log1p/expm1，接近−1时用(scale+q)/scale提高稳定性。误差 ΔTlin−ΔT=Te*d²(1.5+d+.25d²)；相对温升误差 |d|(1.5+d+.25d²)，零温升则不可定义。q下界无非负根；0K是数学极限，不可现实达到。极端极小热流仍可能发生浮点下溢。
真实实验 env150/300/800K×ε.1/.5/1×12个u（负、零、微扰、大热流）=108组，90 valid、9数学零K、9无解。CSV及JSON含实际q、T、增量、相对误差等。Te300 ε.5，u=.001温升.0749719K、误差2.81086e−5K；u=.1误差.265893K；u=1误差18.2379K；u=10误差503.652K；u=−.9误差63.7976K。非线性强时一阶失效；归一化误差只随u变化，不泛化到多模态传热。
公开需求与核实参照：
- Purdue ME418 heat transfer，线性化辐射系数及小表面对大围护：https://www.purdue.edu/freeform/me418/wp-content/uploads/sites/30/2024/09/ME-418-Heat-Transfer_Completed.pdf#page=12
- MSU College Physics Radiation，温度变化与净辐射量题：https://openbooks.lib.msu.edu/collegephysics/chapter/radiation/
- Princeton University Press supplement 12.3 Linearizing Long-Wave Heat Exchange，温度切线与泰勒截断实际教学：https://assets.press.princeton.edu/releases/denny/ecological-mechanics-supplements/ch-12-supplements.pdf#page=9
node test.cjs；node build.cjs；node experiment.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证非独评。
