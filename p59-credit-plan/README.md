# P59 学程棋盘
双击离线 HTML，填匿名课程条目、目标、学期负担上限。编号唯一，学分最多两位小数，以百分之一学分整数计算。严格先修早于课程，0 为计划前已完成（相互先修不要求精确历史日期，但仍需完整有效链与无环），未排为 -，未来 1–8。未知先修、Tarjan 强连通循环、先修同或晚学期及传递无效都显式提示。总安排超限单独报，不等同于先修学分无效，方案只有全体约束及目标达成才为可行。不涉及真实学校目录、成绩、选课、学位认证、必修类别、周末或课程时刻。
## 实际需求与参照
- [University of Guelph Student Planning](https://www.uoguelph.ca/registrar/course-selection/student-planning)：规划时明确显示先修和限制的真实需求。
- [University of Lethbridge Registration Planning](https://www.ulethbridge.ca/ross/registration-guide-planning)：合理规划课程先修序列及追踪已完成课程。
- [Minnesota State Graduation Planner Limits](https://mankato.mnsu.edu/academics/course-planning-and-registration/registration-and-academic-records/degree-planning-and-completion-tools/graduation-planner-and-schedule-builder/graduation-planner-limitations/)：规划与真实注册/指导区别；这里不声明任何学校政策。
## 迭代
V0：固定格式、整数精度、有效先修链；evidence/v0-unit.txt。
V1：未知先修、未排、循环 SCC、传递无效、超限和目标差；evidence/v1-unit.txt。
V2：交互化学分分布、课程诊断、修改后清空旧结果与报告。
V3：真实 Chromium 走缺先修→可行规划→超限→循环四状态、下载、390px 测试。
复现：node build.cjs；node --test model.test.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py。
