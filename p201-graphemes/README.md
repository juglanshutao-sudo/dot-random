# P201 字素显微镜
Intl.Segmenter grapheme 实际分割；UTF16单元、代码点、字素簇不同，示例组合音标、旗帜、家庭ZWJ和CRLF。文本框会规范化换行，原始CRLF合成样例保留，编辑后改为文本框内容。输入最大20000单元，完整统计、200簇明细；不正规化或假设渲染字形，运行环境ICU/Unicode规则可能不同，不支持API则明确报错。孤立代理项标记。
## 需求与核实参照
- [Unicode UAX29](https://unicode.org/reports/tr29/)：默认字素边界用于用户感知字符。
- [ECMA402 Segmenter](https://tc39.es/ecma402/#segmenter-objects)：实际程序分割API。
- [MDN Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)：浏览器支持范围与文本分割使用需求。
## V0–V3
V0 五组先写测试失败；V1 Intl分割及三种统计；V2 安全文本明细、原始CRLF；V3 实Chrome多语、组合、空串、离线双尺寸。作者自测。复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。
