# P551 距离场跳跃传播实验 v0.1.0
需求：图形学距离场/图像形态处理中快速传播结果可能有微小偏差；通过确定性掩膜辨认结果错误，而不是盲目相信算法精确。
参考（检索核实）：
- https://www.comp.nus.edu.sg/~tants/jfa/i3d06.pdf — Rong/Tan 原论文，JFA与误差
- https://www.comp.nus.edu.sg/~tants/jfa-variants.html — JFA变体
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.ndimage.distance_transform_edt.html — 独立 EDT参考
符号距离定义为最近异类像素中心距离（前景负、背景正），非连续边界。每类种子均初始化，9采样同步双缓冲，步长从最高小于N的2幂降到1，JFA+1再做一步。距离相同选行优先最小索引；传播得不到该种子时仍可能标签不同。独立精确枚举与 SciPy 均核验。尺寸16/32/48/64，3图形，种子整数，可导CSV；参数更改立即清空旧结果。
V0 模块缺失红测；V1 实现；V2 72个实验（4尺寸×3种子×3图形×2模式，共138240像素，含重复环），SciPy独立 EDT 精确距离及 NumPy 全枚举最近标签逐点核对。实测普通 JFA 最大误差1px、103个距离不符；+1 最大0.652239px、28个距离不符。不是GPU/运行时间实验，不能泛化所有掩膜。
V3 Chromium 双宽度12配置、输入失效、CSV、无溢出；截图/日志见 evidence。原始逐像素 JSON gzip 无损压缩，SHA256针对解压原文。复现 node test.cjs; node generate.cjs > /tmp/jfa551-raw.json; gzip -c /tmp/jfa551-raw.json > evidence/raw.json.gz; sha256sum /tmp/jfa551-raw.json; python verify.py; python build.py; CHROME_BIN=... python browser_test.py。
