'use strict';
/* Scores stay integral in thousandths until the final display. Each topic has 2 or 4 external grades. */
(() => {
  const D=STUDY_GRADES;
  const topic=get('trace-topic'), panel=get('trace-panel'), provider=get('trace-provider'), condition=get('trace-cond');
  const audit=get('trace-status'),target=get('math');
  const name={H:'Opus',O:'Astra',G:'Neon'};
  const assert=(v)=>{if(!v) throw new Error('Data do not match the release');};
  const sum=list=>list.reduce((a,n)=>a+n,0);
  const exact=n=>Number(n.toFixed(6)).toString();
  const fixed=(numerator,denominator)=>{
    const n=Math.floor((numerator*200+denominator)/(2*denominator));
    return Math.floor(n/100)+'.'+String(n%100).padStart(2,'0');
  };
  const entries=D.grades.map(([t,r,run,c,q,expected])=>{
    const points=sum(q.map((x,i)=>D.w[i]*x));
    return {t,r,run,c,q,expected,points,p:D.owners[r],reviewer:D.providers[run[0]]};
  });
  function group(tag,p,c){
    const byTopic=D.panels[tag].topics.map(t=>{
      const all=entries.filter(e=>e.t===t&&e.p===p&&e.c===c);
      const ext=all.filter(e=>e.reviewer!==p);
      assert(ext.length===(t==='03'?4:2));
      const scaled=sum(ext.map(e=>e.points))*(4/ext.length);
      return {t,all,ext,scaled};
    });
    const numerator=sum(byTopic.map(a=>a.scaled)), denominator=4000*byTopic.length;
    const [u,v='1']=String(D.panels[tag].expected[p][c==='individual'?'primary':'secondary']).split('/');
    assert(numerator*Number(v)===denominator*Number(u));
    return {byTopic,numerator,denominator};
  }
  function validate(){
    assert(D.w.length===12&&sum(D.w)===100&&entries.length===222);
    const seen=new Set();
    for(const e of entries){
      const k=e.r+' '+e.reviewer+' '+e.c;
      assert(!seen.has(k)&&e.q.length===12&&e.q.every(x=>Number.isInteger(x)&&x>=10&&x<=100)&&e.points===e.expected);
      seen.add(k);
    }
    for(const a of Object.keys(D.panels))for(const p of Object.keys(D.panels[a].expected)){
      group(a,p,'individual'); group(a,p,'comparative');
    }
  }
  function options(select,items,key){
    select.replaceChildren(...items.map(([v,n])=>new Option(n,v)));
    choose(select,key);
  }
  function reload(p,t){
    const tag=D.panels[panel.value];
    options(provider,['OpenAI','Google','Anthropic'].filter(v=>tag.expected[v]).map(v=>[v,v]),p);
    options(topic,tag.topics.map(t=>[t,t+' · '+D.topics[t]]),t);
  }
  function scoreTable(a){
    const cs=D.categories.map((v,i)=>'<tr><th scope="row">'+v+'</th><td>'+(a.q[i]/10).toFixed(1)+'</td><td>'+D.w[i]+'%</td><td>'+(a.q[i]*D.w[i]/1000).toFixed(3)+'</td></tr>').join('');
    return '<details class="part"><summary>'+name[a.run[0]]+' · '+a.run+' · '+exact(a.points/1000)+'</summary><div class="detail"><div class="scroll" tabindex="0" role="region" aria-label="Weighted category grades"><table><thead><tr><th>Category</th><th>Grade</th><th>Weight</th><th>Points</th></tr></thead><tbody>'+cs+
           '<tr><th scope="row">Total</th><td></td><td>100%</td><td><strong>'+exact(a.points/1000)+'</strong></td></tr></tbody></table></div><a class="more" href="report-'+a.r+'.html#'+a.run+'-grades">Read the reviewer’s reasons →</a></div></details>';
  }
  function update(){
    const t=topic.value,p=provider.value,c=condition.value;
    const g=group(panel.value,p,c), here=g.byTopic.find(x=>x.t===t);
    const papers=[...new Set(here.all.map(a=>a.r))];
    const mean=fixed(g.numerator,g.denominator);
    const ledger=g.byTopic.map(z=>'<button type="button" data-trace="'+z.t+'" aria-pressed="'+(z.t===t)+'"><span>'+z.t+' · '+D.topics[z.t]+'</span><b>'+exact(z.scaled/4000)+'</b></button>').join('');
    const details=papers.map(r=>{
      const included=here.ext.filter(x=>x.r===r),own=here.all.find(x=>x.r===r&&x.reviewer===p);
      const eq=included.map(a=>exact(a.points/1000)).join(' + ');
      return '<section class="paper-trace"><h4>Report <a href="report-'+r+'.html">'+r+'</a></h4><p class="eq">('+eq+') ÷ 2 = '+exact(sum(included.map(a=>a.points))/2000)+'</p>'+
             included.map(scoreTable).join('')+'<p class="small">Excluded own-provider grade · <a href="report-'+r+'.html#'+own.run+'">'+name[own.run[0]]+' '+own.run+'</a> · '+exact(own.points/1000)+'</p></section>';
    }).join('');
    target.innerHTML='<div class="trace-columns"><section><h3>'+p+' · '+mean+' / 10</h3><p class="small">'+exact(g.numerator/4000)+' points ÷ '+g.byTopic.length+' topics, rounded to two decimals.</p><div class="topic-calc">'+ledger+'</div></section>'+
      '<section><h3>'+D.topics[t]+' · '+exact(here.scaled/4000)+'</h3><p class="small">'+(papers.length>1?'The topic score is the mean of both report scores. ':'')+'Open each external grade to check the twelve weighted terms.</p>'+details+'</section></div>';
    for(const b of all('[data-trace]',target))b.onclick=()=>{
      topic.value=b.dataset.trace;change();
      target.querySelector('[aria-pressed="true"]').focus({preventScroll:true});
    };
    audit.textContent='Matched all 222 grades and both sets of external provider means to the release.';
  }
  function change(){
    remember('set',panel.value);remember('topic',topic.value);
    remember('provider',provider.value.toLowerCase());remember('condition',condition.value);
    update();
  }
  try{
    validate();
    const want=search.get('topic')||'08';
    choose(panel,search.get('set')||(D.panels['shared-5'].topics.includes(want)?'shared-5':'matched-15'));
    choose(condition,search.get('condition'));
    reload(Object.values(D.providers).find(x=>x.toLowerCase()===search.get('provider')),want);
    panel.onchange=()=>{reload(provider.value,topic.value);change()};
    topic.onchange=provider.onchange=condition.onchange=change;
    update();
  }catch(error){
    audit.textContent='Verification failed. Compare the downloaded files with the pinned release.';
    audit.classList.add('fail');target.replaceChildren();
  }
  let checkNumber=0;
  get('file').onchange=async event=>{
    const f=event.target.files[0],state=get('hash-result'),current=++checkNumber;
    state.className='';
    if(!f){state.textContent='Select a ZIP to check locally.';return}
    if(f.size>40000000){state.className='fail';state.textContent='File too large to match the release. No file was sent.';return}
    state.textContent='Checking bytes locally…';
    try{
      const bytes=await crypto.subtle.digest('SHA-256',await f.arrayBuffer());
      const hash=Array.from(new Uint8Array(bytes),b=>b.toString(16).padStart(2,'0')).join('');
      if(current!==checkNumber)return;
      const ok=hash===get('expected').textContent.trim();
      state.className=ok?'pass':'fail';
      state.textContent=ok?'Match. Your ZIP is byte-for-byte identical to this release.':'Mismatch. Your file differs from this release. SHA-256 '+hash;
    }catch{
      if(current===checkNumber)state.textContent='This browser cannot check a local file. Use the offline verifier below.';
    }
  };
})();
