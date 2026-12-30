# 分块缓存显影
模型 n≤48、UI≤24，矩阵元素整数，真实乘加输出C；每乘加访问A读、B读、C读、C写，共4n³；行主序、每行缓存4元素、A/B/C独立对齐空间；冷启动全相联LRU、存储视同写分配，忽略寄存器、预取、写回/组冲突/硬件计时。普通i-j-k vs I-J-K/i-j-k，同等实际访问数仅改变顺序。块不整除时截断边界。
## 实验
固定种子12 × n8/16/24 × 块2/4/8 × 容量4/16/64=27组，原始A/B、C、计数见 evidence/experiment.json；n3代表完整真实访问轨迹 trace-example.json。20胜、2败、5平；如n16 cap16普通5184，分块1600/576/1280。非实际硬件速度。18参数组合独立点积oracle+列表LRU逐访问重演两种算法，手算单行和非法参数。
## 参照/需求
- Cornell CS3410 Cache Optimization公开矩阵分块作业 https://www.cs.cornell.edu/courses/cs3410/2024fa/assignments/cacheblock/instructions.html ：直接工程教学需求。
- CMU compiler locality https://www.cs.cmu.edu/afs/cs/academic/class/15745-s08/www/lectures/lect8-locality.pdf ：循环分块和空间/时间局部性。
- MIT 18.335 https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-4/ ：缓存模型与分块局限。
## 迭代
V0先写测试失败；V1真实乘法与LRU、27实验；V2真实结果矩阵和访问序列预览；V3边界/失效、1440/320浏览器实际操作。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
