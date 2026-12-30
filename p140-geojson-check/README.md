# P140 经纬环检
纯本地GeoJSON有限检查，JSON.parse标准解析（重复键采取JS最后值，未单独审计），最多200000字符、500几何、5000位置。Point/LineString/Polygon/MultiPolygon及Feature/FeatureCollection包装；Feature需geometry与对象/null properties，不支持null geometry、其他类型和crs。位置只2D有限数字[经度,纬度]，范围±180/±90。报告有效坐标普通min/max（不是处理反经线的地理bbox；有非法位置时范围仅部分有效坐标），既有bbox仅提示未检查。Polygon每环至少4点，首末完全相等、至少3不同顶点；在有效闭合环、经度跨度<180°且不含极点时使用以首点平移的平面鞋带公式；抵消面积≤16ε乘各项绝对和时标退化，不宣称完整稳健几何。正号CCW外环、负号CW内环；不检查自交、包含、真实地表面积、投影、地名或几何拓扑。经纬坐标不访问地图或网络。报告JSON。
## 需求及真实依据
- [RFC7946 GeoJSON](https://www.rfc-editor.org/rfc/rfc7946.html) 经纬坐标、线性环闭合及外CCW内CW方向、反经线bbox。
- [OGC API Features Core](https://docs.ogc.org/is/17-069r3/17-069r3.html) 默认CRS84经纬顺序及空间数据互操作。
- [PostGIS ST_ForcePolygonCCW](https://postgis.net/docs/manual-dev/en/ST_ForcePolygonCCW.html) 实务多边形环方向统一需要。
## V0–V3
V0 先测方向/闭合/非法坐标/跨经线/退化；V1限定模型与普通范围；V2结构化提示、不判方向/JSON；V3实际Chromium正反环、导出独立已知面积、非法坐标、跨线和不支持输入/手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
