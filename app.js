const root=document.documentElement,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const themes=['sand','night','olive'];
let lang=new URLSearchParams(location.search).get('lang')||store.get('lang')||'en', tok=0;
function setTheme(t){root.dataset.theme=themes.includes(t)?t:'sand';store.set('theme',root.dataset.theme)}
function setLang(l){lang=l==='ar'?'ar':'en';root.lang=lang;root.dir=lang==='ar'?'rtl':'ltr';
  $$('[data-en]').forEach(e=>e.innerHTML=e.dataset[lang]);$('#lang').textContent=lang==='ar'?'EN':'ع';showTok();store.set('lang',lang)}
function showTok(){$('#tok').textContent=$('#tok').getAttribute(`data-${lang}${tok}`)}
setTheme(store.get('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'night':'sand'));setLang(lang);
const tb=$('#theme'),tm=$('.tmenu');
function openThemes(o){tm.hidden=!o;tb.setAttribute('aria-expanded',o);$$('[data-theme-pick]').forEach(b=>b.setAttribute('aria-checked',b.dataset.themePick===root.dataset.theme))}
tb.onclick=()=>openThemes(tm.hidden);
$$('[data-theme-pick]').forEach(b=>b.onclick=()=>{setTheme(b.dataset.themePick);openThemes(false);tb.focus()});
document.addEventListener('click',e=>{if(!e.target.closest('.themer'))openThemes(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')openThemes(false)});
$('#lang').onclick=()=>setLang(lang==='en'?'ar':'en');
const nav=$('nav'),menu=$('.menu');
menu.onclick=()=>menu.setAttribute('aria-expanded',nav.classList.toggle('open'));
nav.onclick=e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}};
$$('.token button').forEach(b=>b.onclick=()=>{tok=+b.dataset.k;$$('.token button').forEach(x=>x.classList.toggle('on',x===b));showTok()});
$('#copy').onclick=async e=>{const b=e.currentTarget,h=b.innerHTML;try{await navigator.clipboard.writeText('mona.mardy@gmail.com');b.textContent='✓'}catch(x){b.textContent='✕'}setTimeout(()=>b.innerHTML=h,1600)};
const dlg=$('#zoom');
$$('.shot').forEach(s=>s.onclick=()=>{dlg.querySelector('img').src=s.dataset.zoom;dlg.querySelector('img').alt=s.querySelector('img').alt;dlg.showModal()});
dlg.onclick=e=>{if(e.target===dlg||e.target.tagName==='BUTTON')dlg.close()};
if('IntersectionObserver' in window){root.classList.add('js');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -5% 0px'});$$('.case,.mini,.box').forEach(e=>io.observe(e))}

$$('.tabs').forEach(tabs=>{const bs=[...tabs.querySelectorAll('[role=tab]')];bs.forEach(b=>b.onclick=()=>bs.forEach(x=>{const on=x===b;x.setAttribute('aria-selected',on);document.getElementById(x.dataset.tab).hidden=!on}))});
$$('.demo').forEach(d=>{const kind=d.dataset.demo,stage=d.querySelector('.stage'),el=stage.firstElementChild,input=d.querySelector('[data-label]'),out=d.querySelector('.usage');
  const v={state:'default',mode:'light',dir:'ltr',size:'md',selected:'false',drop:'false'};
  function draw(){const off=v.state==='disabled',label=input.value||' ';stage.dataset.theme=v.mode;stage.dir=v.dir;el.disabled=off;
    if(off||v.state==='default')delete el.dataset.state;else el.dataset.state=v.state;
    el.querySelector('span').textContent=label;
    if(kind==='button'){el.className='button button--primary button--'+v.size;out.textContent=`<Button hierarchy="Primary" size="${v.size}"${off?' disabled':''}>${label}</Button>`}
    else{const on=v.selected==='true';el.className='filter-chip'+(on?' filter-chip--selected':'');el.querySelector('svg')?.remove();
      if(v.drop==='true')el.insertAdjacentHTML('beforeend','<svg class="filter-chip__icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 8l5 5 5-5"/></svg>');
      out.textContent=`<FilterChip label="${label}"${on?' selected':''}${v.drop==='true'?' showDropdown':''}${off?' disabled':''} />`}}
  d.querySelectorAll('[data-set]').forEach(b=>b.onclick=()=>{v[b.dataset.set]=b.dataset.val;d.querySelectorAll(`[data-set="${b.dataset.set}"]`).forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});
  input.oninput=draw;draw()});
