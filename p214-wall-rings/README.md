# 环语筑墙
Tapa四原创4/4/5/5关；周围八格环绕段数，段间白格，边外白格，0无黑；线索白、黑墙非空正交连通、禁2×2黑。固定种子生成无2×2连接墙，从全白线索逐删并枚举黑白唯一性。完整约束以环形8位候选、部分可连接性及正交最终连通验证；未声称人力纯逻辑难度。
- [Grandmaster Puzzles 规则](https://www.gmpuzzles.com/blog/tapa-rules-and-info/) 标准规则及出版需求。
- [UK Puzzle Association 教程](https://ukpuzzles.org/ukpl/library/Tapa%20Puzzle%20Guide.pdf#page=1) 解题教学需求。
- [Puzzle Tapa](https://www.puzzle-tapa.com/tapa-rules.html) 在线玩法及验证。
V0先红环段、唯一及违规；V1生成/约束；V2双标记/撤销/提示；V3实际双宽四关。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。双击离线，无外部关卡。
