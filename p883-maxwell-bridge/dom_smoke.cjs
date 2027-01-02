// Event/DOM wiring in a minimal mock DOM; NOT a browser, layout, screenshot or accessibility test.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8'),dom={};
for(const x of html.matchAll(/<(\w+)\b([^<>]*\bid="([^"]+)"[^<>]*)>/g)){
 const [tag,attrs,id]=x.slice(1),value=attrs.match(/\bvalue="([^"]*)"/)?.[1]??'';
 dom[id]={value,textContent:'',innerHTML:'',listeners:{},validity:{valid:true},addEventListener(name,fn){this.listeners[name]=fn}};
}
const ctx=vm.createContext({document:{getElementById(id){if(!dom[id])throw Error('unknown element: '+id);return dom[id]}}});
for(const m of html.matchAll(/<script>([\s\S]*?)<\/script>/g))vm.runInContext(m[1],ctx);
function input(id,v){dom[id].value=v;dom[id].listeners.input()}
assert.match(dom.notice.textContent,/尚未平衡/);dom.balance.onclick();assert.match(dom.notice.textContent,/理想数值零点/);assert.equal(dom.rguess.textContent,'500.00 Ω');assert.equal(dom.lguess.textContent,'250.00 mH');input('freq','1500');assert.match(dom.notice.textContent,/理想数值零点/);input('c4','');assert.match(dom.notice.textContent,/参数无效/);dom.reset.onclick();assert.match(dom.notice.textContent,/尚未平衡/);
for(let [id,p] of Object.entries(dom))assert.ok(!/NaN|Infinity|undefined/.test(p.textContent+p.innerHTML),id+' invalid generated value');
console.log('PASS mocked DOM input/click wiring and generated content; NOT a real browser check');
