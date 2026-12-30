from fractions import Fraction
import gzip,json
rows=json.load(gzip.open('evidence/experiment.json.gz','rt'))
for row in rows:
 a=[Fraction.from_float(float(v)) for v in row['data']]
 n=len(a);mean=sum(a)/n;v=sum((x-mean)**2 for x in a)/n
 assert v==Fraction(int(row['fraction']['num']),int(row['fraction']['den']))
 assert abs(float(v)-row['exact']) <= abs(float(v))*3e-16
print(len(rows),'exact binary64 Fraction variance oracle PASS')
