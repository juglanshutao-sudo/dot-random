# P137 缓存时龄表
只输入文本模拟普通HTTP GET 200响应，假定已匹配表示、无授权/条件请求/请求缓存指令。支持Cache-Control、Age、Date、Expires头；重复Age/Date/Expires和指令拒绝；Cache-Control可合并多行，限定无参数标志和数字值（可引号）语法。支持max-age/s-maxage、no-store/private/public/no-cache/must-revalidate/proxy-revalidate；其他指令不建模并明确不确定。限定Age/指令0–2147483647秒，模拟输入非负整数≤10亿秒；Date/Expires仅有效IMF-fixdate（不接受旧格式）。用户提供表观时龄及传输延迟、驻留秒数；初始修正年龄=max(apparent,Age+delay)，当前年龄=初始+驻留。显式时限：共享s-maxage优先，其次max-age，其次两头都存在的Expires−Date（负值截0）；无Date的Expires不推测。严格freshness>age才新鲜。存储限制优先；无缓存命中保证；不建模真实缓存、服务器错误回退、Vary、ETag、启发式有效期、安全配置或实际HTTP请求。
## 需求及核实
- [RFC9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) 年龄、显式新鲜期、重验证和共享缓存语义。
- [RFC9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) IMF-fixdate语法。
- [MDN Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control) 常见 no-store/no-cache/s-maxage 区分与实际开发教学需求。
## V0–V3
V0 先测年龄/共享策略、边界、错误及未知指令；V1限定模型；V2交互参数、诊断与年龄条；V3实际Chromium模拟切换/等于时限/禁止存储/错误/手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
