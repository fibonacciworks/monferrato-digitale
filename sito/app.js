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
}
