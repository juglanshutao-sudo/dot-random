const fs=require('node:fs'); const path=require('node:path');const get=p=>fs.readFileSync(path.join(__dirname,p),'utf8');
fs.writeFileSync(path.join(__dirname,'index.html'),get('template.html').replace('/*MODEL*/',()=>get('model.cjs')).replace('/*APP*/',()=>get('app.js')));
