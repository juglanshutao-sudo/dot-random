# 《压力回线》v0.1.1 · 独立迁移复验报告

**评审结论：需修正，不签无条件独立验收。** 常规量级的升/降程读数、误差及方向差的计算、精确阈值比较、交互与导出均有独立实测支持；可接受输入的极端数值存在精度矛盾与原始读数导出丢失。可按原件完整迁移到 Dot Random 作为历史作品，不应把迁移或普通范围实测描述为全范围独立验收。评审者未参与原实现或本次迁移复制，未修改以下 11 个原文件；未启动新 Work/Codex。

复验时间：2026-12-30（北京时间）。被评审目录：`pressure-loop--7d3e--p01/`。迁移源：[`batch/20261220-dot-7d3e`](https://github.com/juglanshutao-sudo/codex-random/tree/batch/20261220-dot-7d3e/pressure-loop--7d3e--p01)。

## 一、被评审版本（Git blob SHA-1）

| 文件 | Git blob SHA |
|---|---|
| README.md | cad28775c5dc7c6c7e9cfce0943c277267afa803 |
| app.js | aff42e0689743008a0aa15907ff2486f5853ab17 |
| browser_test.py | e1d9e063a7ca43b30d7fd31e46bc427727589917 |
| build.mjs | 179b6dcd46ef2579e15b0a84131f7df8796c4139 |
| evidence/desktop.webp | 6a5afa7a77975c07a1b40c7aff18e8dca45b54c3 |
| evidence/mobile.webp | a1a377336bd804a2c5cee30cc7fe8392d279d6aa |
| index.html | 18b296597d435e03e143ce2e428c1b4bf1150e79 |
| index.in.html | 9d9308982b4d45661da2d8111a08c8de1ad12ef6 |
| model.mjs | 7317b84d83884e0a9fa281414b9a626d8873541e |
| model.test.mjs | cba24a2a8265492cda6f8b32e08a9510912aa55f |
| project.json | 329c8d19322d532e3a5054c924618d8bbb89bef5 |

原件复制到临时目录再运行构建与作者浏览器脚本，避免它们写入原件的 `index.html` 或 `evidence/`。Node v24.24.0；Chromium 158.0.8127.0；Python Playwright。

## 二、已通过的部分

| 独立检查 | 结果 |
|---|---|
| 临时副本 `node build.mjs`，与原生成文件比较 | SHA `18b296597d435e03e143ce2e428c1b4bf1150e79` 精确一致 |
| 临时副本 `node --test model.test.mjs` | 8/8 通过 |
| 临时副本 `CHROME_BIN=… python browser_test.py` | Chromium 真实 file:// 离线打开、演示值、CSV下载、失效清理、键盘、TSV、单位切换、320/390px 和无外部请求通过 |
| `node --test _lab/batches/legacy-pressure-review/independent.test.mjs` | 4/4 通过；其中 500 组固定种子整数百分比 oracle 独立核验 |
| `CHROME_BIN=… python _lab/batches/legacy-pressure-review/independent_browser.py` | 常规独立手算、实际下载并解析 CSV、320/390/768px 无整页横向溢出、无页面 JS 异常；另复现下述缺陷 |

手算样例（MPa，仅合成数据）：参考值 100/125/150，升程 99.95/124.5/150.1，降程 100.02/125.7/149.95。实测参考跨度 50；最大绝对示值误差 0.7 @ 125，即 1.4%；最大方向差 1.2 @ 125，即 2.4%。两个阈值分别输入 1.4、2.4，严格大于阈值才计超限，所以各 0 点；端点偏移 0.07/-0.15。真实浏览器显示与手算一致，CSV 列及单位正确。原工具对“跨度不等于满量程、方向差不自动等于滞回、非校准证书”的限制明确。

[独立桌面实测截图](legacy-pressure-review/independent_desktop.webp) · [独立 390 px 手机尺寸截图](legacy-pressure-review/independent_mobile.webp)。截图为原版本在 Chromium 中使用上述独立合成读数实际运行所得。

## 三、阻止无条件独立通过的缺陷（P2：极端精度／导出数据一致性）

模型先用 Number 转换录入值，并用浮点差计算图表、摘要、端点、CSV；另把原字符串转成 BigInt 定点十进制做阈值比较。两条计算链在部分接受的输入上不一致。真实页面复现：

```csv
reference,up,down
10000000000000000,10000000000000001,10000000000000000
10000000000000100,10000000000000100,10000000000000100
```

两阈值 0.5%，精确结果的第一点升程误差和方向差都是 1，跨度 100，最大百分比皆为 1%；各 1 点超限。**v0.1.1 实际页面却显示最大绝对示值误差 0%、最大方向差 0%，同时各有 1 点超阈值；CSV 把原始升程 10000000000000001 改为 10000000000000000。**

第二个模型级案例：`0,1e-400,0\n1,1,1`，阈值皆 0；指数范围限制允许该输入，但 Number 下溢为 0，因此同样出现两个最大值 0% 且各 1 点超限。复现脚本：[boundary_repro.mjs](legacy-pressure-review/boundary_repro.mjs)，在未修正版本返回退出码 2（两个案例复现）。[independent_browser.py](legacy-pressure-review/independent_browser.py) 在真实网页中复现第一个案例，同时独立验证常规交互。

README 确实说明图表和 CSV 使用浮点；但 UI 无具体精度边界提示且接受会导致非零数据消失的读数，易造成互相矛盾的摘要/阈值及不可逆的数据舍入，故保留需修正判断。正常量级压力表读数不受该反例直接影响。建议统一用精确十进制差值/跨度生成数值摘要及判断，再以足够精度转换绘图；保留 CSV 原始已验证读数文本；如无法安全转换/展示，明确拒绝并提示支持范围。修复候选须重新运行两条复现及原 8/8、独立 4/4 和浏览器回归。

## 四、剩余限制

- 仅针对上述 SHA 绑定的软件版本，未对真实仪表、实体手机、厂商校准标准一致性、不确定度或实际计量合格作判断。
- 未将合成读数当作实物测量；不宣称校准/合格判定功能。
- 未重新进行三份行业参照的独立外网全文查证（原 README 列出 Fluke / WIKA / NIST 参考），本报告独立计算复验不替代行业适用性/产品认证。
