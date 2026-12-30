const Model=(()=>{
const locales=['en-US','de-DE','zh-CN','ja-JP'];
// Hand-labelled original sentences. Spaces/newline belong to preceding part.
const cases=[
{locale:'en-US',label:'缩写',parts:['Dr. Lin packed the lens. ','She left before noon.']},
{locale:'en-US',label:'小数',parts:['The tray weighs 2.75 grams. ','Record the reading.']},
{locale:'en-US',label:'引号',parts:['He asked, “Ready?” ','We nodded.']},
{locale:'en-US',label:'首字母',parts:['A. B. Cole drew the map. ','The ink dried.']},
{locale:'en-US',label:'无结尾符',parts:['Rain stopped. ','A blue box remains']},
{locale:'en-US',label:'段落与emoji',parts:['🌟 The lamp glows.\n','A kite rises! ','One more?']},
{locale:'de-DE',label:'缩写',parts:['Prof. Kern prüft den Sensor. ','Dann notiert er die Werte.']},
{locale:'de-DE',label:'小数逗号',parts:['Die Schale wiegt 3,5 Gramm. ','Sie ist leer.']},
{locale:'de-DE',label:'引号',parts:['Sie fragte: „Fertig?“ ','Wir nickten.']},
{locale:'de-DE',label:'多符号',parts:['Wirklich?! ','Das Licht ist grün.']},
{locale:'de-DE',label:'段落',parts:['Der Wind dreht.\n','Ein Blatt fällt.']},
{locale:'de-DE',label:'小句内缩写',parts:['Wir sammeln z. B. blaue Steine. ','Das Glas bleibt offen.']},
{locale:'zh-CN',label:'全角标点',parts:['纸船转了一圈。','水面平静下来。']},
{locale:'zh-CN',label:'引语',parts:['她问：“准备好了吗？”','小组点头。']},
{locale:'zh-CN',label:'小数',parts:['步长设为0.25秒。','再试一次。']},
{locale:'zh-CN',label:'省略号',parts:['云层散开了……','远处出现一束光。']},
{locale:'zh-CN',label:'混合标点',parts:['先打开文件! ','下一步是校验？','结束。']},
{locale:'zh-CN',label:'emoji与换行',parts:['🌿 风停了。\n','叶片仍轻轻摆动']},
{locale:'ja-JP',label:'全角标点',parts:['窓を開けた。','風が入ってきた。']},
{locale:'ja-JP',label:'对话括号',parts:['「準備はいい？」','皆がうなずいた。']},
{locale:'ja-JP',label:'小数',parts:['幅は2.5メートルだ。','次に高さを測る。']},
{locale:'ja-JP',label:'多符号',parts:['本当？！','赤い灯が点いた。']},
{locale:'ja-JP',label:'省略号',parts:['雲が消えた…','山が見える。']},
{locale:'ja-JP',label:'段落',parts:['箱を置いた。\n','中には小さな石がある']}
];
function validate(locale,parts){if(!locales.includes(locale))throw Error('只支持预设四种 locale');if(!Array.isArray(parts)||parts.length<1||parts.length>40||parts.some(s=>typeof s!=='string'||!s.trim()||/[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]/.test(s))||parts.join('').length>6000)throw Error('1–40 非空白有效Unicode片段，总长≤6000 UTF16单元');return parts}
function truth(parts){let off=0;return parts.slice(0,-1).map(s=>off+=s.length)}
function regex(text){return [...text.matchAll(/[.!?。！？…]+[ \t\r\n]*/gu)].map(x=>x.index+x[0].length).filter(x=>x>0&&x<text.length)}
function parts(text,bs){return [0,...bs].map((s,i)=>text.slice(s,bs[i]??text.length))}
function score(t,p){let T=new Set(t),P=new Set(p),tp=[...P].filter(x=>T.has(x)).length,fp=P.size-tp,fn=T.size-tp;return metrics(tp,fp,fn)}
function metrics(tp,fp,fn){return{tp,fp,fn,precision:tp+fp?tp/(tp+fp):null,recall:tp+fn?tp/(tp+fn):null,f1:2*tp+fp+fn?2*tp/(2*tp+fp+fn):null}}
function run(locale,labels){validate(locale,labels);if(!Intl.Segmenter||!Intl.Segmenter.supportedLocalesOf([locale]).length)throw Error('当前运行时不支持指定 Intl.Segmenter locale');let text=labels.join(''),expected=truth(labels),seg=new Intl.Segmenter(locale,{granularity:'sentence'}),nativeParts=[...seg.segment(text)].map(x=>x.segment),native=truth(nativeParts),reg=regex(text);return{locale,resolved:seg.resolvedOptions().locale,text,expected,native,regex:reg,nativeParts,regexParts:parts(text,reg),nativeScore:score(expected,native),regexScore:score(expected,reg)}}
function corpus(){return cases.map((c,i)=>({...run(c.locale,c.parts),labels:c.parts,label:c.label,id:i+1}))}
function aggregate(rows,k){let sums=rows.reduce((a,r)=>[a[0]+r[k].tp,a[1]+r[k].fp,a[2]+r[k].fn],[0,0,0]);return metrics(...sums)}
return {locales,cases,validate,truth,regex,score,metrics,run,corpus,aggregate}})();if(typeof module!=='undefined')module.exports=Model;
