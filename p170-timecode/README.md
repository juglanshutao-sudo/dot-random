# P170 帧号节拍尺
有限时间码标签/0基帧数双向换算。实际速率30000/1001与60000/1001，名义30/60。DF（HH:MM:SS;FF）每个非十分钟整分跳过起始2/4个编号，不丢真实帧；NDF（冒号）所有编号。严格00–23h/00–59min/sec、帧号0–nominal−1，拒绝无效跳号及24h标签范围外帧。DF总帧标签日2589408/5178816；NDF2592000/5184000。解码按名义标签减去跳过数，编码独立以10分钟块与分钟开始索引二分反推。实际经过时间=索引×1001/(nominal×1000)秒，浮点显示6小数，非精确整数钟时间。59.94采用60标签文本方式，不解码SMPTE位域/field bit、媒体文件、时间码偏移、可变帧率或音频。
## 需求及核实依据
- [SMPTE ST12-1:2014](https://pub.smpte.org/doc/st12-1/20140220-pub/st0012-1-2014.pdf#page=9) 时码日及drop/non-drop计数。
- [FFmpeg timecode.c](https://ffmpeg.org/doxygen/trunk/timecode_8c_source.html) 30/60名义fps跳号规则及文本/位域区别。
- [Adobe After Effects footage interpretation](https://helpx.adobe.com/after-effects/desktop/work-with-footage-items/import-and-interpret-footage-items/importing-interpreting-footage-items.html) 用户选择DF/NDF且处理实际29.97与名义速率的剪辑需求。
## V0–V3
V0 测试先行分钟/十分钟、无效标签、全时码日每分钟首尾倒数、实际秒数；V1精确整数转换；V2邻帧和另一模式对照；V3真实Chromium 29.97/59.94/NDF、跳号错误、1440/320与离线。作者自测。
复现 node build.cjs; node --test model.test.cjs; CHROME_BIN=/path/to/chromium python browser_test.py
