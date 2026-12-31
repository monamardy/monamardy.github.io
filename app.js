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
// label, placeholder, filled value, helper, error: [English, Arabic]
const FIELDS={
 text:[['Full name','الاسم الكامل'],['Write your name','اكتب اسمك'],['Mona Elaraby','منى العربي'],['As written in your ID','كما هو في الهوية'],['Enter your full name','أدخل الاسم الكامل'],'M10 10a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM3.500 17c1-3.5 12-3.5 13 0'],
 email:[['Email','البريد الإلكتروني'],['name@example.com','name@example.com'],['mona@example.com','mona@example.com'],['We will send the receipt here','سنرسل الإيصال هنا'],['Enter a valid email','أدخل بريدًا صحيحًا'],'M3 5h14v10H3zM3 6l7 5 7-5'],
 phone:[['Mobile number','رقم الجوال'],['5X XXX XXXX','5X XXX XXXX'],['50 123 4567','50 123 4567'],['For a verification code','لإرسال رمز التحقق'],['The number is too short','الرقم أقصر من المطلوب'],'M6 3h8v14H6zM9 14h2'],
 search:[['Search','بحث'],['Search by name or number','ابحث بالاسم أو الرقم'],['Parcel 1024','قطعة 1024'],['Press Enter to search','اضغط Enter للبحث'],['No results found','لا توجد نتائج'],'M9 15a6 6 0 1 0 0-12 6 6 0 0 0 0 12zM13.500 13.500L17 17'],
 select:[['City','المدينة'],['Choose a city','اختر المدينة'],['Alexandria','الإسكندرية'],['Choose one option','اختر خيارًا واحدًا'],['Choose a city to continue','اختر مدينة للمتابعة'],'M10 17s5-5 5-9a5 5 0 0 0-10 0c0 4 5 9 5 9zM10 8h.01'],
 date:[['Date','التاريخ'],['DD / MM / YYYY','يوم / شهر / سنة'],['31 / 12 / 2026','31 / 12 / 2026'],['Day, month, year','اليوم ثم الشهر ثم السنة'],['This date does not exist','هذا التاريخ غير صحيح'],'M3 5h14v12H3zM3 9h14M7 3v4M13 3v4'],
 number:[['Area (m²)','المساحة (م²)'],['0','0'],['250','250'],['Numbers only','أرقام فقط'],['Must be more than 0','يجب أن تكون أكبر من صفر'],'M8 3L6 17M14 3l-2 14M4 7h13M3 13h13'],
 area:[['Notes','ملاحظات'],['Write the details','اكتب التفاصيل'],['Please review the attached file.','برجاء مراجعة الملف المرفق.'],['Up to 200 characters','حتى 200 حرف'],['Notes are required','الملاحظات مطلوبة'],'M4 4h12M4 8h12M4 12h12M4 16h7']};
function drawField(el,v,out){
  const F=FIELDS[v.type],i=v.dir==='rtl'?1:0,st=v.state,off=st==='disabled',ro=st==='readonly';
  const val=['filled','error','success','readonly','disabled'].includes(st)?F[2][i]:'';
  const svg=(d,c)=>`<svg class="${c}" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  const at=`id="nf-in" class="nf-input"${off?' disabled':''}${ro?' readonly':''}${st==='error'?' aria-invalid="true"':''}${v.req==='true'?' required':''}`;
  let ctl;
  if(v.type==='area')ctl=`<textarea ${at} rows="3" placeholder="${F[1][i]}">${val}</textarea>`;
  else if(v.type==='select')ctl=`<select ${at}${ro?' disabled':''}><option${val?'':' selected'} value="">${F[1][i]}</option>`+[['Alexandria','الإسكندرية'],['Cairo','القاهرة'],['Riyadh','الرياض'],['Dubai','دبي'],['Muscat','مسقط']].map(c=>`<option${c[i]===val?' selected':''}>${c[i]}</option>`).join('')+'</select>';
  else ctl=`<input ${at} type="${v.type==='email'?'email':'text'}" autocomplete="off"${['email','phone','number','date'].includes(v.type)&&val?` dir="ltr" style="text-align:${i?'right':'left'}"`:''} placeholder="${F[1][i]}" value="${val}"${['number','phone'].includes(v.type)?' inputmode="numeric"':''}>`;
  const end=st==='error'?svg('M10 6v5M10 14h.01M10 18a8 8 0 1 0 0-16 8 8 0 0 0 0 16z','nf-end'):st==='success'?svg('M4 10.500l4 4 8-9','nf-end'):v.type==='select'?svg('M5 8l5 5 5-5','nf-end'):'';
  const msg=st==='error'?F[4][i]:v.help==='true'?F[3][i]:'';
  el.className='nf nf--'+v.size+(v.type==='area'?' nf--area':'');el.dataset.state=st;
  el.innerHTML=`<label class="nf-label" for="nf-in">${F[0][i]}${v.req==='true'?' <i>*</i>':''}</label><div class="nf-box">${v.icon==='true'?svg(F[5],'nf-ic'):''}${v.type==='phone'?'<span class="nf-prefix" dir="ltr">+966</span>':''}${ctl}${end}</div>${msg?`<p class="nf-msg">${msg}</p>`:''}`;
  out.textContent=`<InputField type="${v.type}" size="${v.size}"${st!=='default'?` state="${st}"`:''}${v.req==='true'?' required':''}${v.icon==='true'?' showIcon':''}${v.dir==='rtl'?' dir="rtl"':''} />`;
}
$$('.demo').forEach(d=>{const kind=d.dataset.demo,stage=d.querySelector('.stage'),el=stage.firstElementChild,input=d.querySelector('[data-label]'),out=d.querySelector('.usage');
  const v={state:'default',mode:'light',dir:'ltr',size:'md',type:'text',req:'true',help:'true',icon:'false'};
  function draw(){stage.dataset.theme=v.mode;stage.dir=v.dir;if(kind==='input'){drawField(el,v,out);return}
    const off=v.state==='disabled',label=input.value||' ';el.disabled=off;
    if(off||v.state==='default')delete el.dataset.state;else el.dataset.state=v.state;
    el.querySelector('span').textContent=label;
    el.className='button button--primary button--'+v.size;out.textContent=`<Button hierarchy="Primary" size="${v.size}"${off?' disabled':''}>${label}</Button>`}
  d.querySelectorAll('[data-set]').forEach(b=>b.onclick=()=>{v[b.dataset.set]=b.dataset.val;d.querySelectorAll(`[data-set="${b.dataset.set}"]`).forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});
  if(input)input.oninput=draw;draw()});
