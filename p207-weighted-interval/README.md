# 时段价值拼图
最多64任务，整数端点−100..100，长度正、整数价值±10000。半开[s,f)兼容f≤s；闭[s,f]兼容f<s。按结束排序、二分前驱，DP择最大值，平局跳过，回溯输出一个真实最优集合。负值可忽略，空集0；不是多机器/现实项目承诺。
## 验证
200种子10任务，两个约定分别枚举全部1024子集，独立成对兼容与最大价值oracle；实际选集互不冲突，和值正确。触点例半开11闭10，负权、空、非法长度。3组Node，真实1440/320浏览器操作。
## 参照/需求
- UW CSE417 https://courses.cs.washington.edu/courses/cse417/25au/readings/weighted_interval_scheduling.html ：接触允许、回溯。
- UMD CMSC451 https://www.cs.umd.edu/class/fall2017/cmsc451-0101/Lects/lect10-dp-intv-sched.pdf ：严格兼容前驱及递推。
- Northeastern CS3000公开教学viz https://khoury.northeastern.edu/home/pandey/courses/cs3000/fall26/demos/wis.html ：实际教学需求。
## 迭代
V0测试先写失败；V1真实DP/子集oracle；V2时段图、实际选择和表；V3参数失效、1440/320实测。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者自测非独审。
