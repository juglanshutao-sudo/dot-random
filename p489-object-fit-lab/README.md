# 图像适配裁切台 P489 v0.1.0
打开 index.html，无网络。实际 UI 卡片/封面/头像图片需在内容盒中缩放、留白、裁切或移动视觉焦点；CSS object-fit 与 object-position 定义了替换元素的绘制内容而非直接重设元素盒。本工具同屏原始图与实际显示，以原创四色块可测裁切。
已核实：[CSS Images Module Level 3 候选推荐草案 object-fit](https://www.w3.org/TR/css-images-3/#the-object-fit)；[MDN object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)；[MDN object-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)；[MDN preserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)。范围：固有160×100原创四色等分SVG，preserveAspectRatio=none；IMG内容盒无padding/border/margin，宽80–240/高60–220整数，object-position百分比两轴0–100整数。contain/cover保比选较小/较大缩放；fill独立两轴缩放；none固有尺寸；scale-down为none与contain较小尺寸。内容偏移=(元素内容宽−对象宽)×百分比，负数表示裁切；理论色块与盒相交。UI真实元素rect加理论内容几何，不声称DOM直接测量被画内容；实际原生截图像素独立验证。
V0 尺寸/位置/边界Node单测缺模型失败；V1参考公式通过；V2首次 screenshot 边界发现实际80×60 CSS rect位于半像素y导致位图80×61（保留失败），修正测试harness允许截图栅格多1像素并按真实位图宽扫描色块，容差2px、忽略抗锯齿纯色边缘。2宽×4盒×5适配×4位置=160原生IMG实际元素截图，640色块交集真实RGB边界（可见≥3px时比较，完全不可见必须无像素），实测源/目标尺寸、非法修改清旧、双宽完整截图和无页面溢出。V3读取80组保存原始实际像素边界与布局并独立Python重新计算320个区域。作者测试非独评。不可泛化至其他图像内在比例行为、视频、非百分比位置或各引擎。
复现：node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/chromium python browser_test.py; python oracle.py。

发布复验记录：首次全批同时进行独立评审时，元素截图因等待稳定状态 30 秒超时。只延长实际截图测试等待上限至90秒，保留原始失败日志、全部160个截图配置和640个像素区域断言，随后单独复跑；作品入口与功能不变。
