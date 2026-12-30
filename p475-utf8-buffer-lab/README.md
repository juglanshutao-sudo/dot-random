# 字节缓冲断点实验 P475 v0.1.0
打开 index.html，无网络。实际 JavaScript/WebAssembly、固定缓冲或流式文本编码经常遇到 UTF16代码单元与 UTF8字节不同、无法放入完整标量、分块误切代理对的问题。API read/written 能正确反馈读写量，但调用方必须处理零进展终止、不可误用未写入缓冲尾部。
已核实：[WHATWG Encoding TextEncoder encodeInto](https://encoding.spec.whatwg.org/#dom-textencoder-encodeinto) 原生方法及read/written；[Web IDL USVString](https://webidl.spec.whatwg.org/#idl-USVString) Unicode标量转换；[RFC3629](https://www.rfc-editor.org/rfc/rfc3629.html) UTF8每标量最多4字节；[MDN encodeInto](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder/encodeInto) read为UTF16单元、written为字节。原始JSON字符串≤1024 UTF16单元，允许孤立代理；完整TextEncoder以USVString转换孤立代理为U+FFFD，合法配对保留；严格UTF8 TextDecoder(ignoreBOM:true)保留BOM，不规范化结合符、不宣称非法代理可逆。容量整数0–64；固定N缓冲每次编码余下字符串，收集written前缀，read=0停止；适应策略固定缓冲失败后临时4字节重试，随后恢复N，循环≤2×UTF16长度；缓冲先填0xA5未用尾部必须保持。朴素基准按N个UTF16单元分段分别TextEncoder再连接，N并非字节上限，N=0非空输入无进展直接停止；可能拆代理、产生额外替换字节。所有完整比对以整串原生UTF8为参照，输出有效文本即scalar化序列。
探索：20个原创建模文本（空、ASCII、2/3/4字节、结合/预组合、ZWJ、VS、BOM、CRLF/NUL、有效配对、孤立/连续/颠倒代理、真实替换符等），8种N，共160组；Chrome两宽实测320组，全部原生调用每步的read/written/容量/尾部/剩余单元/停滞/临时回退/拼接字节由独立Python逐标量贪心可容纳前缀、UTF16切片及scalar替换逻辑核实。原始160组归档gzip无损+解压SHA。
V0：先写astral切片、孤立代理、BOM、边界和终止单测，缺模型失败；V1原生算法+三组单测通过；V2首次测试工具跨JS/Python的代理字符传输失真，改用JSON.stringify结果再由Python解析以原样转义孤立代理（保留初次harness失败）；复测实际双宽通过，包含1024单元、0缓冲、修改失效与无页面横溢；V3独立Python归档逐步骤复算及统计。作者测试不是独立评审。
实际统计，列为 N / 案例 / 固定完成 / 适应精确 / 朴素精确 / 适应临时缓冲次数：
    0 20 1 20 1 44
    1 20 3 20 14 35
    2 20 6 20 16 29
    3 20 14 20 19 9
    4 20 20 20 19 0
    5 20 20 20 19 0
    8 20 20 20 20 0
    16 20 20 20 20 0
    160 archived cases: independently reconstructed UTF16 scalar stream, buffer maximal prefix, tail sentinel, fallback and naive slicing exact PASS

限定本合成语料与这个调用策略，不推广为性能、峰值内存、生产级流式编码或通用语言质量结论。复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
