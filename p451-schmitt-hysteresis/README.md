# 双阈状态回线 P451
打开 index.html 离线模拟理想反相比较器状态，不提供硬件搭建、具体器件、参数选型或电网操作。
- Analog Devices [Curing Comparator Instability with Hysteresis](https://www.analog.com/en/resources/analog-dialogue/articles/curing-comparator-instability-with-hysteresis.html) 说明慢变信号叠加噪声多次越阈的真实需求。
- Texas Instruments [Inverting comparator with hysteresis](https://www.ti.com/document-viewer/lit/html/SNOA997) 明确不同输出状态门限及反相判定。
- Analog Devices [Activity: Op Amp as Comparator](https://wiki.analog.com/university/courses/electronics/electronics-lab-opamp-comparator) 课程说明方向、状态记忆及回授门限。
本页数学关系 V+=β Vout+(1−β)Vref。VH>VL、范围−12…+12V，Vref 在电平之间，β=.01–.95，输入幅值0–12V，确定性扰动0–2V；设浮点上阈必须严格大于下阈。阈值等号约定在对应当前状态下触发，阈间保留。采样输入为2周期三角波加17次/周期正弦扰动，401点；从采样点i=1开始统计与上一点的状态差异，初始状态可能在点0立即改变。不模拟带宽/时域连续触发、延迟、器件共模、电源、硬件实现；次数只对应所列采样，不保证所有波形都减少切换。
复现 node build.cjs；node test.cjs；CHROME_BIN=/path/to/chromium python browser_test.py。
