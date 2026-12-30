# 增殖棋
Ataxx小型4/5方格双人；每回合向距离1克隆或距离2跳跃，落点八邻敌棋全部翻转，无步自动跳过；灭绝/全满/双无步/80个实际落子终局，按现有棋子数量比较，不补空格。80步是本作有限回合规则，不宣称商业标准赛制。无赌注；确定序列完整回放、撤销。
- [Ataxx MCTS研究规则](https://leoribeiro.github.io/papers/mcts-ataxx-eniac2018.pdf#page=3)
- [公开在线Ataxx规则和玩家需求](https://www.onlinesologames.com/ataxx)
- [BrainKing规则](https://brainking.com/en/GameRules?tp=90)
V0红；V1克隆/跳跃/翻转/终局及完整固定对局；V2交互；V3双宽两局实际完整点击。node --test test.cjs；python build.py；flock /workspace/shared/dot-random-b24-author-chrome.lock env CHROME_BIN=实际Chromium python browser_test.py。
