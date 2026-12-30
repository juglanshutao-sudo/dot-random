# P122 网段位图
本地IPv4 CIDR数学教学。严格4个十进制八位组，无前导零，前缀0–32。32位整数算术（不使用有符号位移）：总地址2^(32-p)，基址=floor(address/size)*size，末地址=base+size−1，掩码=2^32−size。常规≤/30教学模型保留首尾、可用数size−2；/31仅RFC3021点对点条件两端可用，无定向广播；/32单地址路由无独立广播。成员关系是数学区间包含（含边界），不验证实际接口/网络可用或任何地址真实可路由，/0等特殊范围只是算术。全程不探测、不扫描、不联网、不解析主机。
## 需求及参照
- [RFC4632](https://www.rfc-editor.org/rfc/rfc4632.html) CIDR32位前缀和地址数量。
- [RFC3021](https://www.rfc-editor.org/rfc/rfc3021.html) /31点对点特殊语义。
- [RFC5737](https://www.rfc-editor.org/info/rfc5737/) 使用TEST-NET示例地址，不引用实际主机。
## V0–V3
V0 先测常规、31/32、/0、语法和成员；V1精确整数模型；V2位图/成员检查和边界说明；V3真实Chromium并与Python ipaddress独立核对、异常/窄屏/离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
