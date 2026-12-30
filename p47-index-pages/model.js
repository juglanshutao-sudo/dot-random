(function(g){'use strict';
function key(k){if(!Number.isSafeInteger(k)||k<-9999||k>9999)throw Error('键为 -9999 到 9999 的整数');return k}
function parseKeys(s){if(!s.trim())return [];return s.trim().split(/[\s,，;；]+/).map(t=>{if(!/^-?\d+$/.test(t))throw Error('存在非法整数：'+t);return key(Number(t))})}
class BPlus {
 constructor(order=4){if(!Number.isInteger(order)||order<3||order>7)throw Error('阶数为 3–7');this.order=order;this.counter=0;this.root=this.node(true);this.size=0}
 node(leaf){return {id:++this.counter,leaf,keys:[],children:[],next:null}}
 min(n){while(!n.leaf)n=n.children[0];return n.keys[0]}
 separators(n){if(!n.leaf)n.keys=n.children.slice(1).map(c=>this.min(c))}
 locate(n,k){let i=0;while(i<n.keys.length&&k>=n.keys[i])i++;return i}
 search(k){key(k);let n=this.root,path=[n.id],comp=0;while(!n.leaf){let i=0;while(i<n.keys.length){comp++;if(k<n.keys[i])break;i++}n=n.children[i];path.push(n.id)}let found=false;for(let x of n.keys){comp++;if(x===k){found=true;break}if(x>k)break}return {found,path,comparisons:comp,leaf:n.id}}
 insert(k){key(k);let search=this.search(k),events=[];if(search.found)return {inserted:false,path:search.path,events:['重复键：不改变树']};if(this.size>=500)throw Error('模型上限 500 个唯一键');const cap=this.order-1,self=this;
 function rec(n){if(n.leaf){n.keys.push(k);n.keys.sort((a,b)=>a-b);events.push('写入叶页 #'+n.id+' : '+k);if(n.keys.length<=cap)return null;let r=self.node(true),i=Math.ceil(n.keys.length/2);r.keys=n.keys.splice(i);r.next=n.next;n.next=r;events.push('叶页 #'+n.id+' 分裂为 #'+n.id+'、#'+r.id+'；复制右页最小键 '+r.keys[0]);return r}
 let i=self.locate(n,k),r=rec(n.children[i]);if(r){n.children.splice(i+1,0,r);events.push('内部页 #'+n.id+' 插入新子页 #'+r.id)}self.separators(n);if(n.children.length<=self.order)return null;let right=self.node(false),cut=Math.ceil(n.children.length/2);right.children=n.children.splice(cut);self.separators(n);self.separators(right);events.push('内部页 #'+n.id+' 分裂；新页 #'+right.id+'，上移分隔键 '+self.min(right));return right}
 let r=rec(this.root);if(r){let nr=this.node(false);nr.children=[this.root,r];this.separators(nr);this.root=nr;events.push('新根页 #'+nr.id+'，高度 +1')}this.size++;return {inserted:true,path:this.search(k).path,events}}
 range(a,b){key(a);key(b);if(a>b)throw Error('区间下界不能超过上界');let n=this.root,path=[n.id],walk=[],keys=[];while(!n.leaf){n=n.children[this.locate(n,a)];path.push(n.id)}while(n){walk.push(n.id);for(let k of n.keys){if(k>b)return {keys,path,walk};if(k>=a)keys.push(k)}n=n.next}return {keys,path,walk}}
 audit(){let errs=[],leaves=[],depths=new Set,seen=new Set;const max=this.order-1,all=[];let total=0;
 function rec(n,d,isRoot,order){if(seen.has(n.id)){errs.push('循环或重复子页');return}seen.add(n.id);if(n.keys.some((x,i)=>i>0&&x<=n.keys[i-1]))errs.push('页内排序失败');if(n.keys.length>max)errs.push('页超容量');
 if(n.leaf){if(!isRoot&&n.keys.length<Math.ceil(max/2))errs.push('叶页低于最小占用');if(n.children.length)errs.push('叶页含子页');leaves.push(n);depths.add(d);all.push(...n.keys);total+=n.keys.length;return}
 if(n.children.length!==n.keys.length+1||n.children.length>(order)||n.children.length<(isRoot?2:Math.ceil(order/2)))errs.push('内部页子指针数异常');
 for(let i=1;i<n.children.length;i++){let x=n.children[i];while(!x.leaf)x=x.children[0];if(n.keys[i-1]!==x.keys[0])errs.push('分隔键不等于右子树最小值')}for(let c of n.children)rec(c,d+1,false,order)}
 rec(this.root,1,true,this.order);if(depths.size!==1)errs.push('叶深不一致');if(total!==this.size)errs.push('计数不一致');if(all.some((x,i)=>i>0&&x<=all[i-1]))errs.push('全局排序失败');if(leaves.some((x,i)=>x.next!==(leaves[i+1]||null)))errs.push('叶链不一致');
 return {valid:errs.length===0,errors:errs,count:total,height:Math.max(...depths),pages:seen.size,leafPages:leaves.length,leafIds:leaves.map(x=>x.id)}}
}
const M={BPlus,parseKeys};if(typeof module==='object')module.exports=M;else g.M=M;
})(globalThis)
