# P565 云图雷达 v0.1.0
需求：经典矩形云图数谜在手机触屏练习行列容量及隔离约束，逐步显示当前数/目标。
参考（实际检索）：
- https://www.cross-plus-a.com/html/cros7cld.htm — Clouds 矩形和隔离规则
- https://en.grandgames.net/clouds/howto — 行列计数和云块限制
- https://www.wspc2025.hu/wp-content/uploads/2025/09/24H2025_Part2v2.pdf — 谜题竞赛规则与真实需求
每个连通云必须是宽高≥2的实心矩形，不同云连边/碰角均不许，行列数对应占用格数。四个原创5×5多云谜题，互非旋转/镜像。点格涂/取消，提示修正一格，撤销和重置。行列绿只代表数量满足不是全局正确。
V0 模块缺失红测；V1 核心规则；V2 Python 所有互隔离的矩形集合枚举按行列签名筛选唯一，并独立 JS 每行满足数的位掩码组合遍历、连通块矩形验证，四关均唯一。V3 1440/320 真浏览器手动通关4关、撤销/提示、无横溢出。
复现 python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
