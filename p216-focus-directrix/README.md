# 焦准曲线册
焦点F=(0,0)，准线x=d>0，离心率e=.25..2，d=1..4；距离方程的二次根，抛物线单根，另一根表现椭圆另一侧/双曲线另一支。实点 y 由合法区间取样；近根用有理化，双分支单独绘制，屏幕等比例、固定可调整视野，点外提示及适配。有限采样并裁剪，不是无穷曲线完整绘制，不含e=0圆。实时显示点坐标、焦距、准线距、比值、原方程残差，导出当前SVG。
- [OpenStax Calculus 2 §7.5](https://openstax.org/books/calculus-volume-2/pages/7-5-conic-sections) 焦点准线和离心率。
- [University of Reading FLAP](https://met.reading.ac.uk/pplato2/h-flap/math2_3.html) 教学推导与图形。
- [University of Hawaii lecture](https://www.phys.hawaii.edu/~morse/notes310Fall16N26.pdf#page=1) 焦准距离比。
V0先红双根和比值；V1稳定求根及有限采样；V2交互组件、视野、导出；V3真实双宽三曲线、换支和SVG验证。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。
