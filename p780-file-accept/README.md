# 文件选择提示与有效性台 P780 v0.1.0

上传控件的 accept 常被误解为文件类型验证；只用内存合成文件测试。页面完全离线，本地选择仅展示文件名/类型/大小，不上传、不读文件内容。

accept 是选择器提示，不构成文件类型 validity 约束；required 检查是否有文件。没有选择时 FormData 可包含空 File（名字为空），与真实选择不同。本实验以 Playwright 内存夹具直接选择，不评估系统选择器界面或真实服务端安全。

打开 index.html 离线操作。参照：
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file
- https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/accept
- https://html.spec.whatwg.org/multipage/input.html#file-upload-state-(type=file)

V0：旧假设真实失败见 browser_test.py。V1：原生 DOM 或 SVG 实现。V2：实际 Chromium 复核。V3：离线中文 UI、1440/320 截图、窄屏无横向溢出。复现：CHROME_BIN=/path/chromium python browser_test.py。

## 公开需求与参照核验
[开发者公开问题：文件 accept 提示是否等于类型验证](https://stackoverflow.com/questions/181214/file-input-accept-attribute-is-it-useful)。
三条规范/文档均实际 GET 返回 HTTP 200，公共需求页面已由搜索核验。

## 实测记录
Chromium 143.0.7499.0，离线桌面1440px、窄屏320px，共 48 条实际记录，4 条旧假设失败证据。原始 JSON gzip 与 SHA256 位于 evidence。
合成两个内存夹具：Pillow 生成真实1×1 PNG，ASCII 文本 fixture.txt；没有本地用户文件的访问或内容读入。测试 set_input_files 而非系统选择器交互，不评价过滤器选择界面。
