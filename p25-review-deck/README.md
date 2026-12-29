# 回想排班 · Review Deck / P25
面向用课间碎片时间记知识点的学生。下载并双击 index.html，无需联网。每张卡片有问题、答案、等级、到期日和复习历史；选择复习日期，只从到期卡中按最早日期排序。先显示问题，主动翻开答案后选评分。可以新增、编辑正文、删除（确认后）、导出 JSON 和重开。编辑正文保留既有历史，删除会丢弃该卡历史；未保存的页面状态关闭后不保留。

## 精确调度规则
等级0–5关联间隔 1/3/7/14/30/60 日。again→0；hard→max(0,旧−1)；good→min(5,旧+1)；easy→min(5,旧+2)。到期日=本次指定复习日+新等级间隔。迟到按实际复习日排下次；不可提前评分或同日再评。1970–9999 年严格 ISO 日历日期，内部 UTC 零点加整数日，不受 DST 23/25小时天影响；今日默认浏览器本地日期，可手动改日期模拟。9999年末超界拒绝，历史后续记录验证前次到期与评分转移；首条只验证其评分对某个初始等级可达（未记录首评前等级）。不是 Anki/FSRS 算法，不声称提高记忆效果。卡组最多1000张、每题答3000 UTF-16字符、每卡3000历史，导入10MiB；不服务长期无限规模。

## 真实参照及需求（2026-12-30 阅读公开文档）
- [Anki Studying 官方手册](https://docs.ankiweb.net/manual/studying)：翻面、评分和到期复习是实在学习工作流程，本作依透明规则简化。
- [Open Spaced Repetition FSRS 公开实现](https://github.com/open-spaced-repetition/free-spaced-repetition-scheduler)：成熟间隔算法强调预测遗忘与记忆参数；本作不复制 FSRS，不声称参数最优，目标是可解释、可编辑和日期可核。
- [MDN Date.UTC](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/UTC)：UTC 日期避免本地时区日期偏移，支持日期边界决策。没有安装 Anki/FSRS、只查文档。
- 真实需求来自 Anki 公开复习与间隔学习工作流程；未虚构采访或对本作学习效果验证。

## 设计、阶段与证据
四方向：抽认卡翻面动画、轻量复习队列、日历热图、双栏管理表；选浅色复习台 + 大答案卡 + 右编辑栏。核心难点为本地日序边界与复习历史的一致性，最大不确定性为学习收益和用户选取评分的方式；仅承诺排班机制可核。
- V0：5项模型用例先红→绿，闰日、DST、到期规则、排序、导入拒绝。
- V1：卡片与历史管理，翻面后评分、JSON保存重开、无网络。
- V2：作者实测复习、编辑、下载及恢复；非独立评审。根代理提出历史转移问题，先追加回归红，再修连续历史日期/等级约束；新增同日及年末拒绝测试。
- V3：日期历史见证、真实桌面和小屏可操作，完成7项Node测试；已保留 evidence/V0-red.txt、V3-red.txt、final-node-tests.txt、browser-test.txt、desktop.png、mobile.png、deck.json。作者自测，不签独立通过；无实际学习效果或远端保存宣称。

重建：`node build.cjs && node --test`；`CHROME_BIN=/path/to/chromium python browser_test.py` 要有 Playwright、Chromium。


## 最终独立验收
本交付快照对应版本 `0.1.0`，入口 SHA-256 `8e891608370ebb34b0ea2bdaf123f804ac74c7b70755b67fce221da8bd3ec462`，由 2 位独立评审验证当前版本。前文待审描述为研发阶段记录。
- [独立评审记录](../_lab/reviews/batch-02/root/P25.md)
- [独立评审记录](../_lab/reviews/batch-02/systems/P25.md)
