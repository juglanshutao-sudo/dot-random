# 三角像素面积实验室
双击 index.html 离线使用，切换12个原创三角样本及1/2/4/8采样，显示实际覆盖图与误差，可下载48组指标。每个像素面积由三角形针对方形四个半平面裁剪后用鞋带公式算得；JS浮点计算，Python Fraction逐像素验证。边界点计入单三角、零面积采样为0。对细长、裁边、反向、退化等有界案例，误差不是耗时，也不推断所有网格或共享边抗锯齿。
## 参考与公开需求（已检索）
- [Saarland University Rasterization & Clipping](https://graphics.cg.uni-saarland.de/courses/cg1-2024/slides/CG-09-Rasterization.pdf)：覆盖比例、多重/超级采样定义。
- [Stanford CS248 rasterization](https://www.graphics.stanford.edu/courses/cs248-08/scan/scan1.html)：图元边界采样以及尖端抗锯齿教学需求。
- [LSU GPU Rasterization](https://www.ece.lsu.edu/koppel/gpup/2017/set-3-rend-pipe.pdf)：像素中心及共享边约定，本实验只处理独立三角，不模拟GPU规范。
## V0–V3
V0 写面积、方向、外域和工作量测试，未有模型红灯记录。V1 裁剪及点积符号测试通过。V2 12案例×4分辨率实际数据，Fraction独立精确验证。V3 离线图、CSV和双屏交互测试；重新生成 node generate_data.cjs && python verify_raw.py && python build.py，Node单测 node --test test.cjs；浏览器 CHROME_BIN 指向 Chromium 执行 python browser_test.py。全部图形原创，无外部运行依赖。
## 实际结果（12案例，每案256像素）
| 每边样点数 | 全部案例的平均 MAE | 最坏案例的 MAE | 每案样点数 |
|---:|---:|---:|---:|
|1|0.02698262|0.06307495|256|
|2|0.01219403|0.02257414|1024|
|4|0.00541243|0.01077002|4096|
|8|0.00251066|0.00489062|16384|
本有限案例集平均误差减少，但四倍样点工作量不表示四倍实际耗时，也不保证每个像素或任意三角单调。可证伪假设：该固定案例集中平均MAE随采样倍增降低；原始JSON及CSV可重算上述汇总。
