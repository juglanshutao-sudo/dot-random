(function(g){
const h=n=>n?n.h:0,update=n=>(n.h=1+Math.max(h(n.left),h(n.right)),n),balance=n=>h(n.left)-h(n.right),copy=n=>n?{key:n.key,h:n.h,left:copy(n.left),right:copy(n.right)}:null;
class AVL{constructor(){this.root=null}check(k){if(!Number.isInteger(k)||k<-999||k>999)throw Error('键须为−999到999整数')}
values(){let a=[];function visit(n){if(n){visit(n.left);a.push(n.key);visit(n.right)}}visit(this.root);return a}
has(k){this.check(k);let n=this.root;while(n){if(n.key===k)return true;n=k<n.key?n.left:n.right}return false}
rotate(n,type,log){let before=copy(n),next;if(type==='L'){next=n.right;n.right=next.left;next.left=n}else{next=n.left;n.left=next.right;next.right=n}update(n);update(next);log.push({type,pivot:n.key,before,after:copy(next)});return next}
fix(n,log){update(n);let b=balance(n);if(b>1){if(balance(n.left)<0)n.left=this.rotate(n.left,'L',log);return this.rotate(n,'R',log)}if(b< -1){if(balance(n.right)>0)n.right=this.rotate(n.right,'R',log);return this.rotate(n,'L',log)}return n}
add(k){this.check(k);if(this.has(k))return{changed:false,rotations:[]};let log=[];let ins=n=>{if(!n)return{key:k,h:1,left:null,right:null};if(k<n.key)n.left=ins(n.left);else n.right=ins(n.right);return this.fix(n,log)};this.root=ins(this.root);return{changed:true,rotations:log}}
remove(k){this.check(k);if(!this.has(k))return{changed:false,rotations:[]};let log=[];let del=(n,x)=>{if(x<n.key)n.left=del(n.left,x);else if(x>n.key)n.right=del(n.right,x);else{if(!n.left)return n.right;if(!n.right)return n.left;let s=n.right;while(s.left)s=s.left;n.key=s.key;n.right=del(n.right,s.key)}return this.fix(n,log)};this.root=del(this.root,k);return{changed:true,rotations:log}}
}
const api={AVL,h,balance};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
