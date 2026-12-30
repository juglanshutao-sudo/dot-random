# 格网交会试验 P167
双击 index.html。静态2D AABB闭区间相交（接触、零面积点线也算），投影任何相交点落在同一 floor 格索引；每盒覆盖 min/max floor 全范围，不限制盒大小，候选同格全对去重再精确判定。坐标0..100，边界额外格，整数合成。匹配列表编码 i*n+j（i<j，0起始编号）。无真实物理碰撞/动力学、非扫掠、无实时速度承诺。
## 实验
6种子21–26 × 均匀/聚簇/同点退化 × 32/64/96盒 × 10/25格宽=108组。比较两方法实际完整列表及缺/多；暴力测试数、唯一候选测试、重复枚举、分桶写入、非空格。假设无漏配/额外；非退化样本减少候选；同点退化候选全对。原始JSON和CSV包含两方法实际全列表（不是只总数），证据区另存当前导出。操作计数不等于实际耗时、内存或速度。
## 核实参照
- [NVIDIA GPU Gems Broad-Phase Collision Detection](https://developer.nvidia.com/gpugems/gpugems3/part-v-physics-simulation/chapter-32-broad-phase-collision-detection-cuda)：真实工程广相、空间划分与候选重复。
- [NVIDIA Thinking Parallel](https://developer.nvidia.com/blog/thinking-parallel-part-i-collision-detection-gpu/)：网格尺寸失衡/最坏二次。
- [MDN 2D collision detection](https://developer.mozilla.org/en-US/docs/Games/Techniques/2D_collision_detection)：轴对齐矩形筛查。此项目显式采用闭区间接触规则。
## 迭代
V0 两算法、闭区间边界/零面积与所有实验Node测试；V1 SVG分布与格网；V2 计数、固定种子和原始全列表；V3 真实Chromium导出108组逐值/列表及当前列表、退化/空/零种子，1440/320离线双屏。node --test test.cjs；python build.py；CHROME_BIN=<local Chromium> python browser_test.py。
