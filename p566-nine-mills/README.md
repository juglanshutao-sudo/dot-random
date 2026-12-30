# P566 九子成行 v0.1.0
需求：本地双人传统三环棋，直线成磨坊、保护与飞行的阶段变化练习。
参考（网页检索核实）：
- https://www.flyordie.com/mill/rules?portal=regnowPartner — 三环、阶段、磨坊保护、重复
- https://vogclub.com/en/s/morris/rules/0 — 三次重复及50连续无吃子回合
- https://www.jaqueslondon.co.uk/blogs/posts/how-to-play-nine-mens-morris — 24点、9枚、飞行
- https://japanesechess.net/guide/morris/rules/ — 双磨坊只吃一枚、预备+盘上不足3
规则变体明确：24点16条三点直线，无斜线；交替各9枚后移动，成磨坊必须吃一枚（双磨坊也只吃一枚）；若有不在磨坊的对方棋，保护其磨坊内棋，否则任取。已有磨坊可拆开重成。落子结束后仅剩3枚可飞，预备及盘上总数不足3或无合法步输。完整移动阶段局面含行动方三次重复，或50个完整移动回合无吃子和；最后放置不是移动回合。撤销单步（落子/移动/吃子分别）。
V0 模块缺失红测；V1 规则实现；V2 独立按坐标分组16直线及相邻边，固定随机150终局，18907步（含1092吃子、876飞行）44/51/55胜负和。针对最后放置回合的静默时钟补充红测，发现原计数偏1，保留 evidence/v2-counter-red.txt 及旧测试记录，修正为0并重跑全套；非棋力测评。V3 Chromium 1440/320实际双方终局重放、落子/吃/飞/撤销/重置，无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
