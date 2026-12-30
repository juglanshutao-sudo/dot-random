const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('levels and parents',()=>{let r=M.audit('# Root\n### Child\n## Next\n### Leaf');a.equal(r.headings[1].parentLine,1);a.equal(r.headings[3].parentLine,3);a.equal(r.issues.filter(x=>x.code==='jump').length,1)});
t('fenced code ignored and closing sequence',()=>{let r=M.audit('# Top ##\n```js\n# inside\n```\n## End#');a.deepEqual(r.headings.map(x=>x.title),['Top','End#'])});
t('duplicate and empty',()=>{let r=M.audit('# A\n## A\n##');a.ok(r.issues.some(x=>x.code==='duplicate'));a.ok(r.issues.some(x=>x.code==='empty'))});
t('first non-h1 and no false promotion on close',()=>{let r=M.audit('## X\n#### Y\n## Z');a.equal(r.issues.filter(x=>x.code==='jump').length,2)});
t('html comments, setext and fence',()=>{let r=M.audit('# Top\n<!--\n# hidden\n-->\ntext\n---\n~~~\n# code');a.equal(r.headings.length,1);a.ok(r.issues.some(x=>x.code==='unclosed-fence'));a.ok(r.issues.some(x=>x.code==='possible-setext'))});
