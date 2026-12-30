# P89 冻结前发现：需修复（历史，不计终验）
旧模型先对每个反斜杠独立负向断言，合法 RFC TEXT `SUMMARY:folder\\\\x`（两个斜杠代表一个字面斜杠，后接 x）被误拒；复现用带有效 UID/DTSTAMP/DTSTART 的 VCALENDAR/VEVENT。于冻结前已告作者与根。修法逐个消费转义对，避免将已消费的第二个反斜杠重复检查；作者完成 v0.1.1 后另见 P89.md。
