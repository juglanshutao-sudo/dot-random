# 快慢指针环岛
每节点唯一有效后继的有限函数图（模型1–64，UI1–20），起点决定可达环。Floyd三阶段：快2慢1第一次相遇，慢回起点同速找入口并计μ，固定入口遍历一圈计λ。每次真实函数调用计数，实际指针轨迹保存供演示，不是常数内存页面；其他不可达组件不影响值。
## 验证
已知尾2环3、自环；300随机函数图独立Map首次访问oracle核验入口、μ、λ，检查步数上界和最终回入口；非法映射拒绝。3组Node与真实1440/320离线测试。
## 参照/需求
- SC Burkardt cycle_floyd https://people.math.sc.edu/burkardt/py_src/cycle_floyd/cycle_floyd.html ：入口/周期计算参考。
- Princeton Analytic Combinatorics https://ac.cs.princeton.edu/home/AC.pdf ：有限函数迭代与快慢指针。
- CMU 15-122 linked lists教学讲义 https://www.cs.cmu.edu/~15122/handouts/slides/review/10-linkedlist.pdf ：检测环教学需求。
## 迭代
V0测试先写失败；V1真实模型与Map oracle；V2图和指针阶段；V3失效、非法映射、1440/320实测。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
