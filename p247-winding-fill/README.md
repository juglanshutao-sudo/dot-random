# 绕向填充实验室
12原创路径配置（简单、自交、多环、同/反向重叠、重复绕向），每配置41²整数采样包含边界。水平向+∞射线半开跨越、精确整数叉积计奇偶与有向绕数；独立竖直+∞射线交点分子、另一方向 signed winding 核对，边界各自整数点在线段单列。另真实SVG两种fill-rule的isPointInFill逐非边界点与解析分类比较。非零与奇偶可不同；有限网格点数不是面积/连续证明，边界不比较SVG。路径每环闭合，重复边不合并。
- [W3C SVG2 painting](https://www.w3.org/TR/SVG/latest/painting.html) 原生两种规则
- [MDN fill-rule](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fill-rule) SVG用例与规范
- [CSS Fill and Stroke 3](https://www.w3.org/TR/fill-stroke-3/) 复合路径的绘图规则
V0先红同反向、边界、全样本oracle；V1两射线分类；V2原生图与独立点网格；V3真实两宽每配置逐点比原生API及CSV。raw.json.gz包含原路径、全部逐点[x,y,boundary,eo,nz,winding,hits]及统计；raw-ledger.json记录解压字节和SHA。node generate_data.cjs；node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。

实测 20172点；规则差异 1493点；边界 1693；独立不匹配 0。
