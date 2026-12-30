# 词缀枝桠
打开 index.html；每词1–24 Unicode标量（拒绝孤立代理），空前缀允许；不做规范化、不合并字素，区分大小写，Map存实际码点子边。重复忽略、删除不存在不改变，删词仅清空终止位后逐级剪除无子非终止节点。终止可为内节点。前缀返回码点字典序，界面最多24词。树按真实共享前缀画边，查询路径高亮，从根到词的字符序列即键。
## 验证
重合前缀、emoji/汉字、删除保留分支、孤立代理/空键；100种子×100操作与独立Set及prefix过滤校验，每步结构不变量终止计数、无非终止叶、单标量边。3组测试，双宽离线浏览器。
## 参照/需求
- Arizona CS445 lecture https://www2.cs.arizona.edu/classes/cs445/spring21/triesnQT.pdf ：Trie插删和终止标记。
- Stanford CS106B https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1262/lectures/22-trees/ ：共享前缀与自动补全。
- JMU CS240 Assignment5 https://w3.cs.jmu.edu/spragunr/CS240_S13/activities/trie/trie.shtml ：公开字典Trie及前缀任务，教学需求。
## 迭代
V0测试先写未实现失败；V1真实Map trie与Set不变量；V2实际树/路径查询；V3输入失效/移动端可滚动、实际操作。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独评。
