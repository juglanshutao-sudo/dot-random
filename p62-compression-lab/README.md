# P62 字节折叠所
双击 index.html，输入 UTF-8 文本或本地任意字节流（≤32768B），真实生成并下载两份自定义文件，实际重新解码。公开实验仅合成字节。不是 ZIP/PNG 等标准格式，不支持任意格式，不含认证校验和且不能检测所有损坏，不能用于敏感数据保管或生产压缩承诺。
- RLE DRL1：4魔数、4原长度（大端 u32），后接 (1B count,1B symbol) 对，计数1..255。
- Huffman DHF1：4魔数+4原长度+2频数表项数+每项1B symbol/4B count+4实际位长；用确定性 (freq,min symbol) 建树，原始串由树叶码的真实位序列填充到字节，低位补零。空与单符号不需 payload。含头总长=14+5k+ceil(bits/8)，实物不是理想估算。解码验证原长度、频数、位长与填充。
- 头部格式和算法各自明确、相同数据比较；不同的头部设计会改变结果。原始文件直接使用实际字节数，未假设有相同格式头。
## 核实参照和需求
[Princeton Algorithms 5.5 数据压缩](https://algs4.cs.princeton.edu/55compression/) 介绍变长前缀码、熵及RLE；[Huffman API](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Huffman.html) 处理8位字节的实际编/解码；[RunLength API](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/RunLength.html) 公开RLE实现思想（本作按字节而非位）；[Princeton 压缩作业](https://coursera.cs.princeton.edu/algs4/assignments/burrows/specification.php) 明确要求压缩与逆变换二进制输入，公开实际教学需求。独立原创实现，不复制上述代码。
另两份独立参照：[Huffman 1952 原论文（Stanford 托管）](https://web.stanford.edu/class/ee398a/handouts/papers/Huffman%20-%20Min%20Redundancy%20Codes%20-%20IRE52.pdf#page=2)：二元前缀最优编码；[IETF RFC 1951](https://datatracker.ietf.org/doc/html/rfc1951)：真实标准格式的前缀码与格式头/位打包要求；本作不是 DEFLATE。
## V0–V3
V0 先写红灯测试；V1 模型双编解码、单符号/空和错误处理，60固定随机和特定例、3/3单测；V2 输入/导入、真实编码表、头部及载荷图；V3 固定实验JSON、下载两格式、实际重新导入、解码字节下载，桌面/窄屏离线操作。
## 实验
假设：RLE 在长重复段占优，Huffman 更适合频数偏斜；均匀分布含头部可能膨胀。三类序列、3长度128/1024/8192、8个LCG种子，72组。长重复段(长度1..80，0..15)、偏斜(80%来自0..3，其余0..31)、均匀0..255；各类总原始74752B，实验实际 RLE/HUF：runs 3780/37998 B，skew 124084/33637 B，uniform 149082/99085 B。72/72 逐字节还原一致，数据支持本有限采样假设而非任意文件，未测时延。频数表头不紧凑，容量越小越可能膨胀。完整原始记录 evidence/experiment.json。
复现：node --test test.cjs；node build.cjs；CHROME_BIN=/usr/bin/chromium python browser_test.py；node -e 'console.log(JSON.stringify(require("./model.js").experiment(),null,2))'。作者非独立评审。

0.1.1：独立预审发现格式名继承对象属性可进入错误编码分支，显式枚举两合法格式，添加四个非法格式参数测试，4/4单测与双屏复测。
