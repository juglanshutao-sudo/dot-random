# P268 语言协商预演台
有限HTTP Accept-Language与可用标签筛选：基本范围语法，大小写无关、连字符边界前缀匹配，*通配。权重q以整数千分位保存，省略1，0排除。采用自定最具体范围优先，再按q、首部顺序、提供顺序排序；RFC不规定唯一协商算法，未匹配不合格不意味着实际406。空首部模拟未发送，全候选权重1。重复范围/候选、非规则q、扩展*拒绝；形状限制而非完整BCP47注册表或lookup。≤100范围/标签，≤255字符每标签，不访问网站。
## 需求与核实参照
- [RFC9110 Accept-Language](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.5.4)：真实HTTP协商、q与允许不同匹配策略。
- [RFC4647 basic filtering](https://www.rfc-editor.org/rfc/rfc4647.html#section-3.3.1)：语言范围边界匹配。
- [MDN Accept-Language](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Language)：服务器内容协商与用户语言配置实际需求。
## V0–V3
V0五组先写失败测试；V1有限解析与匹配/自定排序；V2候选和范围可视化；V3真实Chrome q0/通配/未发送/非法、250字符合法标签双宽离线。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
