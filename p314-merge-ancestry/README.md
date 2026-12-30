# P314 祖先交汇图谱
从合成拓扑父表中计算可达祖先交集，去掉祖先关系中被更近共同祖先支配的结点。支持不相交、多最佳祖先和自身。父先定义避免环。无需账户/联网/真实仓库操作。
## 核实参照/真实需求
- [git merge-base](https://git-scm.com/docs/git-merge-base)：最佳共同祖先、criss-cross和fast-forward判断的真实合并工作需求。
- [git rev-list](https://git-scm.com/docs/git-rev-list/)：提交可达与父图。
- [git commit-tree](https://git-scm.com/docs/git-commit-tree.html)：独立真实Git验证可创建合成父对象。
## V0–V3
V0红测，V1拓扑校验和可达最优集合，V2交互图，V3独立临时真实git merge-base --all 及Chromium实际场景。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
v0.1.1 独评发现合法16字符宽字母在60链图裁边；保留红测，按实际SVG文字bbox扩展viewBox与可滚动最小宽。两宽逐文字回归。
