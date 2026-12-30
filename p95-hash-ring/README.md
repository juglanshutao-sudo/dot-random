# 哈希环换站
打开 index.html；输入虚拟点数1–32、种子0–2^32−1、键数1–5000，ABC加D或移除B。固定合成键和32位非密码学散列(FNV混合终结)，顺时针第一个≥键位置，碰撞字母/虚拟点编号排序，越尾绕回；每次同样参数可复现。取模使用同一哈希和字母有序节点列表。全键明细，环图只画前200键避免拥挤、全部虚拟点。
真实Node测试25组种子×300键，增D时移动键只能到D，移B时移动键只能来自B，另有独立线性查找oracle、相等/越界/非法参数。非生产实现，不保证平衡、时延或安全。
## 参照
- Karger等原始论文 https://people.csail.mit.edu/karger/Papers/web.pdf ：动态缓存映射。
- Chord https://people.csail.mit.edu/karger/Papers/chord.pdf ：环位置和虚拟节点。
- nginx官方 upstream https://nginx.org/en/docs/http/ngx_http_upstream_module.html ：一致性哈希现实配置用途。本工具非ketama/Chord协议兼容。
## 迭代
V0先写模型测试失败；V1实现环和取模、验证真实迁移；V2双环和全键明细；V3失效状态及双屏真实操作。node build.cjs / node --test test.cjs / CHROME_BIN=... python browser_test.py。作者测试非独审。
