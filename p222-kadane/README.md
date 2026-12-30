# 连续能量窗（P222）
双击 index.html。Kadane 线性扫描，区间非空、下标从0开始、全负返回最大元素、空数组无解。并列先最小左端再最小右端。整数±100万，最多200个；模型逐项记录延伸、重开、当前最佳、全局最佳。穷举3值数组长度1–7全部3279组的全部连续区间独立排序核验。
教学需求/参考：MIT 6.006 明确非空及递推 https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/487dc976eabd0f9bcd6a3c385203ea27_MIT6_006S20_r16.pdf；Maryland最大连续和讲义 https://math.umd.edu/~immortal/CMSC351/notes/maxcontiguoussum.pdf；IIT Bombay课程递归及线性扫描 https://www.cse.iitb.ac.in/~cs601/Lectures/lec6.pdf。
V0 先编写穷举oracle和边界测试，未实现红；V1 模型与单测通过；V2 柱图及真实扫描表；V3 真实双宽浏览器空输入/全负/修改过期/异常测试。node build.cjs；node --test test.cjs；CHROME_BIN 指定浏览器 python browser_test.py。
