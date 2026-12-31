# 时钟页替换
实际需求：操作系统内存页替换需要用低额外信息粗略替代LRU，P61已有FIFO/LRU/OPT，此项目新增时钟指针、引用位、候选扫描细节。
- https://web.sfc.keio.ac.jp/~rdv/keio/sfc/teaching/undergrad-OS/undergrad-OS-2016/lec08-page-replacement.html 硬件引用位与CLOCK。
- https://cs.nyu.edu/~gottlieb/courses/os202/class-notes.html 二次机会队列和时钟指针。
- https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/9_VirtualMemory.html 虚拟内存替换需求。
容量1–16，0–31页，500访问内。空槽引用位0、插入或命中置1。CLOCK候选检查只计缺页槽检查，含最终选择；假设缺页成本统一乘缺页数，不是延迟或耗时。
V0先写独立转动队列与LRU/FIFO列表测试，缺模块红；V1 200组容量1–8、150访问的逐步状态和缺页、检查数量核验；V2 108个真实合成流，3/6/12容量、12种子、均匀/局部/漂移，各200访问，原始流与真实汇总见experiment.json及experiment-summary.txt，限定样本不推广胜负；V3实际离线双宽、空流、错误、陈旧清除。
复现 node test.cjs; node experiment.cjs; node build.cjs; CHROME_BIN=<chromium> python browser_test.py。
