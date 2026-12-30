# 符文暗锁
原创符号视觉与4条不同长度/符号集含重复的密码；位置正确优先，错位按余下多重集计数，不重复匹配；候选穷举并按反馈筛除。提示取候选中最小化最大反馈桶的猜测，可重复使用有限候选缩减解锁；不声称全局最少猜测。非商业美术、无账号，密码客户端公开只作为学习谜题。
- [MathWorld](https://mathworld.wolfram.com/Mastermind.html) exact/misplaced 多重集
- [Gettysburg ModelAI projects](https://modelai.gettysburg.edu/2011/mastermind/mm-projects.html) minimax课程需求
- [Cut-the-Knot](https://www.cut-the-knot.org/ctk/Mastermind.shtml) 反馈逻辑和Knuth搜索背景
V0先红重复与独立余集匹配、四关候选策略；V1反馈和过滤；V2自创符号选择、记录、提示；V3两宽实际通过提示/手动解锁。node --test test.cjs；python build.py；CHROME_BIN=... python browser_test.py。离线。
