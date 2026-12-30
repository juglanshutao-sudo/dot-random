# 括号字典序

Catalan平衡括号串精确排名与反排名。

按左括号小于右括号的字典序，0基排名。DP d[rem][b]表示还剩rem步、当前开括号余额b的合法完成数；开括号分支先列。0对有唯一空串。支持0–100对，BigInt；不合法串拒绝。

公开需求：Berkeley数学活动与悉尼大学材料均讨论括号计数。Sage公开实现完整Dyck词类别。

核实参照：
- https://mathcircle.berkeley.edu/sites/default/files/BMC6/pdf0607/catalan.pdf
- https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/dyck_word.html
- https://www.maths.usyd.edu.au/u/don/papers/Choo_Taylor.pdf

V0 先写 oracle 测试（缺模块失败），V1 实现通过 Node 测试，V2 离线入口构建，V3 实际 Chromium 双宽操作证据。运行 node --test test.cjs 与 node build.cjs。