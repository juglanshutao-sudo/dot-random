# 八格纠错台
离线打开 index.html；4位数据、发送码字、接收码字逐位注错。扩展Hamming(8,4)，位置1/2/4偶校验，数据位置3/5/6/7，8是总偶校验。综合征低到高P1/P2/P4；总校验异常才纠错（综合征0纠第8位）。总校验正常而综合征非零只检测不输出恢复数据。0–2错保证；3错以上可能误纠或漏检，已知注错超过2位时明确警告。此处仅教育合成位，无真实硬件。
## 验证
16数据无错、16×8=128单错全部恢复、16×28=448双错全部检测拒绝恢复；码本所有120对最小距离≥4，并穷举全部256位型与距离最小的独立oracle核验判定及可纠正码字。手算1011→01100110；所有参数非法边界测试。
## 参照/需求
- Michigan EECS373 https://www.eecs.umich.edu/courses/eecs373.w05/lecture/hamming.html ：距离4可同时单错纠正双错检测。
- Michigan State coding notes https://users.math.msu.edu/users/halljo/classes/codenotes/intro.pdf ：扩展Hamming(8,4)额外奇偶校验。
- Virginia Tech CS2506公开作业 https://courses.cs.vt.edu/cs2506/Spring2019/hw/dl2/HammingCode.pdf ：要求实现扩展Hamming(8,4)校验电路，直接教学需求；本工具是软件模拟。
## 迭代
V0穷举测试先写，模型未实现失败；V1真实编码/解码和距离oracle；V2逐位注错/综合征显示；V3超过保证范围警告、失效状态和双视口真实操作。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
