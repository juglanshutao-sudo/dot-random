# P140冻结前重复告警（历史，非终验）
根Point或Feature有bbox时因根common与后续geom/feature common重复，{"type":"Point","coordinates":[0,0],"bbox":[0,0,0,0]}生成2条同路径$的bbox-unchecked。告知作者与根；实现改为仅FeatureCollection根分支单独调用common，其余交由具体验证函数，独立105几何病例回归通过。最终报告另记冻结SHA。
