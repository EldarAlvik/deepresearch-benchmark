'use strict';
document.documentElement.classList.add('js');
const get = id => document.getElementById(id);
const all = (q,root=document) => [...root.querySelectorAll(q)];
const search = new URLSearchParams(location.search);
const remember = (name,value) => {
  search.set(name,value);
  try { history.replaceState(null,'',location.pathname+'?'+search+location.hash); }
  catch { /* Local viewing can restrict history changes. */ }
};
const menu = document.querySelector('.hamburger');
function toggleMenu(open){
  menu.setAttribute('aria-expanded',String(open));
  get('nav').classList.toggle('open',open);
}
menu.addEventListener('click',()=>toggleMenu(menu.getAttribute('aria-expanded')!=='true'));
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){toggleMenu(false);menu.focus();}
});
document.addEventListener('click',e=>{
  if (!e.target.closest('.mast')) toggleMenu(false);
  const r=e.target.closest('.ranks tbody tr');
  if(r && !e.target.closest('a') && !window.getSelection().toString()){
    const a=r.querySelector('a');
    if(e.ctrlKey||e.metaKey) window.open(a.href,'_blank','noopener');
    else location.href=a.href;
  }
});
function choose(select,value){
  if([...select.options].some(x=>x.value===value))select.value=value;
}
if(get('rank-view')){
  const buttons=all('[data-panel]');
  let panel=search.get('set')==='matched-15'?'matched-15':'shared-5';
  let view=get('measure');
  choose(view,search.get('measure'));
  function update(){
    buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.panel===panel)));
    get('rank-view').replaceChildren(get('rank-'+panel+'-'+view.value).content.cloneNode(true));
  }
  buttons.forEach(b=>b.onclick=()=>{panel=b.dataset.panel;remember('set',panel);update()});
  view.onchange=()=>{remember('measure',view.value);update()};
  update();
}


/* Filters are enhancements. Every record and citation is in the HTML. */
const clean=s=>s.normalize('NFKD').toLowerCase().replace(/[\u0300-\u036f]/g,'');
if(get('topic-search')){
  const q=get('topic-search'), kind=get('scope'), rows=all('.topic-line');
  q.value=search.get('q')||'';
  choose(kind,search.get('scope'));
  const filter=()=>{
    const terms=clean(q.value.trim()).split(/\s+/);
    let n=0,papers=0;
    for(const r of rows){
      const k=kind.value;
      const group=k==='all'||(k==='changed'&&r.dataset.changes==='1')||
           (k==='shared'&&r.dataset.shared==='1')||k===r.dataset.lead;
      const text=clean(r.dataset.search);
      r.hidden=!(group&&terms.every(t=>text.includes(t)));
      if(!r.hidden){n++;papers+=Number(r.dataset.count)}
    }
    get('match-count').textContent=n+(n===1?' topic':' topics')+' · '+papers+(papers===1?' report':' reports');
    get('empty').hidden=!!n;
  };
  q.oninput=()=>{remember('q',q.value);filter()};
  kind.onchange=()=>{remember('scope',kind.value);filter()};
  get('clear-search').onclick=()=>{q.value='';kind.value='all';remember('q','');remember('scope','all');filter();q.focus()};
  filter();
}
for(const form of all('.claim-controls')){
  const text=form.querySelector('.claim-text'),kind=form.querySelector('.kind'),status=form.querySelector('.status');
  const items=all('.claim',form.parentNode);
  function filterChecks(){
    let n=0;
    const terms=clean(text.value.trim()).split(/\s+/);
    for(const item of items){
      const group=!kind.value||item.dataset.kind===kind.value;
      const verdict=!status.value||item.dataset.verdict===status.value;
      const match=!text.value.trim()||terms.every(t=>clean(item.textContent).includes(t));
      item.hidden=!(group&&verdict&&match);
      if(!item.hidden)n++;
    }
    form.querySelector('.claim-count').textContent=n+' of '+items.length+' checks';
  }
  text.oninput=kind.onchange=status.onchange=filterChecks;
}
if(all('[data-gap-mode]').length){
  const choices=all('[data-gap-mode]');
  const pick=key=>{
    for(const b of choices)b.setAttribute('aria-pressed',String(b.dataset.gapMode===key));
    for(const panel of all('[data-gap-panel]'))panel.hidden=panel.dataset.gapPanel!==key;
  };
  for(const b of choices)b.onclick=()=>{remember('mode',b.dataset.gapMode);pick(b.dataset.gapMode)};
  pick(choices.some(b=>b.dataset.gapMode===search.get('mode'))?search.get('mode'):'raw');
}
function reveal(){
  let key;try{key=decodeURIComponent(location.hash.slice(1))}catch{return}
  const item=get(key);
  if(!item)return;
  if(item.matches('.claim')&&item.hidden){
    const form=item.closest('.checks').querySelector('.claim-controls');
    all('input,select',form).forEach(x=>x.value='');
    form.querySelector('input').dispatchEvent(new Event('input'));
  }
  for(let el=item;el;el=el.parentElement){
    if(el.tagName==='DETAILS')el.open=true;
  }
  requestAnimationFrame(()=>item.scrollIntoView({block:'start'}));
}
window.addEventListener('hashchange',reveal);
window.addEventListener('load',()=>{document.fonts.ready.then(reveal)});
for(const b of all('[data-copy]')){
  const initial=b.cloneNode(true);
  b.onclick=async()=>{
    const item=get(b.dataset.copy);
    try{
      await navigator.clipboard.writeText(item.textContent);
      b.textContent='Copied';
    }catch{
      const range=document.createRange();range.selectNodeContents(item);
      const view=window.getSelection();view.removeAllRanges();view.addRange(range);
      b.textContent='Selected';
    }
    setTimeout(()=>b.replaceChildren(...initial.cloneNode(true).childNodes),2000);
  };
}

if(get('density')){
  const rates=['density','tpr','fpr'].map(get);
  const displayNumber=n=>n.toLocaleString('en-US',{maximumFractionDigits:2});
  function estimate(){
    const [real,tp,fp]=rates.map(x=>Number(x.value));
    const hits=real*tp/100,misses=(10000-real)*fp/100;
    const percent=100*hits/(hits+misses);
    get('tpr-label').textContent=tp+'%';get('fpr-label').textContent=fp+'%';
    get('rate').textContent=(real/100).toFixed(2)+'%';
    rates[0].setAttribute('aria-valuetext',get('rate').textContent);
    rates[1].setAttribute('aria-valuetext',tp+'%');rates[2].setAttribute('aria-valuetext',fp+'%');
    get('hit-count').textContent=displayNumber(hits);
    get('miss-count').textContent=displayNumber(misses);
    get('precision').textContent=percent.toFixed(2)+'%';
    get('correct-fill').style.width=percent+'%';
    get('explain').textContent='Expected counts among 10,000 pairs. About '+(misses/hits).toFixed(2)+' false alarms for each true hit.';
    get('calc').textContent=displayNumber(hits)+' ÷ ('+displayNumber(hits)+' + '+displayNumber(misses)+') = '+percent.toFixed(2)+'%';
    for(const b of all('[data-density]'))b.setAttribute('aria-pressed',String(real===Number(b.dataset.density)&&tp===80&&fp===20));
  }
  for(const r of rates)r.oninput=estimate;
  for(const b of all('[data-density]'))b.onclick=()=>{
    rates[0].value=b.dataset.density;rates[1].value=80;rates[2].value=20;estimate();
  };
  estimate();
}
