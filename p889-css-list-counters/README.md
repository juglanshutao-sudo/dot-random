# P889 编号次序 · CSS 列表计数器

双击 `index.html` 即可离线操作。原生 <ol> 与 CSS ::marker 在左，独立模型预测的字面量 marker 在右。切换正序、反序、自定义 reset + increment；调整首值、项目数、HTML value 跳号或 CSS 步长。模型限定平坦可见列表，不外推到嵌套或隐藏元素。

## 用途和资料
现实需求是复现内容编辑器、待办清单和文档编号不一致。CSSWG 讨论 [#5477](https://github.com/w3c/csswg-drafts/issues/5477) 与 MDN 文档问题 [#10856](https://github.com/mdn/content/issues/10856) 展示了 HTML ordinal 与 CSS 计数关系的真实开发者困惑。本实验仅做平坦列表，不声称解决相关嵌套规范问题。
- [CSS Lists and Counters Level 3](https://www.w3.org/TR/css-lists-3/)：隐式 list-item、counter-reset/set/increment。
- [WHATWG HTML Rendering](https://html.spec.whatwg.org/multipage/rendering.html#lists)：HTML start/reversed/value 的 presentational hint。
- [MDN Using CSS Counters](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Counter_styles/Using_counters)：开发者示例及 reverse default；左栏实际原生，右栏不伪称 CSSOM 求值。
三者提供规范与开发例子，但通常不并列展示可操作原生 marker、独立整数预测及像素比较，本项目补充该小型诊断场景。

## 验证
- `node model-test.cjs`：6 个固定独立模型用例；V0 红测缺失模型函数，V1 通过。
- `python browser-test.py`（可设置 CHROMIUM_EXECUTABLE 选择真实 Chromium）：测试真实 marker 光栅与字面量参照，5 个场景；移动端320px和桌面截图。
- 当前云端 Chromium 启动受限，原生渲染脚本尚待运行。绝不将模型和静态检查当原生结果。V2 进行了 HTML/JS 静态检查，V3 的真实浏览器、视觉与独立评审门禁仍待完成。

所有图形、文案和实现为本项目原创；无联网运行依赖。
