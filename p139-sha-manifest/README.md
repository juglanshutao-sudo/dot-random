# P139 文件指纹账
用户主动选择本地文件，WebCrypto SHA‑256摘要原始字节；浏览器file://支持则可直接离线（实测Chromium），若无SubtleCrypto明确拒绝。最多50文件及合计50MiB；不存储、不上传、不读取任何未选择文件，清单只能按所选基名匹配，不访问路径。manifest为64位十六进制+空格+空格或*+基名（GNU有限untagged语法），支持CRLF/LF/大小写SHA，拒绝空清单/重复/路径/控制符/首尾空白/超限及GNU转义名。不对文本做换行转换；text flag同按原始字节比较，因此其他平台文字模式清单可能不匹配。导出binary * 标记。比较匹配/不匹配/缺失/额外，生成及重新选择时清除过期状态，异步计算过期结果不提交。只验证相对已知清单的摘要，不保证真实性、来源、安全，不猜解密码或破解。
## 公开需求及核实
- [NIST FIPS180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final) SHA256标准摘要算法。
- [MDN SubtleCrypto.digest](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest) 浏览器ArrayBuffer和非流式digest。
- [GNU Coreutils SHA2 utilities](https://gnu.org/software/coreutils/manual/coreutils.pdf#page=58) 生成与核对摘要清单的常见工作流及untagged格式。
## V0–V3
V0 先测known vector/二进制/清单语法/比较；V1WebCrypto摘要及严格清单；V2本地选取/合成样例、生成与比较、异步失效和导出；V3 Chromium实际输入合成二进制文件，和Python hashlib独立比对，实际缺失/额外/不匹配/导出及手机离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
