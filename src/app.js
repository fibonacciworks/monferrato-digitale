{
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)], root=document.documentElement;
const top=$('.top'), onScroll=()=>top.classList.toggle('on',scrollY>40);
addEventListener('scroll',onScroll,{passive:true}); onScroll();

// menu su telefono
const burger=$('.burger'), menu=o=>{root.classList.toggle('open',o);burger.setAttribute('aria-expanded',o);burger.textContent=o?'Chiudi':'Menu'};
burger.addEventListener('click',()=>menu(!root.classList.contains('open')));
$('.top nav').addEventListener('click',e=>e.target.closest('a')&&menu(false));
addEventListener('keydown',e=>{if(e.key==='Escape'&&root.classList.contains('open')){menu(false);burger.focus()}});

// i video decorativi girano solo se visibili e se il visitatore accetta il movimento
if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const seen=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:i})=>i?v.play().catch(()=>{}):v.pause()),{threshold:.2});
  $$('video[data-loop]').forEach(v=>seen.observe(v));
}

// gallerie orizzontali
$$('[data-slide]').forEach(b=>b.addEventListener('click',()=>{const s=document.getElementById(b.dataset.slide);s.scrollBy({left:b.dataset.d*s.clientWidth*.7,behavior:'smooth'})}));

// locandine a tutto schermo
const box=$('dialog');
$$('.gal button').forEach(b=>b.addEventListener('click',()=>{const i=$('img',b),t=$('img',box);t.src=i.src;t.alt=i.alt;box.showModal()}));
box.addEventListener('click',e=>{if(e.target===box||e.target.closest('button'))box.close()});

// richiesta d'incontro: ogni tema arriva all'indirizzo giusto
const to={impresa:'pmistartup',area:'segreteria',comune:'segreteria',investire:'segreteria',formazione:'formazione',cultura:'comitato',altro:'info'};
const topic=$('#motivo'), who=$('#destinatario'), form=$('#incontro'), ask=$('.ask'), addr=()=>to[topic.value]+'@monferratodigitale.it';
const show=()=>{who.textContent=addr();who.href='mailto:'+addr()};
if(topic){
  const q=new URLSearchParams(location.search).get('motivo'); if(q in to)topic.value=q;
  topic.addEventListener('change',show); show();
  form.addEventListener('submit',e=>{e.preventDefault();
    const v=n=>form.elements[n].value.trim(), body=`${v('messaggio')}\n\n${v('nome')}\n${v('email')}${v('telefono')?'\n'+v('telefono'):''}`;
    $('#esito').textContent=`Si apre il tuo programma di posta con il messaggio pronto. Se non succede nulla, scrivi a ${addr()} o chiama lo 010 584162.`;
    location.href=`mailto:${addr()}?subject=${encodeURIComponent('Richiesta di incontro: '+topic.selectedOptions[0].text)}&body=${encodeURIComponent(body)}`;
  });
}
if(ask)ask.addEventListener('submit',e=>{e.preventDefault();const m=$('select',ask).value;
  if(topic){topic.value=m;show();location.hash='contatti'}else location.href='contatti.html?motivo='+m});

// il movimento parte solo se il visitatore lo accetta
const moto=!matchMedia('(prefers-reduced-motion:reduce)').matches, via=$('.via');
const vista=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('qui');vista.unobserve(x.target)}}),{threshold:.18});
if(moto){
  // titoli che salgono parola per parola
  $$('h1,.man h2,.serv4 h2,.brev h2,.gente h2,.ric h2,.band h2').forEach(h=>{
    let n=0;const w=h.textContent.trim().split(/\s+/);h.textContent='';
    w.forEach((t,i)=>{const o=document.createElement('span'),c=document.createElement('i');o.className='parola';c.textContent=t;c.style.setProperty('--n',n++);o.append(c);h.append(o,i<w.length-1?' ':'')});
    vista.observe(h);
  });
  $$('.serv4 li,.gente .people li,.steps li,.rows>li,.facts>div,.ticks li,.time>li,.people li,.gal li,.band figure:not(.man)').forEach(e=>{const i=[...e.parentNode.children].indexOf(e);e.style.setProperty('--n',i%6);if(!e.closest('.serv4,.gente'))e.classList.add('sale');vista.observe(e)});
  $$('.serv4 svg').forEach(v=>[...v.children].forEach((c,i)=>c.style.setProperty('--i',i)));
  $$('.man,.apre').forEach(e=>vista.observe(e));
  root.classList.add('js');

  // scene legate allo scorrimento
  const pila=$('.pila'), brev=$('.brev'), nomi=$$('.ric .names li'), lungo=matchMedia('(min-width:761px) and (min-height:620px)');
  const misura=()=>{if(pila)$$('.man',pila).forEach(m=>m.style.setProperty('--top',Math.min(0,innerHeight-m.offsetHeight)+'px'))};
  const passo=n=>[1,2,3,4].forEach(k=>brev.classList.toggle('s'+k,n>=k));
  let chiesto=0;const scena=()=>{chiesto=0;const H=innerHeight;
    if(via)via.style.setProperty('--p',Math.min(1,scrollY/via.offsetHeight).toFixed(3));
    if(brev){const r=brev.getBoundingClientRect();if(lungo.matches)passo(Math.floor((-r.top+H*.45)/(r.height-H)*4.1));else passo(Math.floor((H*.75-r.top)/70))}
    nomi.forEach(l=>{const t=l.getBoundingClientRect().top;l.style.setProperty('--v',Math.max(0,Math.min(1,(H*.92-t)/(H*.25))).toFixed(2))});
  };
  const chiedi=()=>{if(!chiesto)chiesto=requestAnimationFrame(scena)};
  addEventListener('scroll',chiedi,{passive:true});addEventListener('resize',()=>{misura();chiedi()});misura();scena();
  if(document.fonts)document.fonts.ready.then(()=>{misura();scena()});
  // con la tastiera il manifesto coperto torna in vista
  if(pila)pila.addEventListener('focusin',e=>{if(!e.target.matches(':focus-visible'))return;const m=e.target.closest('.man');let y=pila.offsetTop;for(const x of pila.children){if(x===m)break;y+=x.offsetHeight}scrollTo({top:y+Math.max(0,m.offsetHeight-innerHeight)})});
  // i disegni ripartono quando ci si passa sopra
  $$('.man .pianta').forEach(p=>p.addEventListener('pointerenter',()=>{const a=p.getAnimations({subtree:true});if(a.every(x=>x.playState==='finished'))a.forEach(x=>x instanceof CSSAnimation&&x.play())}));
}
const tinte=['#e4472b','#f2b632','#0f5e52','#f4b6ae','#2a5caa'];
$$('.fabbrica,.scena').forEach(f=>f.addEventListener('pointerover',e=>{const w=e.target.closest('.w');if(w&&f.closest('.gira,.apre')){w.classList.add('mano');w.style.setProperty('--c',tinte[Math.random()*5|0])}}));
if(via){
  const leva=$('.leva'), gira=o=>{via.classList.toggle('gira',o);leva.textContent=o?'Ferma la fabbrica':'Falla ripartire'};
  leva.hidden=false;
  if(moto){gira(false);setTimeout(()=>gira(true),900)}else gira(true);
  leva.addEventListener('click',()=>gira(!via.classList.contains('gira')));
}
}
