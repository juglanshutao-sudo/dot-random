# P364 温标双轨尺
温度点和有符号温差分别转换，K/°C/°F，温度点限定非负K的常规模型，拒绝低于0K。普通十进制≤10^9、最多9小数；BigInt有理精确运算，保留分数，显示9小数内half-away舍入。无测量精度/设备/临床建议。
## 需求及核实参照
- [BIPM SI Brochure](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf#page=19)：热力学温度、273.15与温差相同尺度。
- [NIST SI units temperature](https://www.nist.gov/pml/owm/si-units-temperature)：实际温度计量及华氏间隔。
- [NIST exact conversions](https://www.nist.gov/pml/owm/metric-si/unit-conversion/approximate-conversions-metric-us-customary-measures)：实际跨单位转换公式。
## V0–V3
V0红测，V1精确有理值及边界，V2点/差双界面，V3真实离线Chrome绝对零、低于零、温差、循环小数、双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
