# P362 结构约束核对台
有限2020-12关键词：bool schema、type单/多类型、properties、required、additionalProperties布尔、items单schema、enum结构等值。严格拒绝所有其他关键词，包括$ref。JSON.parse重复键末值、有限binary64数值，绝对值≤MAX_SAFE_INTEGER；不是任意精度或完整Schema。JSON Pointer实例键路径精确编码~0/~1，根空指针，缺失键标示拟缺位置。只读文本，不加载外部、不执行代码。
## 核实资料与需求
- [JSON Schema 2020-12 validation](https://json-schema.org/draft/2020-12/json-schema-validation)：type, required, enum结构标准。
- [Object guide](https://json-schema.org/understanding-json-schema/reference/object)：真实结构校验与额外键。
- [Array guide](https://json-schema.org/understanding-json-schema/reference/array)：items单双语义。
## V0–V3
V0失败先验；V1 schema自身与实例递归；V2精确路径可读；V3真实Chrome嵌套错误、合法、长路径、外部ref拒绝和双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
