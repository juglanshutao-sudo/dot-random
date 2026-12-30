from pathlib import Path
import json,sys
p=Path(sys.argv[1])
rows=json.loads((p/'evidence/experiment.json').read_text())
assert len(rows)==144
assert len(set((r['seed'],r['type'],len(r['pattern'])) for r in rows))==144
sums={}
for row in rows:
 t=row['text']; pat=row['pattern']; n=len(t); m=len(pat)
 # Python primitive substring finds all overlapping matches, unlike the author's KMP.
 expected=[i for i in range(n-m+1) if t.startswith(pat,i)]
 assert row['naive']['positions']==row['kmp']['positions']==expected
 naive=sum(next((j+1 for j in range(m) if t[i+j]!=pat[j]),m) for i in range(n-m+1))
 # Independent longest-border oracle by enumeration: no recurrence from author.
 prefixes=[max(k for k in range(i+1) if pat[:k]==pat[i+1-k:i+1]) for i in range(m)]
 assert row['kmp']['prefix']==prefixes
 # Count comparisons by walking mathematical border chain; no timing metrics.
 pre=0
 for i in range(1,m):
  j=prefixes[i-1]
  while True:
   pre+=1
   if pat[i]==pat[j] or j==0:break
   j=prefixes[j-1]
 search=0;j=0
 for ch in t:
  while True:
   search+=1
   if ch==pat[j]:
    j+=1
    break
   if j==0:break
   j=prefixes[j-1]
  if j==m:j=prefixes[-1]
 assert row['naive']['search']==naive and row['kmp']['search']==search and row['kmp']['pre']==pre
 a=sums.setdefault(row['type'],[0,0,0,0]);a[0]+=1;a[1]+=naive;a[2]+=search;a[3]+=pre
print('All',len(rows),'rows match overlapping substring oracle, exhaustive border oracle, and exact comparison totals:',sums)
