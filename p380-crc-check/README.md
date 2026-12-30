# P380 循环校验课堂
CRC-32/ISO-HDLC standard, width32 poly04C11DB7 reflected EDB88320, init/xorout FFFFFFFF, refin/refout true。仅课堂文本/hex两样本独立校验值，前8字节逐位状态。合法Unicode和hex有效字节≤4096，非安全认证、不构造碰撞、不处理真实文件或网络。
## 核实需求和参考
- [RFC1952](https://www.rfc-editor.org/rfc/rfc1952.html)：真实gzip CRC检查及反射多项式。
- [CRC catalogue](https://reveng.sourceforge.io/crc-catalogue/all.htm)：标准CRC32/ISO-HDLC参数及123456789 check CBF43926。
- [Python zlib](https://docs.python.org/3/library/zlib.html)：CRC32不是密码学哈希/签名，真实独立oracle。
## V0–V3
V0红测，V1bitwise寄存器，V2双样本及状态，V3 Python zlib106组和真实Chrome标准/原创/hex/空、双宽。node build.cjs; node --test model.test.cjs; python oracle.py; CHROME_BIN=/path/to/chromium python browser_test.py。作者自测。
