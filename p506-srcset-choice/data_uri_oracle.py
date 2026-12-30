import pathlib,json,urllib.parse,re,collections
d=json.loads((pathlib.Path(__file__).parent/'evidence/data-uri-choices.json').read_text());assert len(d['cases'])==40
stats=collections.Counter()
for z in d['cases']:
 s=urllib.parse.unquote(z['currentSrc']);w,h=map(int,re.search(r'<svg[^>]* width="(\d+)" height="(\d+)"',s).groups());assert w==z['chosen'] and h==w*5/8
 stats[w]+=1
assert stats=={960:40}
print('Initial recorded data-URI observations: 40/40 chosen 960w, raw URI SVG dimensions verified; engine-specific observation, not general behavior.')
