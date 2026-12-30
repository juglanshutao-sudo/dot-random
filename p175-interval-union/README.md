# 端点拼合尺
最多32个区间，每行[a,b)等，整数端点−100..100，左≤右，允许空集/闭合点。排序合并相交或接触且接触点至少一侧含的区间；双开接触留下缺点；空退化区间排除。扫线聚合同坐标端点事件，计算相邻坐标间的覆盖数和连续长度；整数点使用合并区间判定，端点规则准确。图示开闭与综合并集。
## 验证
200种子随机区间，独立逐半整数点判定、每单位中点长度和整数点oracle，对所有合并结果逐点核对；闭合单点、开闭接触、反序/非整数等边界。3组Node，1440/320真实操作。
## 参照/需求
- Illinois Jeff Erickson https://jeffe.cs.illinois.edu/open/klee.html ：一维并集长度经典问题。
- Princeton Algorithms https://algs4.cs.princeton.edu/93intersection/ ：公开区间并集长度练习。
- Kentucky interval notation https://www.ms.uky.edu/ma109/textbook/sec-intervalnotation.html ：括号开闭语义。
## 迭代
V0测试先写失败；V1真实区间/扫线及半格oracle；V2数轴与覆盖表；V3失效状态及实际1440/320离线浏览器。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
