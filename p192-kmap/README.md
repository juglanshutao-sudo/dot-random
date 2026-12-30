# 四变量真值棋盘
可点击16格0/1/x，AB行CD列 Gray 00 01 11 10，x可选0或1。精确算法枚举81个三态立方体；保留不盖0且盖至少一1，剔除非最大合法项，然后以未覆盖1集合递归记忆精确cover。先最少积项、次最少文字总数，相等取确定首选，不列全部同优。全0/全x输出0，全1输出1。展示实际组选中格和全16真值；不生成硬件项目。
## 验证
120随机三态表独立全集候选前向DP（非最大项剪枝）最小费用=100×项数+文字数，与递归cover逐个匹配，且对每个非x输入穷举验证；常量、DC、已知D简化与无效输入。3组Node；实际1440/320浏览器点击0→1→x、常量预设和完整真值验证。
## 参照/需求
- Michigan EEC203 https://ziyang.eecs.umich.edu/eecs203/lectures/print-eecs203-l6.pdf ：最小两级覆盖。
- MIT 6.111 https://web.mit.edu/6.111/www/s2007/LECTURES/l2.pdf ：四变量Kmap don't care 示例。
- Sonoma Boolean minimization https://bob.cs.sonoma.edu/testing/sec-wkswalg.html ：公开Kmap简化教学练习需求。
## 迭代
V0先写测试失败；V1立方体精确cover和独立DP；V2Gray棋盘/全真值和积项组号；V3真实点击、常量/DC，1440/320双宽离线浏览器。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
