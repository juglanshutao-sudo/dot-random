# P64 依赖工序图
打开 index.html。每行 ID,时长,依赖ID（空格隔开，第三列可省），1–30项，ID字母开头≤12字符，时长1–999整数。依赖方向前置→后继，全任务需完成、无资源限制、无日期/并行工人、无滞后量，只结束-开始依赖。Kahn 拓扑排序；若剩余，DFS回边给一条真实有向环，另列受阻节点（受阻未必都在环）。正向扫描 ES=max(前置EF)、EF=ES+duration；终期=max EF；后向扫描 LF=min(后继LS、无则终期)，LS=LF-duration，slack=LS-ES。沿正向父指针给一条真实最长路径，零时差的任务可能存在多条路径，图只标一条。最早甘特按数据绘制工序/依赖；JSON可导出精确计划。现实项目资源、风险、假日、多人协同均未建模，不保证工期。
## 真实核实公开来源
[NetworkX DAG guide](https://networkx.org/nx-guides/content/algorithms/dag/index.html)：拓扑顺序支持电子表格与代码依赖更新；[Python graphlib](https://docs.python.org/3/library/graphlib.html)：公共API任务依赖与有向环异常；[CMU 教材 Fundamental Scheduling](https://www.cmu.edu/cee/projects/PMbook/10_Fundamental_Scheduling_Procedures.html)：关键路径前后向计算及资源限制；[MIT 1.204 Problem Set 5](https://ocw.mit.edu/courses/1-204-computer-algorithms-in-systems-engineering-spring-2010/b5a50a9181b97500e8d6d05bef481e24_MIT1_204S10_assn5.pdf#page=1)：明确计算ES/LS/终期教学需求。非客户承诺。
## V0–V3
V0 先写手解菱形、断开任务、循环、非法及随机图路径枚举测试；V1 Kahn+DFS见证、正后向/最长路径，100固定种子小DAG全部与独立递归路径枚举一致；V2 内嵌HTML真实依赖甘特图、完整计划表、循环诊断及陈旧清空；V3 JSON真实下载、桌面及390移动离线实操作回归。菱形 A3→B4/C1→D2，另有E2独立，最短总时长9，路径A/B/D，C时差3、E时差7。
复现 node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。作者自测非独立评审。
