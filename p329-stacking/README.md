# P329 层叠隔舱
限定同根A、B、嵌套C，位置重叠且只比较命中C/B的整数上下文，A auto无上下文、其他创建条件不存在。父A透明pointer-events none，C auto指针命中允许；后出现B在同层相等时胜。真实隔离iframe elementFromPoint对照，不泛化任意CSS。
## 需求和核实来源
- [MDN Stacking context](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context)：子高z-index无法穿透父层是实际布局问题。
- [CSS2 visual formatting](https://www.w3.org/TR/CSS2/visuren.html)：整数层级和同层树顺序。
- [MDN elementFromPoint](https://developer.mozilla.org/en-US/docs/Web/API/Document/elementFromPoint)：真实浏览器点命中方法。
## V0–V3
V0红测、V1限定模型、V2嵌套可视化、V3真实浏览器重叠点分支与两宽。node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
