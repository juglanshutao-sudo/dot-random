# 稳定计数排序
MIT 6.006讲义讨论附属数据稳定计数排序，UTSA线性时间排序和NTNU课程强调键范围大小与计数桶内存。此处0–80记录，整数键−50至50，每个记录携带自动原输入位置ID。桶按实际最小最大范围分配，计频与前缀起槽，再顺序扫描输入放入桶的下一槽；保持同键ID次序。对照稳定插入排序（只右移严格更大键）。不同于P237稳定归并/快排，以及P493多轮32位radix。计频加一、前缀桶处理、输出槽写、插入键比较/右移/最终写均分别按实际动作计数，不包含输入初始化/显示/耗时，不直接比较不同单位。
## 迭代
V0 写独立按键/ID排序、精确桶频率及输出次数断言，缺模型失败；V1 324组长度0–80、四种重复/范围模式，精确稳定输出；V2 三路附ID记录、计数前缀与放置轨迹；V3 实际离线1440/320，手动验证重复顺序、空输入、上界101槽/80记录、非法值及清旧状态，截图。node test.cjs; node build.cjs; CHROME_BIN=实际浏览器 python browser_test.py。
## 核实参照
- https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/cb7df5fee9cb62e0810616491cdd1194_MIT6_006F11_rec07.pdf — 附属数据稳定计数法。
- https://www.cs.utexas.edu/~djimenez/utsa/cs3343/lecture9.html — 键范围线性排序与稳定需求。
- https://franckc.folk.ntnu.no/idata2302/2024/recursion/radix_sort.html — 非比较排序及桶数量空间代价。
