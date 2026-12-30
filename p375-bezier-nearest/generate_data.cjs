let fs=require('fs'),M=require('./core.js'),rows=M.data();fs.writeFileSync('evidence/algorithm.json',JSON.stringify(rows,null,2)+'\n');
