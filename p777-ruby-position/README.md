# 注音上下排定位台 P777 v0.1.0

注音、拼音与振假名在排版时可能需要字上/字下或竖排左右控制；P761 测字形竖排而非 ruby 注音位置。

黄色基字与蓝色原生 rt 注音分离着色，读数用实际 DOMRect，非手绘。水平 over 位于上方，under 位于下方；vertical-rl 中比较右/左。仅固定原生 ruby 结构、样本和两个字号。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/CSS/ruby-position
- https://drafts.csswg.org/css-ruby/#ruby-position
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[W3C 国际化 ruby 排版应用指南](https://www.w3.org/International/articles/ruby/styling)与[公开 CSS Ruby 浏览器测试结果](https://w3c.github.io/i18n-tests/results/css-ruby)，解释水平、竖排注音位置及历史互操作问题。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 16 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
