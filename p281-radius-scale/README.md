# P281 圆角缩放验算台
四角横纵px半径的重叠缩放，f=min(1,各边长度/相邻半径和)，全部8半径统一倍率。宽高40–600整数，半径0–1000，零必须成对（明确有限子集）。原生border-radius与预缩放并列、真实自有空iframe border box elementFromPoint与理论椭圆内部命中比对，跳过紧邻边缘。非computed style直接推测used radius；无百分比、不考虑边框内部半径。
## 需求与参照
- [CSS Backgrounds3 corner overlap](https://www.w3.org/TR/css-backgrounds-3/#corner-overlap)：统一比例缩减规则。
- [MDN border-radius](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-radius)：实际椭圆圆角及CSS语法需求。
- [CSSOM View elementFromPoint](https://drafts.csswg.org/cssom-view/#dom-document-elementfrompoint)：真实浏览器命中几何校验，不等同视觉像素扫描。
## V0–V3
V0五组先写失败测试；V1有限模型；V2原生DOM命中对比及同尺寸两图；V3实Chrome重叠/不叠/极值和非法、离线双宽。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。

V2首次hit-test在小角距理论边界约1px处出现1差异，保留失败记录；用2px保守物理距离带排除边界，与像素/命中舍入区分。

## v0.1.1 独评修复
独评发现对角圆角覆盖盒可相交，同一点需满足所有相交角椭圆约束。inside AND, near OR，补先红后绿的(55,95)回归及原生DOM对角100/0/100/0浏览器回归。
