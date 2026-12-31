# 百分比间隙诊断台 P697 v0.1.0
真实需求：Grid与Flex在未指定高度时的百分比row-gap可能表现不同，导致卡片布局溢出或间隙消失。核实 [MDN gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap)、[MDN row-gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)、[MDN Defining CSS gaps](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Gaps/Defining_gaps)。打开index.html离线使用。
固定三项，item高度20/32/40、容器auto/160/200、row-gap0/10/25%，真实Grid与列Flex同时绘制并测rect。无padding、border、margin、分布对齐或其他尺寸建议；不声称完整布局算法。Grid auto时根据三项高度定容器，再用百分比解析实际间隙；Flex auto时本例间隙为0。不同固定容器高度可测试正常解析与溢出。不复用其他gap可视化，本项专门针对百分比循环定义。
V0模型缺失真实失败；V1 Node通过；V2原生108布局状态，1440/320实际交互截图无溢出；V3独立Python对容器高度、两间隙与末项底边复核，24状态末项超容器。复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
