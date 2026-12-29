// Reproduce unresolved UI/export precision contradiction in model v0.1.1.
// Exit status 2 means defect reproduced; 0 means both cases pass core mathematical expectations.
import {analyze} from '../../../pressure-loop--7d3e--p01/model.mjs';
let failures=0;
for (const [csv,limit,wantNonzero] of [
 ['reference,up,down\n10000000000000000,10000000000000001,10000000000000000\n10000000000000100,10000000000000100,10000000000000100','0.5',true],
 ['reference,up,down\n0,1e-400,0\n1,1,1','0',true]
]){
 const r=analyze(csv,limit,limit);
 const result={max_error_percent:r.maxError.percent,max_gap_percent:r.maxGap.percent,over_error:r.overError,over_gap:r.overGap,imported_first_row:r.rows[0]};
 console.log(JSON.stringify(result));
 if (wantNonzero && (r.maxError.percent===0 || r.maxGap.percent===0) && r.overError===1 && r.overGap===1) failures++;
}
if(failures){console.error('Defect reproduced in',failures,'case(s): nonzero exact difference crosses threshold but float-derived maximum is zero.');process.exitCode=2;}
