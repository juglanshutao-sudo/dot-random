# P881 迭代记录
- V0（实际）：先写 test.cjs 规定数学行为、解析极限、独立表达式及异常边界。实际首次运行失败，证据 evidence/unit-tests-initial.txt。
- V1（实际）：独立实现 model.js 并复跑测试，证据 evidence/unit-tests.txt。
- V2（实际）：编写交互与 SVG 图，build.cjs 合成自包含入口；JS 语法检查、mock DOM 预设/输入更新实测（evidence/dom-smoke.txt）。新增 oracle.py，全局波连续条件线性系统独立复算，135案 CSV/JSON 已落账。
- V3（实际作者源代码打磨）：图谱同时区分无限周期和有限叠层；标明透射用平方根轴；色带仅序列示意，极低透射用明确比值。。复建并再次执行模型和 mock DOM 实测。浏览器真实视觉验收仍需运行 browser_test.py（见阻塞状态），独立评审待总负责人分配，不自行宣告验收。
