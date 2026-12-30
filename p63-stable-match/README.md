# P63 双向配对演练
打开 index.html，虚构任务/服务器同样数量2–12，完整严格偏好，每行一一排列编号1..n。Gale–Shapley 提出方依次申请首选未申请对象；接收者保存目前最喜欢申请，释放次优候选。可更换提出方、逐步浏览真实临时匹配、两方最终排名、验证任意一一匹配的阻塞对。中间暂存状态不声称稳定；稳定定义为无一对非现配对象彼此严格更偏好。提出方最优稳定解并非总效用最优或公平保证。不用于真实人事/招聘，没并列、不完整、容量不等或多对一。
## 参照与需求
- [Princeton 稳定匹配公开课程](https://www.cs.princeton.edu/courses/archive/spring13/cos423/lectures/01StableMatching-2x2.pdf#page=3)：deferred acceptance及稳定性证明，公开教学算法需求。
- [Stanford EE384M](https://web.stanford.edu/class/ee384m/Handouts/handout8.pdf#page=10)：通信课程中的稳定匹配与阻塞对。
- [A. Roth, Gale and Shapley revised](https://web.stanford.edu/~alroth/papers/GaleandShapley.revised.IJGT.pdf#page=5)：拒绝机制保证无阻塞对、条件依赖双边偏好。均为真实公开，一般教学而非客户。
## V0–V3
V0 先写双解、独立枚举所有4!方案、非法边界红灯；V1 实现两方向、真正步骤快照和阻塞对，35种子×24全排列检查提出方最优性，3/3单测；V2 配对连线、步骤滑条及任意方案验证、偏好输入和随机；V3 对照最终两种映射与排名、清理陈旧状态、真实桌面/移动复测并截图。
复现 node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。作者自测非独立评审。
