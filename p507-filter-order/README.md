# 滤镜次序色谱 P507 v0.1.0
打开 index.html，无网络。实际照片、UI色块和图像校正用 CSS filter:brightness()/contrast() 串联时，次序与中间范围裁切会改变最终颜色，不可假定线性函数可交换或只在最后clip。这个工具展示真实CSS渲染和两个理论参考模型。
已核实：[Filter Effects Module Level 1 工作草案 Filter Property](https://www.w3.org/TR/filter-effects-1/#FilterProperty)（依序传递、滤镜函数sRGB），同规范 §9.1 primitive 输出范围限幅与 feComponentTransfer；[MDN brightness](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/brightness)；[MDN contrast](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/contrast)。范围：不透明sRGB固定16原创色块（灰阶/饱和/混合色），亮度/对比0–300整数%；通道0..255，B(x)=b*x，C(x)=c*(x-127.5)+127.5，两模型分别逐级clip[0,255] 或只在末尾clip，最终round到8位。UI原生CSS swatch，中/右为实际两顺序，理论RGB文字明确非DOM读像素。真实作者验证直接截取截图中颜色块中心RGB；忽略alpha、边缘AA、广色域、GPU差异及性能，不推断其他引擎。
探索：7亮度×7对比×16色×两顺序×双宽=3136真实过滤色中心样本、1568原始颜色控制样本，98真实截图（两宽各49设置）。独立Python公式对照。逐级裁切模型与该引擎吻合（通道最大误差1级）；只末尾裁切模型最大误差127级，在260/3136样本误差>2级。不是宣称通用浏览器优化方式。下列V3 Decimal复算可能在理论半级取整处与二进制浮点相差1级。
    stage 3136 max 1 MAE of channel-max 0.014 >2 0
    final 3136 max 127 MAE of channel-max 4.2328 >2 260
    Native order outputs differ for 812 of 1568 paired swatches
    98 screenshot cases, source/control pixels and Decimal two-model predictions independently reconstructed PASS

V0 先写顺序/裁切/范围Node单测缺模型失败；V1两个独立数学模型及实测颜色生成实现通过；V2实际两宽每49组截图，首轮全部实际匹配后发现测试脚本 all 变量遮蔽内置函数（保留harness失败），修正并重新跑98组，验证逐级最大误差≤2，源色控制精确、非法输入清旧、窄屏无溢出；V3原始记录无损gzip+解压SHA，独立Decimal标准化公式复算全部像素及统计。作者测试非独评。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。
