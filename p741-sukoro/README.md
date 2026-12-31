# P741 数邻聚落
需求：公开逻辑题赛事与解谜社区，四个原创短关卡。P86 已实现 Numberlink，故本号改为规则不同的 Sukoro；P725 Canal View 是黑格连通、连续视野数字，本题为数字格自身的邻接度并要求相邻度不同。
- https://worldpuzzle.org/wp-content/uploads/2026/09/WPC2024_IB_v2.1.pdf#page=181 — WPC 正式赛题规则与实际需求。
- https://link.springer.com/article/10.1007/s00354-024-00271-4 — Sukoro 研究论文，1–4、邻接数、连通规则。
- https://www.janko.at/Raetsel/Sukoro/index.htm — 公众题库及规则。
Python 枚举16格占用组合得到所有合法度数网格，按线索筛选唯一四题；JS 独立遍历262144个占用掩码验收。任何有效填法由占用集合唯一确定，孤立数字不允许。V0 无核心实际红测；V1 JS验收；V2 Python独立生成；V3 双尺寸浏览器四关完整解答、撤销及重置。
复现 python generate.py; node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
