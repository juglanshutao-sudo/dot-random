# 整数折叠仓
离线打开 index.html，生成或编辑int32，编解码两种真实二进制并可下载。自定义格式4B魔数ZZV1/DZV1+4B小端数量+varint载荷。差分首项原值，后续有符号差最大±4294967295，精确Number算术（ZigZag最大8589934590）不发生32位截断；解码int32范围验证，拒绝截断、过长、非规范和尾部多余字节。无校验和，不兼容protobuf/Parquet/Avro。模型最多20000项、UI4096。
## 实验
20种子×3类型×2长度=120序列，evidence/experiment.json 包含真正原始整数、两个完整二进制字节数组及长度，两种解码逐序列验证。平稳38720→13200、趋势38720→13200、跳跃13120→25880；含同等8B头。跳跃的各原值可单字节，但差分跨127阈值需2B，反例明确。100额外种子独立长度阈值oracle与完整解码比较，边界最小最大int32。
## 参照
- Protobuf 官方 https://protobuf.dev/programming-guides/encoding/ ：ZigZag与varint。
- Parquet官方 https://parquet.apache.org/docs/file-format/data-pages/encodings/ ：差分整数编码原理（实现不兼容）。
- Avro规范 https://avro.apache.org/docs/1.9.0/spec.pdf ：带符号数变长ZigZag。
## 迭代
V0测试先写失败；V1真字节编码解码、固定实验；V2真实字节十六进制和下载；V3边界/失效/实际下载 byte-by-byte 与双屏。node build.cjs / node --test test.cjs / node experiment.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
