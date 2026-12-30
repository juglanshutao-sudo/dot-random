# 洞穴视线
双击 index.html，原创4关4×4 Cave/Corral（填格规则）。数字为四方向白格直线可见数含自身；数字不能黑，全部洞内白格正交连通，黑格各能沿正交黑格抵达边缘。黑格不要求连接为单一内部区域。选择洞内/洞外/擦除、逐格提示、撤销重开；全部明确后核对，并显示错误视野与拓扑条件。
种子469选5 clue位；Python逐一枚举2048分配，分别从洞白起点、黑边界多源洪泛检查拓扑，按直线视野签名归组，选唯一解；JS 用并查集虚拟外界独立检查每道题2048分配，四关全唯一。未复制公开谜题。
## 核实参考与需求
- [Grandmaster Puzzles Cave rules](https://www.gmpuzzles.com/blog/cave-rules-and-info/) 题型历史及世界谜题赛、玩家唯一解需求。
- [The Modern Experience Cave](https://tspuzzles.wordpress.com/rules/cave/) 直线视野、连通和黑外界。
- [Thinky Games Daily Cave](https://thinkygames.com/dailies/puzzles/2-56/) 现有日常玩家互动与同一填格规则。
- [Logic Masters India WSPC Cave variant](https://logicmastersindia.com/lmitests/WSPC_2021_T00_PB.pdf#page=11) 比赛规则及一般 Cave 条件。
## V0–V3
V0 视野、孤立洞与唯一性测试先写，无模型失败；V1 四关真实生成；V2 独立并查集2048枚举每题；V3 1440/320 实际解完逐关、撤销、提示重开。复验 python generate.py; node --test test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
