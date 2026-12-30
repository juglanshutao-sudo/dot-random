# P33 阻尼振子试验舱
- V0: 解析式（欠阻尼、临界、过阻尼），能量与三个数值积分器；先写模型测试，再接入模型。 
- V1: 计算轨迹与指标，统一时间网格和最后短步；可离线导出 CSV，绘制三种位移和能量，支持方法选择/瞬时检视。 
- V2: 用户输入限界/非法输入后清除旧值；移动端 390px 与真实 Chromium 点击、输入、CSV、无外网测试。
- V3: 固定网格实验比较误差和能量增长；用实际 CSV/JSON 支持或反驳假设。
文件：model.js 纯模型，app.js UI，index.in.html 模板，build.cjs 独立入口构建，test.cjs 单测，browser_test.py 集成，experiment.cjs 研究。
