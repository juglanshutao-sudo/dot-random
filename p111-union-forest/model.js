(function(g){
class Forest{constructor(n,weighted=true,compress=true){if(!Number.isInteger(n)||n<1||n>32||typeof weighted!=='boolean'||typeof compress!=='boolean')throw Error('非法参数');this.parent=Array.from({length:n},(_,i)=>i);this.sizes=Array(n).fill(1);this.count=n;this.weighted=weighted;this.compress=compress}
check(i){if(!Number.isInteger(i)||i<0||i>=this.parent.length)throw Error('节点编号无效')}
find(i){this.check(i);let path=[i],changes=[];while(this.parent[i]!==i){i=this.parent[i];path.push(i)}if(this.compress)for(let x of path)if(this.parent[x]!==i){changes.push({node:x,from:this.parent[x],to:i});this.parent[x]=i}return{root:i,path,changes}}
union(a,b){this.check(a);this.check(b);let x=this.find(a),y=this.find(b),i=x.root,j=y.root;if(i===j)return{merged:false,root:i,x,y,link:null};if(this.weighted&&this.sizes[i]<this.sizes[j])[i,j]=[j,i];this.parent[j]=i;this.sizes[i]+=this.sizes[j];this.sizes[j]=0;this.count--;return{merged:true,root:i,x,y,link:{node:j,to:i}}}
depth(i){this.check(i);let d=0;while(i!==this.parent[i]){i=this.parent[i];d++}return d}
snapshot(){return{parent:this.parent.slice(),sizes:this.sizes.slice(),count:this.count,maxDepth:Math.max(...this.parent.map((_,i)=>this.depth(i)))}}
}
const api={Forest};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
