# 双精度解剖台
打开 index.html；十进制输入（含科学记数）实际由 JS Number 转换，DataView big-endian 读出 IEEE754 binary64。BigInt 有理数精确比较输入和存储值，误差以分数表示；识别恰好中点，展示取偶数尾数和方向。解码16位十六进制（可带0x），点击64位翻转，展示真正位图与相邻值。全1指数字段NaN/无穷，零指数次正规/有符号零；NaN原始payload只在位型输入保留。相邻值按数值顺序，±0视同一数值，不把另一个符号零当相邻的严格较大/较小数。
十进制字符串限1200字符、指数±1500，有限误差用精确分数；溢出无有限误差，不声称识别无穷阈值的中点。JS最短往返十进制并非完整精确十进制；公式整数尾数×2幂是准确值。无硬件或特定编译器保证。
## 参照
- ECMAScript 2020 https://tc39.es/ecma262/2020/ ：Number二进制64位、roundTiesToEven及NaN规范。
- Oracle Numerical Computation Guide https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac020351.html ：渐进下溢、次正规精度。
- Python Floating Point Tutorial https://docs.python.org/3.11/tutorial/floatingpoint.html ：0.1表示误差与真实有理数。
## 验证、迭代
V0写位型、边界、舍入和邻居测试，模型缺失失败；V1 DataView和BigInt模型；V2加入位翻转、符号/指数/尾数分组及精确误差；V3 独立Python struct/Fraction生成200随机十进制参考（evidence/reference.json），与模型逐条比对；实际双视口离线操作、NaN payload、最小次正规、负零与翻转、恰中点。
python experiment.py / node --test test.cjs / node build.cjs / CHROME_BIN=... python browser_test.py。作者测试，等待独审。
