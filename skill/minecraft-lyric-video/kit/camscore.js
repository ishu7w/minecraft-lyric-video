const {execFileSync}=require('child_process'),flow=require('./flow.js'),W=120,H=213;
const b=execFileSync('ffmpeg',['-v','error','-pattern_type','glob','-i','prev/*.png','-vf',`scale=${W}:${H}:flags=area,format=gray`,'-f','rawvideo','-'],{maxBuffer:1<<30}),n=b.length/(W*H)|0,o=[];
for(let i=0;i+1<n;i++)o.push(flow(b.subarray(i*W*H,(i+1)*W*H),b.subarray((i+1)*W*H,(i+2)*W*H),W,H));
const g=o.filter(Boolean),q=(k,p)=>{const a=g.map(v=>Math.abs(v[k])*30).sort((x,y)=>x-y);return a[Math.floor((a.length-1)*p)].toFixed(0)};
console.log('per second        normal  fast(10%)   | channel normal   earlier films');
for(const [k,l,c,m] of [['f','movement % width','22-116','10-16'],['z','zoom %          ','8-127','4-5'],['r','lean degrees    ','3-31','1-6'],['p','depth (parallax)','15-61','8-12']])console.log(l,' ',q(k,.5).padStart(4),'  ',q(k,.9).padStart(4),'        |',c.padEnd(12),m);
let s='';for(let i=0;i<o.length;i+=15){const c=o.slice(i,i+15).filter(Boolean);s+=(i/30).toFixed(1)+':'+(c.reduce((a,v)=>a+v.f*30,0)/Math.max(1,c.length)).toFixed(0)+'  '}console.log('movement each half second ',s);
