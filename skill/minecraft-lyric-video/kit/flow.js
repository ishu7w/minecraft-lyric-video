// frame-to-frame camera motion. in: gray pictures W x H. out per pair: move x,y (% of width), zoom %, roll deg, total flow (% of width), parallax = flow left after move+zoom+roll, cut = match error
function flowPair(A,B,W,H){const P=12,R=11,pts=[];
 for(let cy=R+P/2;cy<=H-R-P/2;cy+=9)for(let cx=R+P/2;cx<=W-R-P/2;cx+=9){
  const x0=cx-P/2|0,y0=cy-P/2|0;let m=0,v=0;for(let j=0;j<P;j++)for(let i=0;i<P;i++)m+=A[(y0+j)*W+x0+i];m/=P*P;for(let j=0;j<P;j++)for(let i=0;i<P;i++)v+=(A[(y0+j)*W+x0+i]-m)**2;v/=P*P;if(v<60)continue;
  const S=2*R+1,E=new Float32Array(S*S);let be=1e18,bx=0,by=0;
  for(let dy=-R;dy<=R;dy++)for(let dx=-R;dx<=R;dx++){let e=0;for(let j=0;j<P;j++){let p=(y0+j)*W+x0,q=(y0+dy+j)*W+x0+dx;for(let i=0;i<P;i++){const d=A[p+i]-B[q+i];e+=d*d}}E[(dy+R)*S+dx+R]=e;e+=.02*v*(dx*dx+dy*dy)/9;if(e<be){be=e;bx=dx;by=dy}}
  const g=(a,b)=>E[(b+R)*S+a+R];let fx=bx,fy=by;if(Math.abs(bx)<R&&Math.abs(by)<R){const e0=g(bx,by),l=g(bx-1,by),r=g(bx+1,by),u=g(bx,by-1),d=g(bx,by+1);if(l+r-2*e0>0)fx+=Math.max(-.5,Math.min(.5,(l-r)/2/(l+r-2*e0)));if(u+d-2*e0>0)fy+=Math.max(-.5,Math.min(.5,(u-d)/2/(u+d-2*e0)))}
  const err=g(bx,by)/(P*P)/v;pts.push([cx-W/2,cy-H/2,fx,fy,err])}
 if(pts.length<8)return null;const good=pts.filter(p=>p[4]<.35);const cut=1-good.length/pts.length;if(good.length<8)return{x:0,y:0,z:0,r:0,f:0,p:0,cut,n:good.length};
 let w=good.map(()=>1),q=[0,0,0,0];for(let it=0;it<12;it++){let sw=0,mx=0,my=0,mu=0,mv=0;good.forEach((p,i)=>{sw+=w[i];mx+=w[i]*p[0];my+=w[i]*p[1];mu+=w[i]*p[2];mv+=w[i]*p[3]});mx/=sw;my/=sw;mu/=sw;mv/=sw;let a=0,b=0,c=0;good.forEach((p,i)=>{const X=p[0]-mx,Y=p[1]-my,U=p[2]-mu,Q=p[3]-mv;a+=w[i]*(X*U+Y*Q);b+=w[i]*(X*Q-Y*U);c+=w[i]*(X*X+Y*Y)});const s=a/c,r=b/c;q=[mu-s*mx+r*my,mv-s*my-r*mx,s,r];w=good.map(p=>{const e=Math.hypot(p[2]-(q[0]+q[2]*p[0]-q[3]*p[1]),p[3]-(q[1]+q[2]*p[1]+q[3]*p[0]));return 1/(1+(e/.6)**2)})}
 const e=good.map(p=>Math.hypot(p[2]-(q[0]+q[2]*p[0]-q[3]*p[1]),p[3]-(q[1]+q[2]*p[1]+q[3]*p[0]))),fl=good.map(p=>Math.hypot(p[2],p[3]));const av=a=>a.reduce((x,y)=>x+y,0)/a.length;
 return{x:q[0]/W*100,y:q[1]/W*100,z:q[2]*100,r:q[3]*57.3,f:av(fl)/W*100,p:av(e)/W*100,cut,n:good.length}}
if(typeof module!=='undefined')module.exports=flowPair;
