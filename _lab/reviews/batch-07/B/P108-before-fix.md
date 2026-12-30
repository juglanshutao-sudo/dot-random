# P108冻结前漏检（历史，不计终验）
旧model.js 使用整个属性开头是否为片段url屏蔽外部引用判断，导致有效SVG惯用过滤式 `filter="url(#local) url(https://example.com/remote.svg#f)"` 遗漏external-ref。单个外部链接能检测，但混合列表漏报。已经告作者与根，按逐个url()检测改法，等待新冻结。
