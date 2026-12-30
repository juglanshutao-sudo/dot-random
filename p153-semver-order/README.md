# P153 版本阶梯
严格SemVer 2.0.0版本串解析、两项比较与列表稳定排序。三段数字无前导0；预发布点分ASCII字母数字连字符，纯数字无前导0；构建标识符允许前导0且完全不计优先级。核心和数字预发布按长度再ASCII比较，无JS浮点精度损失；数字预发布低于非数字，非数字ASCII区分大小写，匹配前缀后短列表低。正式高于同核心预发布。列表去首尾空白并跳过空行，两项比较严格原串；每串≤1000字符、200项、100000字符。相同优先级同rank且保留原序，不等于文件内容相同。不接受v、版本范围、松散语法，不解析依赖或判断真实兼容性。
## 公开需求及核实
- [SemVer 2.0.0](https://semver.org/) 官方语法和优先级定义。
- [npm About semantic versioning](https://docs.npmjs.com/about-semantic-versioning/) 软件依赖理解版本更新。
- [Cargo Dependency Resolution](https://doc.rust-lang.org/cargo/reference/resolver.html) 依赖解析利用SemVer兼容性；此作只做优先级，不进行解析器求解。
## V0–V3
V0 先测官方顺序、长数字、构建并列和无效；V1纯字符串精确比较；V2交互排序/比较与TXT导出；V3 Chromium真实比较/排序、排序文件校验/无效/窄屏离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
