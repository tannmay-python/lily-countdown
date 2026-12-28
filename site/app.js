const $=i=>document.getElementById(i),A='assets/',DAY=864e5;
const fake=new URLSearchParams(location.search).get('now'),shift=fake?new Date(fake)-Date.now():0,now=()=>new Date(Date.now()+shift);
const start=new Date(2026,11,28),target=new Date(2027,0,27);
const kinds=['pink','blush','white'],lily=i=>A+`lily-${kinds[i%3]}.svg`;
let r='<g id="rim">';for(let i=0;i<8;i++)r+=`<g transform="rotate(${i*45})"><path d="M0-168Q4-196 32-194Q20-184 20-166Z" fill="#e8317f"/><path d="M0-168V-132" stroke="#e8317f" stroke-width="5"/></g>`;
r+='<circle r="168" fill="none" stroke="#e8317f" stroke-width="5"/></g>';for(let i=0;i<60;i++)r+=`<ellipse class="t" cy="-149" rx="4" ry="10" transform="rotate(${i*6})"/>`;$('ring').innerHTML=r+'<circle r="131" fill="#fff9fc"/>';
const ticks=[...document.querySelectorAll('.t')];let shown=-1;
function grid(today){shown=today;$('grid').innerHTML='';NOTES.forEach((n,i)=>{const b=document.createElement('button'),date=new Date(2026,11,28+i),open=i<=today,l=date.toLocaleDateString('en-GB',{day:'numeric',month:'short'});
b.innerHTML=`<img src="${open?lily(i):A+'bud.svg'}" alt=""><span>${l}</span>`;b.className=(open?'open':'')+(i==30?' last':'');b.disabled=!open;b.setAttribute('aria-label',l+(open?', open lily':', still a bud'));b.onclick=()=>$('note').textContent=n;$('grid').append(b)});$('note').textContent=NOTES[Math.max(0,Math.min(today,30))]}
function tick(){const t=now(),left=target-t,today=Math.round((new Date(t.getFullYear(),t.getMonth(),t.getDate())-start)/DAY);if(today!==shown)grid(today);
if(left<=0){$('title').innerHTML=today==30?"It's today, <em>Manya</em>":'The wait is over, <em>Manya</em>';$('sub').textContent="Whatever the email says, I'm so proud of you.";$('d').textContent='♥';$('dl').textContent='';$('hms').hidden=true;$('hms').style.display='none';ticks.forEach(e=>e.setAttribute('fill','#e8317f'));return}
const s=Math.floor(left/1e3),d=Math.floor(s/86400),p=x=>String(x).padStart(2,'0');$('d').textContent=d;$('dl').textContent=d==1?'day to go':'days to go';$('h').textContent=p(Math.floor(s/3600)%24);$('m').textContent=p(Math.floor(s/60)%60);$('s').textContent=p(s%60);ticks.forEach((e,i)=>e.setAttribute('fill',i<s%60?'#ff8fbd':'#ffe0ec'))}
tick();setInterval(tick,1000);
for(let i=0;i<16;i++){const p=new Image;p.src=A+'petal.svg';p.style.cssText=`left:${Math.random()*100}%;width:${14+Math.random()*16}px;animation-duration:${10+Math.random()*12}s;animation-delay:-${Math.random()*20}s`;$('petals').append(p)}
let k=0;function plant(x,y){const f=new Image;f.src=lily(k++);f.className='planted';f.alt='';f.style.left=Math.min(Math.max(x,55),innerWidth-55)+'px';f.style.top=y+'px';document.body.append(f);setTimeout(()=>f.remove(),3500)}
addEventListener('click',e=>{if(!e.target.closest('#grid')&&e.detail)plant(e.pageX,e.pageY)});
document.querySelectorAll('.giraffe').forEach(g=>g.onclick=()=>{g.classList.remove('boop');void g.offsetWidth;g.classList.add('boop')});
