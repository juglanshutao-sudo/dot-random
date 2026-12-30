# P106 JSON 手术台
有限 RFC6901 JSON Pointer + RFC6902 JSON Patch 本地沙盒。支持空指针根、斜杠分段、~1/~0顺序解码；数组无前导0索引，-仅add；必须存在的父路径。add插入数组或设定对象键、remove/replace需存在、test按JSON结构深比较（对象键顺序无关），根可add/replace/test。copy/move、根删除、URI fragment及额外操作字段拒绝。解析器严格JSON语法、拒绝重复对象键、非有限数、非安全整数；普通小数按IEEE754 binary64，可能舍入/下溢，不支持任意精度。每JSON≤100000字符/64嵌套层/100步骤。对象以null-prototype存储，own-key查找，不解析执行代码。操作应用独立副本；任一步失败丢弃全部结果，原文不改。 
## 公开需求与核实依据
- [RFC6901](https://www.rfc-editor.org/rfc/rfc6901.html) 标准值路径定位与转义。
- [RFC6902](https://www.rfc-editor.org/rfc/rfc6902.html) patch操作语义、测试和原子错误。此工具明确有限支持。
- [RFC8259](https://www.rfc-editor.org/rfc/rfc8259.html) JSON语法、对象键唯一建议与数值互操作限制。
## V0–V3
V0先写指针转义/原子失败/数组/原型/重复键测试；V1严格解析和操作副本；V2交互读取/原子预演/导出；V3 Chromium真实失败、转义路径、导出、手机/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
