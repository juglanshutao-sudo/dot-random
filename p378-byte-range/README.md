# P378 字节片段回执台
RFC9110单bytes范围，GET、HEAD（忽略），已知长度0..60位十进制。精确BigInt，合法可满足206，不可满足416，其他/非法/多范围按允许忽略策略200；零长度非零后缀按RFC可满足但选择忽略Range，避免构造非法206。假定普通无条件200，无If-Range、multipart、其他响应语义和网络。416错误实体长度未建模。
## 核实参考与需求
- [RFC9110](https://www.rfc-editor.org/rfc/rfc9110.html)：§14 字节范围、可满足、忽略策略与Content-Range。
- [MDN HTTP Range](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Range)：真实下载分段及恢复。
- [MDN Content-Range](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Range)：206/416响应头。
## V0–V3
V0红测、V1精确范围、V2回执UI、V3真实浏览器多分支及大数两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
