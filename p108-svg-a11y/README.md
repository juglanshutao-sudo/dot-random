# P108 矢量语义校验台
本地SVG结构审计，输入只经有限XML文本扫描器转成普通JS数据树，绝不将用户SVG插入DOM或交给渲染器，不访问链接。支持一个标准xmlns的svg根、无前缀普通元素、引用包围属性、限定实体、注释及可选XML声明；拒绝DTD/CDATA/其他处理指令/复杂前缀元素/不配对标签/重复属性，≤120000字符/2000节点/64层。扫描器不是完整命名空间或完整XML规范验证器。
检查同文档id空值/重复，aria-labelledby、aria-describedby、href与xlink:href的#片段引用是否唯一存在，有限根/显式img/graphics-symbol/graphics-document命名候选（引用元素直接递归文本、aria-label、直接title），根直接desc，aria-hidden与角色组合提示。不会计算完整Accessible Name、shadow树、CSS样式或描述语义，非完整WCAG检测。脚本/foreignObject/动画/style/event属性及常见外部href/url仅作活动内容提示，不保证安全扫描完全。JSON导出仅结果。
## 需求与三依据
- [W3C WAI ACT explicit SVG roles nonempty accessible name](https://www.w3.org/WAI/standards-guidelines/act/rules/7d6734/) 语义SVG名称要求。
- [SVG2 title/desc](https://www.w3.org/TR/SVG/single-page.html) 描述元素映射及ID引用。
- [W3C Accessible Name and Description Computation](https://www.w3.org/TR/accname/) 名称计算与ID指向逻辑远多于本检查子集。
## V0–V3
V0测试先行（命名/重复/缺失/实体/恶意但不执行/非法XML）；V1有限文本扫描与结构规则；V2纯文本提示与JSON；V3 Chromium实际脚本/外部引用无执行无请求、错误/导出/窄屏测试，作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
