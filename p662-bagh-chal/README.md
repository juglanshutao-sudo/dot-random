# P662 虎羊围猎 v0.1.0
需求：非对称传统棋盘追捕，体验一方有限捕获另一方布阵封锁的战略变化，本地双人。
实际检索参考：
- https://www.mastersofgames.com/rules/tigers-goats-rules.htm — 虎羊跳捕、五羊胜、困虎胜
- https://c.tabletopia.com/games/ludos-asia/rules/bagh-chal-rulebook/en — 4虎20羊、布局
- https://www.baghchaal.com/rules/ — 线网、第一轮可捕、放完才移动
- https://nepali.games/baghchal/how-to-play — 双方不能动的终局变体
明确规则：5×5点阵，正交线和偶parity斜线，虎四角，羊先手逐枚放20羊；放完前羊不可移，虎自第一轮可沿线一步或跳单羊到后空格捕获，捕获非强制，不连跳。羊移动阶段只能沿线一步，无捕。虎累计5羊胜，四虎无步羊胜；放完后羊若无步虎胜。放完后三次完整局面重复或60步未捕和棋（现代明确约定）。撤销一步包括捕和布阵。
V0 核心缺失红测；V1 规则；V2 独立坐标邻接和中点路线枚举160终局7834步/456捕，79虎65羊16和（混合随机和羊方偏好封锁策略，不代表水平）。V3 Chromium1440/320真实虎羊终局重放26/33动作，放置、跳捕、撤销/重置/no overflow。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
