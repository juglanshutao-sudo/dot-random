const fs=require('node:fs'),path=require('node:path');const root=__dirname;
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const html=read('index.in.html').replace('/*MODEL*/',()=>read('model.js')).replace('/*APP*/',()=>read('app.js'));fs.writeFileSync(path.join(root,'index.html'),html);
