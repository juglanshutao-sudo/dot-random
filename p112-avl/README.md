# 旋转书架
打开 index.html；插入删除−999..999整数，重复忽略，删除不存在不改变；界面32节点上限。LL/RR/LR/RL和删除旋转预设；中序显示、树上高度与平衡因子，旋转日志保存实际原子前后局部子树快照。二孩子删除使用右子树最小后继；回溯逐级更新高度、修复失衡。不是B+树/磁盘索引，纯内存二叉搜索树。
## 真实验证
四旋转手算、100种子×200插删（每步独立递归检查严格BST、正确高度、|平衡因子|≤1，并与排序Set核对）、重复/非法/两子删除。三组Node自测以及实际浏览器插入、删除、预设和双屏操作。
## 需求/参照
- Illinois公开AVL lab https://courses.grainger.illinois.edu/cs225/fa2022/labs/avl/ ：要求插删旋转与重新平衡。
- MIT 6.006 Recitation4 https://courses.csail.mit.edu/6.006/spring11/rec/rec04.pdf ：删除可能沿祖先多次旋转。
- UTK CS202 https://web.eecs.utk.edu/~jplank/plank/classes/cs202/Notes/AVL-Trees/index.html ：高度、平衡约束及旋转。
## 迭代
V0测试先写失败；V1AVL模型、旋转快照和独立不变量；V2当前树及原子前后图；V3限制、真实离线浏览器双视口测试。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测非独审。
