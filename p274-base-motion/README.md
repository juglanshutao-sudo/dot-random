# 基座振动传递
单自由度线性弹簧与黏性阻尼，基座谐波位移输入；H=(1+j2ζr)/(1−r²+j2ζr) 是质量的绝对位移传递，Z/Y=H−1为相对位移。幅度/相位分别用hypot与角度差，r=1 ζ=0没有有界受迫特解；无阻尼非共振仅假设自由项不计。阻尼0或≥1e−8、r≤10避免数值极端。图为本数学模型，不用于真实隔振安全设计、设备选型。
公开需求与核实参照：
- Duke Structural Dynamics Simple Oscillators，基座谐波传递率及响应：https://people.duke.edu/~hpgavin/StructuralDynamics/SimpleOscillators.pdf#page=23
- Purdue vibration isolation animation，r=√2时位移传递率为1：https://www.purdue.edu/freeform/ervibrations/chapter-v-animations/vibration-isolation/
- Notre Dame AME30314 lecture chapter4 Displacement Transmissibility figure：https://academicweb.nd.edu/~powers/ame.30314/notes.pdf#page=130
node test.cjs；node build.cjs；CHROME_BIN=实际Chromium路径 python browser_test.py。作者验证。
