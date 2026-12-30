# 偏航穹室 P38
离线打开 index.html；方向键/四向按钮改变重力，球滑至阻挡前，不可主动刹车。沿途收齐 A、B 且停在 ◎ 才过关，障碍不计步；支持撤销重置及最短路提示。六张地图由原创固定种子随机生成并筛选。
## 迭代与证据
- V0 core.js 固定种子采样墙与标记，滑行、沿途位掩码、目标检测；BFS 以 (r,c,mask) 为节点（单看位置不够），不可达局面不选。
- V1 从固定种子筛出六关，实际脚本输出最短 5、6、9、11、14、16 倾。
- V2 增加上一倾轨迹、撤销、方向键、触控及真实 BFS 提示；提示不自动执行，死局说明可撤销。
- V3 独立打包；Node 测试边界、双标记同一路、不可达、六关重放；真实浏览器的六关操作证据见 evidence/。作者自测；独立评审未完成。
## 三项核实参考
- [Ricochet Robots 原游戏说明](https://images-cdn.zmangames.com/us-east-1/filer_public/c0/b4/c0b482f1-ad3e-4e5d-ae48-0c11aa7c317a/en-ricochet_robot-rules.pdf)：滑到阻挡的空间思维，本项目不复制棋盘、多球规则或素材。
- [Simon Tatham Inertia](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/inertia.html)：滑行及沿路收集的经典机制；本作没有八方向、雷区、全图宝石和停靠格。
- [Princeton Algorithms 4/e BFS](https://algs4.cs.princeton.edu/41graph/)：无权图最短路径。此处每次有效倾斜等权；状态量最多 4n²，提示为从当前状态的 BFS。
## 复现
python build.py；node --test test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。关卡顺序按最短距离并非声明的人类难度。实时模拟为理想离散规则，不是物理引擎。
