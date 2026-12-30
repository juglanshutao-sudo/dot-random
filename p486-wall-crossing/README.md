# 墙间对岸
双击 index.html，原创5×5 Quoridor 紧凑同屏双人变体。浅绿位于底排中央、向顶排；深色相反，各4墙。每回合移动或放完整两格墙。普通正交一步；朝相邻对手移动时若无墙且其后一格可达则直跳，否则可向对手两侧正交绕步。也可走其他合法方向。墙跨相邻两格边界（四格锚点），不可与已有墙重叠或十字交叉，允许合法端点相接。BFS 保证双方至少一条不计对手暂时占位的路线；无单向墙。点击黄锚点立即完成放墙，支持撤销完整回合。先到目标边胜；无重复局面判和或 AI。
## 核实参考和需求
- [Gigamic Quoridor official](https://en.gigamic.com/modern-classics/107-quoridor.html) 原始标准9×9规则与产品。
- [Quoridor.fr rules](https://quoridor.fr/en/rules/) 跳跃、绕步、墙及保留路径。
- [Gettysburg course board game project](https://modelai.gettysburg.edu/2014/mpgames/website.html) 计算机教学、规则与策略实验需求。
- [Board Game Arena Quoridor](https://ei.boardgamearena.com/gamepanel?game=quoridor) 实际在线玩家需求。
## V0–V3
V0 先写墙、跳步、路径切断及随机规则测试，无模型失败；V1 核心墙阻隔、跳步、BFS；V2 独立全候选壁与路径检查80种子对局，实际有1311次非重叠但阻断路径的非法墙被拒绝；附独立移动目的集合25局40回合以内。V3 双宽真实操作测试第一次脚本的深色走到自身终点22导致其提前获胜而非预期浅绿胜，保留原脚本 evidence/browser_test_v2_failure.py.txt（原样历史负测，不作为当前回归执行）；纠正测试序列至16，明确UI普通方向选择后重跑7步跳跃终局、墙交叉拒绝、撤销及≥24px锚点、无溢出通过。
复验 node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
