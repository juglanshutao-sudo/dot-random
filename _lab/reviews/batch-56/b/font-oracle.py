# Independent native HarfBuzz C ABI, not author Pillow/RAQM procedure.
import ctypes as C, json, hashlib, pathlib, base64
import os
def find_root():
    if os.environ.get("DOT_RANDOM_ROOT"): return pathlib.Path(os.environ["DOT_RANDOM_ROOT"]).resolve()
    for x in pathlib.Path(__file__).resolve().parents:
        for y in (x,x/'dot-random-batch-56'):
            if y.is_dir() and list(y.glob('p891-*')): return y
    raise RuntimeError("Set DOT_RANDOM_ROOT to source root")
D=find_root()
p=next(D.glob('p891-*'))
H=C.CDLL('libharfbuzz.so.0'); vp=C.c_void_p; u=C.c_uint; i=C.c_int
def bind(n,t,ts):
    f=getattr(H,n);f.restype=t;f.argtypes=ts;return f
class Feature(C.Structure): _fields_=[('tag',u),('value',u),('start',u),('end',u)]
class Position(C.Structure): _fields_=[('xadvance',i),('yadvance',i),('xoffset',i),('yoffset',i),('var',u)]
blob_open=bind('hb_blob_create_from_file',vp,[C.c_char_p]); face_make=bind('hb_face_create',vp,[vp,u]); font_make=bind('hb_font_create',vp,[vp]); ot=bind('hb_ot_font_set_funcs',None,[vp]); scale=bind('hb_font_set_scale',None,[vp,i,i]); buf_make=bind('hb_buffer_create',vp,[])
buf_add=bind('hb_buffer_add_utf8',None,[vp,C.c_char_p,i,u,i]); guess=bind('hb_buffer_guess_segment_properties',None,[vp]); language=bind('hb_language_from_string',vp,[C.c_char_p,i]); setlang=bind('hb_buffer_set_language',None,[vp,vp]); feat=bind('hb_feature_from_string',i,[C.c_char_p,i,C.POINTER(Feature)]); shape=bind('hb_shape',None,[vp,vp,C.POINTER(Feature),u]); pos=bind('hb_buffer_get_glyph_positions',C.POINTER(Position),[vp,C.POINTER(u)])
destroy_buf=bind('hb_buffer_destroy',None,[vp]); destroy_font=bind('hb_font_destroy',None,[vp]); destroy_face=bind('hb_face_destroy',None,[vp]); destroy_blob=bind('hb_blob_destroy',None,[vp])
oracle=json.loads((p/'oracle.json').read_text()); error=0; count=0
for label,rows in oracle.items():
    path=p/f'width-{label}.otf'; b=blob_open(str(path).encode()); face=face_make(b,0); font=font_make(face); ot(font); scale(font,4096,4096)
    measured={}
    for s,expected in rows.items():
        measured[s]={}
        for mode,tag in [('normal',None),('full-width','fwid'),('proportional-width','pwid')]:
            buf=buf_make();raw=s.encode();buf_add(buf,raw,len(raw),0,len(raw));setlang(buf,language(b'zh',-1));guess(buf)
            f=Feature(); n=0
            if tag: assert feat(tag.encode(),-1,C.byref(f));n=1
            shape(font,buf,C.byref(f),n); sz=u(); pp=pos(buf,C.byref(sz)); width=sum(pp[i].xadvance for i in range(sz.value))/64
            err=abs(width-expected[mode]); error=max(error,err)
            assert err<.11,(label,s,mode,width,expected[mode])
            measured[s][mode]=width;count+=1;destroy_buf(buf)
    if label=='control':assert all(len(set(x.values()))==1 for x in measured.values())
    if label=='positive':assert measured['ABC 123']['full-width']>measured['ABC 123']['normal'] and measured['ＡＢＣ１２３']['proportional-width']<measured['ＡＢＣ１２３']['normal']
    print(label,hashlib.sha256(path.read_bytes()).hexdigest())
    destroy_font(font);destroy_face(face);destroy_blob(b)
print(f'{count} raw HarfBuzz positional comparisons; maximum px discrepancy at 64px scale {error}')
print('Font license has OFL terms?', 'SIL OPEN FONT LICENSE' in (p/'FONT-LICENSE.txt').read_text())
if (p/'index.html').exists(): print('index hash',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
