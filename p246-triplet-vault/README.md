# 三相配组舱
原创几何图符卡牌：三属性（圆/方/三角，青/橙/紫，1–3数量），27不同卡；每属性全同或全异即逐坐标模3和0。四原创随机打乱的可解9/12/15/18张牌池，目标全配组清空，计分、撤销成功配组、提示精确覆盖、检测无组/全局无解。和商业四属性玩法不同，不使用商业美术/名称/logo或关卡。
- [MathWorld Affine SET](https://mathworld.wolfram.com/SETGame.html) 模3坐标数学
- [MAA Geometry 教育](https://maa.org/math-values/on-your-mark-get-set-geometry/) 数学博物馆及教学需求
- [UC Davis finite field notes](https://www.math.ucdavis.edu/~anne/WQ2023/set_game.pdf#page=17) 有限仿射空间与三元组
V0先红全2925三元组合/分组/无解；V1模3和完整分割枚举；V2原创图符交互、计分提示；V3两宽四关真操作。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线。
