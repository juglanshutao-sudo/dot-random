# P27 v0.1.1 独立复验：PASS
新入口 SHA256 `3c97accc414ed2d3bf5f4c593202ba7af129bad433041bf92df9ca8b1b7beae5`
模型 SHA256 不变 `1594fcc6f04d598a1bc4eb183af5c20cbced8918240b96d93c3edb4a61e55342`。
审核人 games，非作者。保留原评 P27.md 的缺陷链。

隔离临时副本 node --test model.test.cjs 5/5 PASS；python browser_test.py Chromium 实测 PASS，160对配对结果原样复现：成功144、不可达16、无效0、27/69/32；实际JSON与窄屏通过，无页面错误。

另独立浏览器复验：
1. 清空 seed 后点击 experiment，exportExperiment.disabled=true；恢复42。
2. 清空 count 同样禁导出；恢复160。
3. 明确 seed=0,count=1，运行后实际下载JSON：seed为0、rows长度1。
4. seed=1.5，运行拒绝且禁导出。
全部通过。原空值导致静默0问题已纠正；没有源码改动。
