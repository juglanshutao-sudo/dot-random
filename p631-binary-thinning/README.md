# P631 像素骨架对照 v0.1.0
需求：工程扫描图/文字/二值形状骨架提取时观察实际细化过程和局部结构保持，避免只看最终图。
实际检索参考：
- https://teaching.vda.univie.ac.at/ipa/18w/Lab3/Zhan-Suen_algorithm.pdf — Zhang–Suen 1984 原文
- https://trepo.tuni.fi/bitstream/handle/10024/213564/hirvonen_1456.pdf?isAllowed=y&sequence=1 — Guo–Hall 两子迭代条件讨论
- https://scikit-image.org/docs/stable/auto_examples/edges/plot_skeleton.html — 骨架/细化应用
- https://scikit-image.org/docs/stable/api/skimage.morphology — 双子迭代与不同算法
六种原创二值形状（粗十字/环洞/双岛/斜带/触边分叉/2×2块），三尺寸16/24/32。图外固定0，每个子轮同步删除，按两子轮无变化收敛。ZS 使用邻居数、0→1跳变、三邻组合；GH 使用 C、min(N1,N2)、方向掩膜。连通前景8邻域、洞为外补背景4邻域分量减1、端点/孤点按8邻居数。轮次包含最后无变化轮；不是实时性能或通用拓扑保证。
V0 模块缺失红测；V1 单调删除/固定点；V2 36组合、290子轮全部独立 NumPy 布尔切片判定逐像素一致，SciPy label/卷积指标复核。ZS分量/洞变化4/18，GH0/18；小2×2 ZS全部删、GH保一孤点。保真 raw gzip 与未压缩SHA。V3 实际Chromium1440/320各18配置、轮次0/下一轮、触边及陈旧清除/no overflow。
复现 node test.cjs; node generate.cjs > /tmp/p631-raw.json; gzip -c /tmp/p631-raw.json > evidence/raw.json.gz; sha256sum /tmp/p631-raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
