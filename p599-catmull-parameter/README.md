# P599 路径参数化实验 v0.1.0
需求：CAD/轨迹设计中非均匀控制点导致锐角与短边局部过冲，比较向心参数化与均匀曲线、折线采样误差。
实际检索参考：
- https://www.sciencedirect.com/science/article/pii/S0010448510001533 — Yuksel et al. 向心参数化段内性质及局限
- https://experts.umn.edu/en/publications/a-recursive-evaluation-algorithm-for-a-class-of-catmull-rom-splin/ — Barry–Goldman 递推
- https://stanford-cs248.github.io/Cardinal3D/animation/splines — Hermite、非均匀时间归一
六种原创路径、四种粗采样8/16/32/64、两参数化 t 增量为距离^α，α=0或0.5。每四点窗口计算内部两点之间曲线，端外点不绘制。最大偏离对该段有限线段，过冲投影超区间的长度，粗采样误差同参数折线插值对密采样。密513点/段不是解析极值；精确重复报错，近重复允许。不可推断整条曲线全局无交叉，也不保证同样样点数下向心误差更小。
V0 模块缺失红测；V1 Barry–Goldman 递推节点/退化测试；V2 48组合，独立 Python Hermite 切向及三项指标重算，最大坐标误差1.33e−15。例如近重复折返均匀纵向过冲0.302516、向心0；非均匀锯齿8采样误差均匀0.024973、向心0.041579，明确取舍。原始所有采样 gzip 及未压缩SHA。V3 Chromium 1440/320 各24次实际配置、近重复显示、陈旧清除及无溢出。
复现 node test.cjs; node generate.cjs > /tmp/p599-raw.json; gzip -c /tmp/p599-raw.json > evidence/raw.json.gz; sha256sum /tmp/p599-raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
