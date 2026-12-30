# 夜馆点灯人 P133
双击 index.html。Akari照明：白格放灯，光沿正交到墙，灯不互照，数字墙相邻灯数满足。四原创布局由确定性随机顺序贪心铺灯后赋墙数字，再完整搜索并去重验证唯一。提示扩展当前灯，不保证局部推理。点击移除、撤销、冲突显示。
## 参照
- [Nikoli Akari](https://www.nikoli.co.jp/en/puzzles/akari/)：规则权威。
- [MIT OCW algorithmic lower bounds](https://ocw.mit.edu/courses/6-890-algorithmic-lower-bounds-fun-with-hardness-proofs-fall-2014/d31100411b981d21625aae116b68a0c9_ziViLYrf1Ak.pdf)：真实计算复杂性课程示例。
- [Logic Masters India Nikoli selection](https://logicmastersindia.com/lmitests/dl.asp?attachmentid=22&view=1)：公开活动的光照规则说明。
## 迭代
V0 射线/照明/墙约束/枚举与Node测试；V1 灯光格与数字墙；V2 放灯、撤销及全局提示；V3 Chromium实操四关完成、互照错误提示、移动离线。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
