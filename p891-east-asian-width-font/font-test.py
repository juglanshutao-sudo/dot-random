"""Independent shaping using Pillow/RAQM (HarfBuzz), no browser measurement reuse."""
import json
from pathlib import Path
from PIL import ImageFont,features
from fontTools.ttLib import TTFont
root=Path(__file__).parent
assert (root/'width-positive.otf').is_file(), 'Missing real positive font asset'
assert (root/'width-control.otf').is_file(), 'Missing no-feature control asset'
assert features.check('raqm')
samples=['ABC 123','ＡＢＣ１２３','。「」、！？','漢字仮名','Alpha・東京','，．：；％','0123456789','“字”']
res={}
for label,file in [('positive','width-positive.otf'),('control','width-control.otf')]:
    f=TTFont(root/file); tags={r.FeatureTag for r in f['GSUB'].table.FeatureList.FeatureRecord} if 'GSUB' in f else set()
    assert ({'fwid','pwid'}<=tags) == (label=='positive'),(label,tags)
    assert all(ord(c) in f.getBestCmap() for s in samples for c in s)
    assert not any('Noto Sans CJK SC' in (n.toUnicode()) for n in f['name'].names if n.nameID in (1,4,6,16))
    font=ImageFont.truetype(str(root/file),64,layout_engine=ImageFont.Layout.RAQM)
    res[label]={s:{'normal':font.getlength(s,language='zh'),'full-width':font.getlength(s,features=['fwid'],language='zh'),'proportional-width':font.getlength(s,features=['pwid'],language='zh')} for s in samples}
for s, widths in res['control'].items(): assert len(set(widths.values()))==1, (s,widths)
assert res['positive']['ABC 123']['full-width']==448.0
assert res['positive']['ABC 123']['normal']<448.0
assert res['positive']['ＡＢＣ１２３']['proportional-width']<384.0
assert len(set(res['positive']['漢字仮名'].values()))==1
(root/'oracle.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print('real feature tables, coverage, 48 independent RAQM measurements and control invariance passed')
