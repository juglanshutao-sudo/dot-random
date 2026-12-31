# 网格命名区验错台 P649 v0.1.0
 真实需求：网页grid命名区域拼写或不规则布局可能使整条声明无效，浏览器忽略后退回较早合法样式。核实：[MDN grid-template-areas](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-areas)；[MDN grid template areas guide](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_template_areas)；[W3C CSS Grid Level2工作草案第7.3](https://www.w3.org/TR/css-grid-2/#grid-template-areas-property)。打开 index.html 离线。
 7有限候选2×3 token布局，其中3无效：L形区域、断开、行长不同；其它有效且可含点空格。固定合法基线先于候选同优先级声明，两者真实写进stylesheet，原生CSS parser丢弃无效声明；实测CSS.supports、后规则CSSOM属性存在、computed布局和三命名实际矩形。候选token图仅显示输入，不模拟CSS实际。控件立即重新解析，不允许任意CSS输入。限定a/b/c命名均出现、固定60×42轨道及6gap；非通用解析器、非原生无fallback的隐式网格推断。不同P123显式占位检查/P617自动dense。
 V0预写矩形/断连/行长及非法token Node测试缺模块；V1参考模型及有限域通过；V2双宽14实际候选状态、原生parser接受与拒绝、fallback、computed、实际命名矩形精确核验，正常双宽截图与无页面溢出、切换有效/无效；V3独立Python重新构造每个区域完整矩形集合并根据实际基线核对rect，6无效fallback。作者测试非独评。
 复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
