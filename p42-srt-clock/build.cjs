const fs=require('fs');const template=fs.readFileSync('template.html','utf8');
fs.writeFileSync('index.html',template.replace('/*MODEL*/',()=>fs.readFileSync('model.js','utf8')).replace('/*APP*/',()=>fs.readFileSync('app.js','utf8')));
