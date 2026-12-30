# P172 色环欧姆尺
常见四环(2位有效数字)/五环(3位)轴向电阻色环教学，严格首位非0，倍率黑至白10^0..10^9，金/银10^-1/10^-2；容差棕1%、红2%、绿0.5%、蓝0.25%、紫0.1%、灰0.05%、金5%、银10%，使用Vishay经典色表的明确子集。整数微欧姆精确算标称、相对容差上下界（R(1±t)），不让浮点舍入改变边界。显示精确Ω及人类SI单位。手动已识别方向/颜色，颜色同时有文字，不分析实际照片或认证其他编码、零欧、3/6环、温度系数、功率耐压等。可选输入非负普通十进制Ω（≤16位整数、6位小数），只与理论区间比较（含端点），不读取仪器、不判断元件真实安全/合格；测量误差与环境需要另行核验。
## 需求及核实依据
- [Vishay color code chart](https://www.vishay.com/docs/49411/resistor_color_code_calculator.pdf#page=1) 四/五环色表、560k±5%与237Ω±1%例。
- [IEC 60062 overview](https://webstore.iec.ch/en/publication/65655) 电阻值/容差色编码标准范围（仅引用公开概要，不声称查阅完整标准）。
- [DigiKey color code calculator](https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-resistor-color-code) 现场根据颜色读取标称及容差的公开需求。
## V0–V3
V0 先测制造商例、银倍率/灰容差、极值/不合法颜色；V1整数定点计算；V2环形示意、选择与可选实测区间比较；V3实际Chromium样例、精确微欧姆边界及1440/320/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
