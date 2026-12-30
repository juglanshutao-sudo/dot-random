(function(g){
const node=()=>({end:false,children:new Map});
function chars(s,empty=false){if(typeof s!=='string'||(!empty&&!s.length)||[...s].length>24||[...s].some(x=>x.length===1&&x.charCodeAt(0)>=0xd800&&x.charCodeAt(0)<=0xdfff))throw Error('需1–24个Unicode标量（前缀可空）');return[...s]}
class Trie{constructor(){this.root=node();this.size=0}
walk(s,empty=false){let n=this.root,path=[''],p='';for(let c of chars(s,empty)){if(!n.children.has(c))return{node:null,path};n=n.children.get(c);p+=c;path.push(p)}return{node:n,path}}
has(s){return Boolean(this.walk(s).node?.end)}
add(s){let n=this.root;for(let c of chars(s)){if(!n.children.has(c))n.children.set(c,node());n=n.children.get(c)}if(n.end)return false;n.end=true;this.size++;return true}
remove(s){let stack=[],n=this.root;for(let c of chars(s)){if(!n.children.has(c))return false;stack.push([n,c]);n=n.children.get(c)}if(!n.end)return false;n.end=false;this.size--;for(let i=stack.length-1;i>=0;i--){let [p,c]=stack[i],v=p.children.get(c);if(v.end||v.children.size)break;p.children.delete(c)}return true}
prefix(s){let {node:n}=this.walk(s,true),out=[];function visit(x,w){if(x.end)out.push(w);for(let [k,v] of [...x.children].sort((a,b)=>a[0].codePointAt(0)-b[0].codePointAt(0)))visit(v,w+k)}if(n)visit(n,s);return out}
}
const api={Trie};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
