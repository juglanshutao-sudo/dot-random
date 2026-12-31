# 网格填洞与焦点顺序台 P617 v0.1.0
 真实需求：CSS grid dense填补跨度不同的旧空洞，从而可能让视觉顺序与DOM/键盘顺序不同。核实：[MDN grid-auto-flow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-flow)；[MDN auto-placement](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Auto-placement)；[MDN grid accessibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Accessibility)。打开 index.html 离线。
 固定宽220px、3/4列、42px行高、gap6，三合成六元素跨度序列，原生 grid-auto-flow row 或 row dense，完全自动放置无显式线、order、tabindex。实际按钮rect转行列位置、按y/x排序的视觉序列、真实DOM序列、焦点activeElement提示。真实Tab路径应遵循普通DOM，不能用dense视觉排序代替语义顺序；未检测辅助技术树/跨平台键盘，不作完整无障碍保证。控件重建清旧焦点显示和真实矩形。与P123显式跨度检查、P297 auto-fit/fill伸缩不同，此项专攻自动回填及原生Tab顺序。
 V0先写跨度空洞参考及域Node测试缺模块失败；V1自动放置参考模型通过；V2两宽24真实native placement状态，逐6按钮行列与参考占用相符，24真实Tab序列每6焦点DOM顺序；实际截图、无横溢出与控件更新；V3独立Python按已放置的区间重新求第一个可合法放置位置与视觉序列、全部键盘路径，量化视觉重排。作者测试非独评。
 复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
