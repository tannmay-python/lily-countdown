const $=i=>document.getElementById(i);
// ?now=2027-01-27T09:00 previews any moment
const fake=new URLSearchParams(location.search).get('now'),shift=fake?new Date(fake)-Date.now():0;
const target=new Date(2027,0,27),after=new Date(2027,0,28),pad=x=>String(x).padStart(2,'0');
let r='<circle r="180" fill="#fef5f8"/><circle r="152" fill="#fffdfc"/><g id="rim"><circle r="180" fill="none" stroke="#dc2f77" stroke-width="5"/>';
for(let i=0;i<8;i++)r+=`<path transform="rotate(${i*45})" d="M-2-180Q2-207 31-205Q19-195 19-179Z" fill="#dc2f77"/>`;
r+='</g>';for(let i=0;i<60;i++)r+=`<ellipse class="t" cy="-164" rx="${i%5?3.4:4.4}" ry="${i%5?7:9.5}" transform="rotate(${i*6})"/>`;
$('ring').innerHTML=r;const ticks=[...document.querySelectorAll('.t')],paint=f=>ticks.forEach((e,i)=>e.setAttribute('fill',f(i)));
let done=false;
function tick(){const now=new Date(Date.now()+shift),left=target-now;
  if(left<=0){if(done&&now<after)return;done=true;const today=now<after;$('title').innerHTML=today?"It's today <em>Manya</em>":'You made it <em>Manya</em>';$('sub').textContent="Whatever the email says, I'm so proud of you.";$('d').textContent='27';$('dl').textContent='January';$('hms').style.display='none';paint(()=>'#f08ab4');return}
  const s=Math.floor(left/1e3),d=Math.floor(s/86400);$('d').textContent=d;$('dl').textContent=d===1?'day to go':'days to go';$('h').textContent=pad(Math.floor(s/3600)%24);$('m').textContent=pad(Math.floor(s/60)%60);$('s').textContent=pad(s%60);paint(i=>i<s%60?'#f08ab4':'#fbdfe9')}
tick();setInterval(tick,1000);
for(let i=0;i<10;i++){const p=new Image;p.alt='';p.src='assets/petal.svg';p.style.cssText=`left:${Math.random()*96}%;width:${14+Math.random()*12}px;animation-duration:${14+Math.random()*12}s;animation-delay:-${Math.random()*24}s`;$('petals').append(p)}
document.querySelectorAll('.giraffe').forEach(g=>g.onclick=()=>{g.classList.remove('hop');void g.offsetWidth;g.classList.add('hop')});
