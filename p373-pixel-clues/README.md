# 像素线索
4×4四原创Fill-a-Pix，数字指3×3邻域含中心黑格数、裁边不越界。由原始二值像素图计算全部线索，逐个删线索保唯一；位图穷举及独立完整65536盘逐邻域计数判定唯一。提示纠正一个像素，不是逻辑推导提示。
- [Conceptis原始规则](https://www.conceptispuzzles.com/index.aspx?uri=puzzle%2Ffill-a-pix%2Frules)
- [Conceptis公开每周题库需求](https://www.conceptispuzzles.com/index.aspx?uri=puzzle%2Ffill-a-pix)
- [Mosaic开源在线同规则交互说明](https://docs.puzzles-game.com/en/mosaic)
V0红；V1唯一性及独立枚举；V2双色填格/撤销；V3两宽实玩四关。node --test test.cjs；python build.py；flock /workspace/shared/dot-random-b24-author-chrome.lock env CHROME_BIN=实际Chromium python browser_test.py。
