# P630 回旋猎棋 v0.1.0
需求：实际手机本地双人印尼棋盘，独特外弧捕获有别于跳棋，显示捕获路径便于学习判定。
真实检索参考：
- https://nestorgames.com/rulebooks/SURAKARTA_EN.pdf — 6×6、普通一步及环必须捕获
- https://www.mastersofgames.com/rules/surakarta-rules.htm — 二/三线三圈弧和遇敌首个停止
- https://dke.maastrichtuniversity.nl/m.winands/documents/CGW2015_surakarta.pdf — 规则研究、循环和局
- https://tczajka.com/en/games/surakarta — 实际棋盘与捕获路径
6×6双方12棋，普通任意8方向一步到空点；吃只能沿线直行，外部270°弧转向且至少1弧，首个遇到的棋若为敌且已过弧则捕，否则阻挡；原起点视为腾空，方向状态重复即停，多个合法路径取最短记录。米先，可选择普通移动或捕获（非强制）。敌无棋/无步赢，完整局面三次重复和，60未捕步按余子数多者胜同数和。这是明确现代和局约定，非唯一历史规则。红虚线绘制上一捕获路径含弧，撤销一步。
V0 模块缺失红测；V1 实现；V2 独立8个弧端互接映射和棋盘邻点枚举，120随机终局25698步、2173捕、2526弧，40/67/13结果。不作棋力结论。V3 Chromium初版测试 f-string 引号拼写错误保留旧 .py.txt/日志，修正测试后双宽度实际双方终局重放、红路径、撤销/重置、无溢出。
复现 node test.cjs; python build.py; CHROME_BIN=... python browser_test.py。
