# P533 浮沉之室 v0.1.0
需求：把依靠上下支撑的纸笔逻辑题带到触屏，练习跨区域约束与局部推理；4个独立原创 4×4 关卡。
参考（实际检索）：
- https://www.nikoli.co.jp/en/puzzles/dosun_fuwari/ — 原规则
- https://www.jstage.jst.go.jp/article/ipsjjip/26/0/26_358/_article/-char/en — 复杂性研究，明确上下支撑
- https://globals.ieice.org/en_transactions/fundamentals/10.1587/transfun.2024DML0001/_f — 区域与黑格规则
- https://www.atlasobscura.com/articles/dosun-fuwari-nikoli-puzzle — 重力概念与真实谜题需求
每个区域恰好一空心气球和一实心铁球，黑障碍不可选，粗边不承重。气球必须由上边界、黑格下侧或同类上方支撑，铁球反之。选工具后点格，撤销单格，提示修正一格（可能直接揭示答案）。不是物理模拟。
V0 node test.cjs 模块缺失红测；V1 核心规则；V2 Python gen.py 固定随机种生成连通区域，以每区选有序二元组穷举，JS 逐个格子枚举不同算法确认四关均唯一；V3 实际 Chromium 1440及320手动通关四关、撤销、提示、无溢出。证据在 evidence/。
复现：python gen.py > levels.json; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
