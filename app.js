const root=document.documentElement,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const themes=['sand','night','olive'];
let lang=new URLSearchParams(location.search).get('lang')||store.get('lang')||'en', tok=0;
function setTheme(t){root.dataset.theme=themes.includes(t)?t:'sand';store.set('theme',root.dataset.theme)}
function setLang(l){lang=l==='ar'?'ar':'en';root.lang=lang;root.dir=lang==='ar'?'rtl':'ltr';
  $$('[data-en]').forEach(e=>e.innerHTML=e.dataset[lang]);$('#lang').textContent=lang==='ar'?'EN':'ع';showTok();store.set('lang',lang)}
function showTok(){$('#tok').textContent=$('#tok').getAttribute(`data-${lang}${tok}`)}
setTheme(store.get('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'night':'sand'));setLang(lang);
$('#theme').onclick=()=>setTheme(themes[(themes.indexOf(root.dataset.theme)+1)%3]);
$('#lang').onclick=()=>setLang(lang==='en'?'ar':'en');
const nav=$('nav'),menu=$('.menu');
menu.onclick=()=>menu.setAttribute('aria-expanded',nav.classList.toggle('open'));
nav.onclick=e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}};
$$('.token button').forEach(b=>b.onclick=()=>{tok=+b.dataset.k;$$('.token button').forEach(x=>x.classList.toggle('on',x===b));showTok()});
$('#copy').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText('mona.mardy@gmail.com');b.textContent=lang==='ar'?'تم النسخ':'Copied'}catch(x){b.textContent=lang==='ar'?'انسخ يدويًا':'Select to copy'}setTimeout(()=>b.textContent=b.dataset[lang],1800)};
const dlg=$('#zoom');
$$('.shot').forEach(s=>s.onclick=()=>{dlg.querySelector('img').src=s.dataset.zoom;dlg.querySelector('img').alt=s.querySelector('img').alt;dlg.showModal()});
dlg.onclick=e=>{if(e.target===dlg||e.target.tagName==='BUTTON')dlg.close()};
if('IntersectionObserver' in window){root.classList.add('js');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -5% 0px'});$$('.case,.mini,.box').forEach(e=>io.observe(e))}
