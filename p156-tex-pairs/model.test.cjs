const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('paired left/right invisible and differing delim valid',()=>{let r=M.audit(String.raw`\[ \left[ x \right) + \left. \frac{a}{b} \right| \]`);a.equal(r.issues.length,0);a.equal(r.counts.sized,2)});
t('comments and escape',()=>{let r=M.audit('\\frac{a}{b} \\% % \\left( }\n(c)');a.equal(r.issues.length,0);a.equal(r.counts.brace,2);a.equal(r.counts.literal,1)});
t('unclosed/mismatched structural',()=>{let r=M.audit(String.raw`\begin{align}\left( a \end{equation}`);a.ok(r.issues.some(x=>x.code==='mismatch'));a.ok(r.issues.some(x=>x.code==='unclosed'));});
t('literal interval advisory, not structural error',()=>{let r=M.audit('[0,1)');a.equal(r.issues.some(x=>x.severity==='error'),false);a.ok(r.issues.some(x=>x.code==='literal-mismatch'))});
t('verbatim and alignment cross checks',()=>{let r=M.audit(String.raw`\begin{align}\left(a & b\right)\end{align}`);a.ok(r.issues.some(x=>x.code==='alignment-boundary'));a.equal(M.audit(String.raw`\verb|{|`).stopped,true)});
