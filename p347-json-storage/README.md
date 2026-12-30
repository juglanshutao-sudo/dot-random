# P347 JSON列装实验
严格同一合成schema/行序，JSON.stringify压缩空白（无BOM、UTF8）。row=array of objects；column=object of equal arrays；NULL位置保留，不使用稀疏或字典编码。Node/浏览器 CompressionStream gzip真实字节，独立Python解压、UTF8紧凑JSON字节及种子重建。无速度/内存/真实数据库结论。 
## 核实需求与来源
- [RFC8259](https://www.rfc-editor.org/rfc/rfc8259.html)：JSON数组对象、UTF8编码。
- [MDN CompressionStream](https://developer.mozilla.org/en-US/docs/Web/API/CompressionStream)：原生gzip。
- [Apache Arrow transfer](https://arrow.apache.org/blog/2025/01/10/arrow-result-transfer/)：实际行/列表示与传输需求；本项目并非Arrow。
## V0–V3/实验
V0红测、V1固定schema/可逆压缩、V2字节可视交互、V3 108组真实生成与Python independent exact oracle+Chromium真实导出。12种子×3规模(8,64,512)×3模式：重复、high cardinality、nullheavy。raw证据 evidence/experiment.json.gz（解包后原始JSON和压缩流base64）。实际Node结果：
repeat 36 column raw smaller 36 column gzip smaller 24 row gzip smaller 12 same gzip 0 sum raw row/col 395976 173088 sum gzip row/col 24100 19847
unique 36 column raw smaller 36 column gzip smaller 34 row gzip smaller 1 same gzip 1 sum raw row/col 595052 372164 sum gzip row/col 142709 131656
nullheavy 36 column raw smaller 36 column gzip smaller 27 row gzip smaller 9 same gzip 0 sum raw row/col 384807 161919 sum gzip row/col 16675 14194
复现 node experiment.cjs; python oracle.py; node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。Node与浏览器压缩实现版本可能略有差异，原始数据与gzip解码可靠。作者自测。
