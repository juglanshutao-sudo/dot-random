# 猜位与折半
有序整数范围±1e9，返回任意命中索引或−1。插值根据两端值估计，端点相等/超范围/单元素安全退出，夹紧位置；至多2ceil(log₂N)轮后用二分剩余区间防退化。每次元素读取计一个探针（含两端及重复读取），预检/构建/图不计；非墙钟速度。模型≤10000，UI≤1024。
## 实验
20种子×4分布×2规模128/512×6查找=960查询，原始数组、目标、实际读序列及结果 evidence/experiment.json。每类240，二分/插值探针：均匀1960/856；偏斜1940/5160；重复1100/680；极端1920/6900。偏斜40、极端120次转二分。100额外种子×6目标独立includes判断，重复/all equal/空数组/无效输入，手算端点读数。
## 参照
- UNI CS3530 https://www.cs.uni.edu/~wallingf/teaching/cs3530/readings/interpolation-search.html ：分布假设与插值。
- UVM CS2240 https://www.uvm.edu/~cbcafier/cs2240/content/09_hashing/01_searching.html ：排序数组查找方法。
- Wisconsin Efficiently Searching Sorted Arrays https://pages.cs.wisc.edu/~chronis/files/efficiently_searching_sorted_arrays.pdf ：偏斜退化及实际查找比较。
## 迭代
V0先写测试失败；V1真实探针和防退化、固定实验；V2值分布和读序列；V3失效/边界、1440/320真实浏览器。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
