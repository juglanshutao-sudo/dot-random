# 延后一字节

公开需求：IETF DEFLATE规范说明lazy匹配，zlib作者文档说明匹配搜索权衡；以教学自定义编码复现，不是DEFLATE。

核实参照：
- https://www.rfc-editor.org/rfc/rfc1951.html
- https://github.com/madler/zlib/blob/develop/doc/algorithm.txt
- https://www.research-collection.ethz.ch/server/api/core/bitstreams/7cbda433-a0fc-4aad-ac52-41cf8dd65a0e/content

格式：4字节大端原始长度头；标志0加字节，标志1加距离和长度。窗口1–255，长度最多2048，引用长度3–255，允许重叠复制，等长选最近；lazy仅下一位置最长严格更长则先发字面。完整编码实际长度，非估计。没有校验和、熵编码或容器；不声称现实压缩率或耗时。

固定3长度×3窗口×3分布×6种子=162组，每组真实原始字节、两套编码、tokens及比较数，严格回环；node experiment.cjs重现，gzip -dc evidence/experiment.json.gz | sha256sum 校验原始SHA。

|分布|Greedy总B|Lazy总B|Lazy胜|Lazy负|平|
|---|---:|---:|---:|---:|---:|
|uniform|30168|30168|0|0|54|
|runs|6549|6488|25|1|28|
|motif|15041|14979|25|2|27|

V0先写测试缺模块红，V1 Node，V2离线页面，V3真实双宽浏览器。