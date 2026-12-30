# P332 公式搬位图
限定同页A1词法变换：相对/绝对/混合轴，范围端点、数字科学记法、字符串双引号逃逸、少量常见函数。非通用公式解析或执行，无法保证语法合法；工作表/外链/R1C1/整行列等拒绝，越界端点用#REF!预览而非声称完整Excel错误表达式。边界16,384列、1,048,576行。
## 需求和核实参照
- [Microsoft relative absolute mixed references](https://support.microsoft.com/en-us/excel/switch-between-relative-and-absolute-references)：实际复制公式需求。
- [Microsoft specifications and limits](https://support.microsoft.com/en-us/excel/excel-specifications-and-limits)：边界。
- [Microsoft #REF error](https://support.microsoft.com/en-us/excel/how-to-correct-a-ref-error)：无效引用语义。
## V0–V3
V0红测、V1限定词法识别与位移、V2逐引用映射，V3 Chromium真实混合引用、字符串、越界与长输出双宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
