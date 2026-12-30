# 模板展开刻度台 P442 v0.1.0
打开 index.html，无网络。RFC 6570 为 URI 范围提供可替换模板；实际 API 文档和生成链接时，斜线、百分号、Unicode 与缺失变量处理不同容易误用普通 URL 编码。本台仅展示逐段扩展，不用于发起访问。
参照已核实：[RFC 6570](https://www.rfc-editor.org/rfc/rfc6570.html) §1.2、§2.1、§2.3、§3.2.1–4；[RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html) §2 reserved/unreserved/百分号；[RFC 3629](https://www.rfc-editor.org/rfc/rfc3629.html) UTF8 编码约束。明确的 Level1/2 子集，不声称完整 RFC 实现：单变量 {x}/{+x}/{#x}，ASCII键1–40字母数字下划线，变量对象≤32个键，有效Unicode字符串≤500 UTF16单元或 null；模板ASCII字面量允许URI ASCII字符子集（无单引号）+合法%HH，限2048 ASCII字符、64表达式，展开≤100000字符。高阶多变量、数组、修饰符、非ASCII字面量、带点或编码键清晰拒绝。参数不作Unicode规范化（实际应用需自行决策），保留已有百分号三元组原大小写；简单扩展再次编码百分号，保留/片段扩展仅允许合法%HH保持。空值（已定义）片段保留#，未定义/ null 不追加。所有输出 textContent，非可点击链接，不访问URI或验证其合法结构。
V0 三组Node测试先失败（缺模型），V1实现精确字符与边界行为通过测试；V2 Chromium 2宽×3扩展类型×10值实测，并用独立 urllib 编码比较60结果、UI非法模板和修改清旧/长文本；V3独立读取30保存样例再复算。作者自测非独评。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
