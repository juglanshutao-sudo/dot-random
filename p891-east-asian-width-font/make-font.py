from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
from hashlib import sha256
from copy import deepcopy
import json
root=Path(__file__).parent
path='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
sample=['ABC 123','ＡＢＣ１２３','。「」、！？','漢字仮名','Alpha・東京','，．：；％','0123456789','“字”']
for label,features in [('positive',['fwid','pwid']),('control',[])]:
    f=TTFont(path,fontNumber=2)
    version=f['name'].getDebugName(5)
    opt=subset.Options()
    opt.layout_features=features+['ccmp','locl','kern']
    opt.name_IDs=['*'];opt.name_languages=['*'];opt.name_legacy=True
    sub=subset.Subsetter(options=opt); sub.populate(text=''.join(sample));sub.subset(f)
    name='WidthLab '+label.capitalize()
    ps='WidthLab-'+label.capitalize()
    for n in f['name'].names:
        if n.nameID in [1,4,16,18,21]:v=name
        elif n.nameID in [2,17,22]:v='Regular'
        elif n.nameID==6:v=ps
        elif n.nameID==3:v=ps+';Derived sample'
        else:continue
        n.string=v.encode(n.getEncoding())
    if 'CFF ' in f:
        cff=f['CFF '].cff
        cff.fontNames=[ps]
        top=cff.topDictIndex[0]
        top.FamilyName=name
        top.FullName=name
        if hasattr(top,'FontName'):top.FontName=ps
    f.save(root/f'width-{label}.otf')
print(version)
print('source face index 2: Noto Sans CJK SC regular')
for f in root.glob('width-*.otf'):print(f.name,f.stat().st_size,sha256(f.read_bytes()).hexdigest())
