# 瞭望花园
原创4×4谜题；由四个独立黑格布局产生所有白格线索，逐个消去保持唯一。穷举65536盘，过滤黑格相邻、白格不连通、视野数字不符。白格含自身。提示使用唯一解，一次补正一格，明确不声称是纯逻辑提示。
- [Bosbury公开谜题及规则](https://www.bosburyhistoryresource.org.uk/Puzzles/KuroMasu/kuromasu.html)
- [kawu互动谜题规则及即时反馈](https://kawu.com/kuromasu/rules)
- [Nikoli资料索引](https://www.janko.at/Raetsel/Nikoli/052.htm)
V0唯一性与规则测试红；V1模型枚举；V2界面标记和撤销提示；V3双宽四关实玩。node --test test.cjs；python build.py；CHROME_BIN=共享Chromium python browser_test.py。
