# P346 缓存再验证岔路
GET/HEAD、资源存在且普通200基线。INM优先；弱比较ASCII实体标签（含引号内逗号），*独立匹配已存在资源。无INM时已知有效Last-Modified≤IMS给304；仅IMF-fixdate GMT，历史HTTP日期不判定，形似IMF但不合法的IMS视为无效。不是通用HTTP实现、不发送网络请求。
## 需求与核实参照
- [RFC9110](https://www.rfc-editor.org/rfc/rfc9110.html) §13.1.2/3/13.2.2：条件头评估顺序。
- [MDN If-None-Match](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-None-Match)：实际缓存重验证弱匹配。
- [MDN If-Modified-Since](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/If-Modified-Since)：时间回退验证和优先级。
## V0–V3
V0红测、V1有限词法及规则、V2头字段模拟、V3实际Chrome条件分支和两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
