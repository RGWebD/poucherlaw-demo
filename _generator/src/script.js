(()=>{const d=document,RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
d.documentElement.classList.add('js');
/* live status: America/New_York. Mon–Thu 9–5; closed Fri, Sat, Sun */
const H={1:[540,1020],2:[540,1020],3:[540,1020],4:[540,1020]},DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],fm=m=>{const h=Math.floor(m/60),mm=m%60;return (h%12||12)+(mm?':'+String(mm).padStart(2,'0'):'')+(h<12?' AM':' PM')};
function etNow(){const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date()).map(x=>[x.type,x.value]));return{day:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),min:(+p.hour%24)*60+ +p.minute}}
function status(){const n=etNow(),h=H[n.day];let st,t;
 if(h&&n.min>=h[0]&&n.min<h[1]){st='open';t='Office open now · until '+fm(h[1])+' ET'}
 else if(h&&n.min<h[0]){st='closed';t='Office closed · opens today at '+fm(h[0])+' ET'}
 else{let k=1;while(!H[(n.day+k)%7])k++;const nd=(n.day+k)%7;st='closed';t=(n.day===5?'Closed Fridays':'Office closed')+' · opens '+(k===1?'tomorrow':DN[nd])+' at '+fm(H[nd][0])+' ET'}
 $$('[data-status]').forEach(s=>{s.classList.remove('open','closed');s.classList.add(st);s.querySelector('span').textContent=t});
 $$('.hours tr,.week li').forEach(r=>r.classList.toggle('today',+r.dataset.d===n.day));
 $$('.hchart').forEach(c=>{$$('.col',c).forEach(col=>col.classList.toggle('today',+col.dataset.d===n.day));const A=+c.dataset.a,B=+c.dataset.b;$$('.now',c).forEach(x=>x.remove());const col=$(`.col[data-d="${n.day}"]`,c);if(col&&H[n.day]&&n.min>=A&&n.min<=B){const e=d.createElement('i');e.className='now';e.style.setProperty('--n',((n.min-A)/(B-A)*100).toFixed(2)+'%');col.appendChild(e)}})}
status();setInterval(status,60000);
/* text size (A / A+ / A++), saved for the next visit */
function setFs(k){root.classList.remove('fs1','fs2');if(k>0)root.classList.add('fs'+k);$$('[data-fs]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.fs===k));try{localStorage.setItem('poucher-fs',k)}catch(e){}}
const root=d.documentElement;let fs0=0;try{fs0=+(localStorage.getItem('poucher-fs')||0)}catch(e){}setFs(fs0);
$$('[data-fs]').forEach(b=>b.addEventListener('click',()=>setFs(+b.dataset.fs)));
/* header, progress, mobile bar */
const hdr=$('.hdr'),mbar=$('.mbar');let tk=false;
function onScroll(){const y=scrollY,h=root.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('solid',y>20);mbar&&mbar.classList.toggle('show',y>innerHeight*.5);root.style.setProperty('--p',h>0?(y/h).toFixed(4):0);tk=false}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();
/* mobile nav */
const bg=$('.burger'),mn=$('.mnav');
function setNav(o){bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mn.classList.toggle('open',o);mn.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':'';hdr.classList.toggle('lt',o)}
bg&&bg.addEventListener('click',()=>setNav(bg.getAttribute('aria-expanded')!=='true'));
mn&&$$('a',mn).forEach(a=>a.addEventListener('click',()=>setNav(false)));
d.addEventListener('keydown',e=>{if(e.key==='Escape'&&mn&&mn.classList.contains('open'))setNav(false)});
/* practice-areas dropdown + mobile accordion */
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd);const set=o=>{dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
 b.addEventListener('click',e=>{e.stopPropagation();set(!dd.classList.contains('open'))});
 d.addEventListener('click',e=>{if(!dd.contains(e.target))set(false)});dd.addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);b.focus()}});
 dd.addEventListener('mouseleave',()=>set(false))});
$$('.acc').forEach(b=>{const p=d.getElementById(b.getAttribute('aria-controls'));b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);p.hidden=!o})});
/* split headings */
$$('.split-h').forEach(h=>{let i=0;const wrapW=()=>{const o=d.createElement('span');o.className='w';const s=d.createElement('span');s.style.setProperty('--wi',i++);o.appendChild(s);return [o,s]};
 const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.appendChild(d.createTextNode(w));return}const [o,s]=wrapW();s.textContent=w;f.appendChild(o)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('sr')&&c.tagName!=='BR'){if(c.classList.contains('keep'))
 {const [o,s]=wrapW();c.replaceWith(o);s.appendChild(c)}else walk(c)}})};walk(h)});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.06});
$$('[data-r],.split-h').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* intro: the gate opens */
const veil=$('.veil');function go(){$$('.hero,.phero').forEach(p=>p.classList.add('go'))}
if(veil){let seen=false;try{seen=sessionStorage.getItem('poucher-intro')==='1';sessionStorage.setItem('poucher-intro','1')}catch(e){}
 let fin=false;const done=()=>{if(fin)return;fin=true;veil.classList.add('gone');go()};
 if(RM||seen){veil.classList.add('gone');fin=true;go()}
 else{veil.addEventListener('click',done);d.addEventListener('keydown',e=>{if(e.key==='Escape'||e.key==='Enter')done()},{once:true});setTimeout(()=>veil.classList.add('run'),350);setTimeout(done,2300)}}
else requestAnimationFrame(go);
/* river road: pick a bend, the boat travels the river to it */
const RD=$('#river-data');if(RD){const data=JSON.parse(RD.textContent),NS='http://www.w3.org/2000/svg';
 $$('.river').forEach(w=>{const svg=$('.rsvg',w),path=$('.water',svg),boat=$('.boat',svg),dots=$('.dots',svg),tabs=$$('[role=tab]',w),card=$('.rcard',w);
  const L=path.getTotalLength();svg.style.setProperty('--len',L.toFixed(0));
  const T=data.map((_,i)=>.05+i*(.9/(data.length-1)));let cur=T[0]*L,anim=null;
  // the svg is stretched (preserveAspectRatio none); counter-scale the boat & dots so they stay round
  function sc(){const r=svg.getBoundingClientRect();return [1200/r.width,240/r.height]}
  function place(g,l){const p=path.getPointAtLength(l),[sx,sy]=sc();g.setAttribute('transform',`translate(${p.x.toFixed(1)} ${p.y.toFixed(1)}) scale(${sx.toFixed(3)} ${sy.toFixed(3)})`)}
  const dg=T.map((t,i)=>{const g=d.createElementNS(NS,'g'),c=d.createElementNS(NS,'circle'),tx=d.createElementNS(NS,'text');c.setAttribute('r',11);c.setAttribute('class','dot');tx.setAttribute('class','dlab');tx.setAttribute('y',-20);tx.textContent=String(i+1).padStart(2,'0');g.appendChild(c);g.appendChild(tx);g.addEventListener('click',()=>sel(i,true));dots.appendChild(g);return g});
  function layout(){dg.forEach((g,i)=>place(g,T[i]*L));place(boat,cur)}
  function travel(to){cancelAnimationFrame(anim);if(RM){cur=to;place(boat,cur);return}const from=cur,t0=performance.now(),D=Math.min(1400,300+Math.abs(to-from)*1.1);
   const step=n=>{const k=Math.min(1,(n-t0)/D),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;cur=from+(to-from)*e;place(boat,cur);if(k<1)anim=requestAnimationFrame(step)};anim=requestAnimationFrame(step)}
  function sel(i,focus){tabs.forEach((t,j)=>{t.setAttribute('aria-selected',j===i);t.tabIndex=j===i?0:-1;if(j===i&&focus)t.focus({preventScroll:true})});dg.forEach((g,j)=>$('.dot',g).classList.toggle('on',j===i));
   const a=data[i];$('[data-f=ic]',card).innerHTML=a.icon;$('[data-f=when]',card).textContent=a.when;$('[data-f=name]',card).textContent=a.name;$('[data-f=sum]',card).textContent=a.sum;
   $('[data-f=areas]',card).innerHTML='';a.areas.forEach(x=>{const li=d.createElement('li');li.textContent=x;$('[data-f=areas]',card).appendChild(li)});
   const q=$('[data-f=q]',card);if(a.q){q.hidden=false;$('span',q).textContent='“'+a.q+'”';$('small',q).textContent='From the firm’s '+a.src.toLowerCase()}else q.hidden=true;
   $('[data-f=go]',card).href='contact.html?topic='+a.area+'#consult';const mo=$('[data-f=more]',card);if(mo){mo.href='practice-areas/'+a.area+'.html';$('span',mo).textContent='More on '+a.aname}card.setAttribute('aria-labelledby',tabs[i].id);w.dataset.sel=i;
   if(!RM){card.classList.remove('swap');void card.offsetWidth;card.classList.add('swap')}travel(T[i]*L)}
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(i));t.addEventListener('keydown',e=>{const m={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(m){e.preventDefault();sel((i+m+tabs.length)%tabs.length,true)}else if(e.key==='Home'){e.preventDefault();sel(0,true)}else if(e.key==='End'){e.preventDefault();sel(tabs.length-1,true)}})});
  layout();addEventListener('resize',layout);const st=new URLSearchParams(location.search).get('stage'),si=data.findIndex(x=>x.key===st);sel(si>=0?si:0)})}
/* kitchen-table checklist */
$$('.clist').forEach(c=>{const bx=$$('input[type=checkbox]',c),n=$('[data-cl=n]',c),bar=$('.cl-bar',c),mail=$('[data-cl=mail]',c);
 function upd(){const k=bx.filter(b=>b.checked).length;n.textContent=k;bar.style.setProperty('--cl',(k/bx.length*100).toFixed(0)+'%');c.classList.toggle('done',k===bx.length);
  const lines=bx.map(b=>(b.checked?'[x] ':'[ ] ')+$('.ct b',b.closest('label')).textContent).join('\n');
  mail.href='mailto:?subject='+encodeURIComponent('My planning checklist (Poucher Law)')+'&body='+encodeURIComponent('Planning checklist, to bring to my consultation:\n\n'+lines+'\n\nPoucher Law · (904) 389-2200 · 2257 Riverside Ave, Jacksonville')}
 bx.forEach(b=>b.addEventListener('change',upd));upd();
 $('[data-cl=print]',c).addEventListener('click',()=>{d.body.classList.add('printlist');print();setTimeout(()=>d.body.classList.remove('printlist'),500)})});
/* consultation form -> mailto */
const form=$('#consult-form');if(form){const email=form.dataset.to;const sel=$('#f-topic');let qs=new URLSearchParams(location.search).get('topic');try{const mp=JSON.parse(form.dataset.map||'{}');if(qs&&mp[qs])qs=mp[qs]}catch(e){}if(qs&&sel&&[...sel.options].some(o=>o.value===qs))sel.value=qs;
 form._build=()=>{const v=id=>($('#'+id).value||'').trim();const t=sel.options[sel.selectedIndex];const topic=sel.value?t.textContent:'General question';
  const body=`Name: ${v('f-name')}\nPhone: ${v('f-phone')}\nEmail: ${v('f-email')}\nGood time to call: ${v('f-time')||'Any time Mon–Thu'}\nTopic: ${topic}\n\nAbout my situation (brief, no confidential details):\n${v('f-desc')}\n\nSent from the website consultation form.`;
  return `mailto:${email}?subject=${encodeURIComponent('Consultation request: '+topic)}&body=${encodeURIComponent(body)}`};
 form.addEventListener('submit',e=>{e.preventDefault();const er=$('.err',form);const miss=$$('[required]',form).filter(x=>!x.value.trim());if(miss.length){er.hidden=false;er.textContent='Please fill in: '+miss.map(x=>x.closest('label').firstChild.textContent.trim()).join(', ')+'.';miss[0].focus();return}er.hidden=true;location.href=form._build()})}
/* pill */
const pill=$('.pill');pill&&$('button',pill).addEventListener('click',e=>{e.preventDefault();pill.remove()});
})();
