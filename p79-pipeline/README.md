# 流水线显微镜
打开 index.html，编辑1–24条 ADD/SUB Rd Ra Rb，虚拟R0–R7初值0–7，可全写入，有符号32位环绕。勾选转发、逐拍查看时间表、真实操作数来源和已WB寄存器。教学简化：顺序五级，每条ALU一拍、MEM空过、WB同拍ID前；IF无预取门控，前一条ID最后一拍才开始下一取指，不展示被冻结的预取；无访存、分支、缓存、真实指令编码。转发ALU EX末得到结果，下一条可次拍EX消费；禁转发则ID等待最新生产者WB。不是实际CPU性能预测。
## 验证
三条链 R1=2+3=5,R4=5+2=7,R5=7−5=2。不开转发11拍/4停顿，开7拍/0停顿；59组20条随机指令，两个模式最终寄存器都与独立顺序解释器相同。逐拍trace保存在模型结果；browser实际切换、特定拍寄存器、错误解析和移动端测试。
## 参照/需求
- Cornell公开Lab 5 https://www.cs.cornell.edu/courses/cs3410/2017sp/labs/lab5/ ：要求填写流水线和操作数源，直接教学需求。
- Berkeley CS152 https://people.eecs.berkeley.edu/~kubitron/courses/cs152-S03/lectures/lec14-pipelining-details.pdf ：转发、RAW、其他种类冒险，本页只处理RAW。
- Cornell ECE4750 https://www.csl.cornell.edu/courses/ece4750-bak/handouts/ece4750-T02-proc-uarch.pdf ：停顿与结果绕行机制。
## 迭代
V0先写手算链和顺序解释测试，模型不存在时失败；V1建调度与实际数值、副本轨迹；V2逐拍格与时间表；V3无效编辑清除、实际双视口离线交互。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试，等待独审。
