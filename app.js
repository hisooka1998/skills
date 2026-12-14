const root=document.querySelector('main')
const e=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const store='<a class="primary" href="https://cstoree.com">ادخل سايبر ستور ↖</a>'
const art='<div class="art" aria-hidden="true"><i></i><i></i><i></i><img src="/favicon.svg" alt=""></div>'
const linkFor=slug=>slug==='majlis-al-mustasharin'?'/majlis-al-mustasharin/':'/?skill='+encodeURIComponent(slug)
const path=new URLSearchParams(location.search).get('skill')||location.pathname.replace(/^\/|\/$/g,'').replace(/index\.html$/,'').replace(/\/$/,'')
const url=x=>{const u=new URL(x);if(u.origin!=='https://github.com')throw Error();return e(u.href)}
function render(items){
if(!path){
root.innerHTML='<section class="intro"><small>CYBER STORE  /  SKILLS</small><h1>مهارات <em>الذكاء الاصطناعي</em></h1><p>مهارات مجانية من فريق سايبر ستور. اختار مهارتك وشوف شلون تستخدمها.</p></section><div class="catalog">'+items.map(s=>`<article class="hero">${art}<div><small>${e(s.subtitle)}</small><h2>${e(s.name)}</h2><p>${e(s.summary||s.description)}</p><a class="primary" href="${linkFor(s.slug)}">التفاصيل والتحميل ←</a></div></article>`).join('')+'</div>';return}
const s=items.find(x=>x.slug===path)
if(!s){root.innerHTML='<h1>الصفحة غير موجودة</h1><a href="/">رجوع للمكتبة</a>';return}
document.title=s.name+' | Cyber Store'
const chips=(arr,tag)=>arr.map(x=>'<'+tag+'>'+e(x)+'</'+tag+'>').join('')
root.innerHTML=`<a href="/">→ مكتبة المهارات</a><section class="hero detail">${art}<div><h1>${e(s.name)}</h1><small>${e(s.subtitle)}</small><p>${e(s.description)}</p>
<div class="actions"><a class="primary" id="get" href="${url(s.download)}">تحميل المهارة ZIP ↓</a><a href="${url(s.github)}">المصدر على GitHub ↖</a></div>
<div id="thanks" hidden role="status">شكراً لاختيارك المهارة!<div class="actions">${store}<button id="share">شارك المهارة</button></div><span id="status"></span></div></div></section>
<h2>المراحل</h2><section class="cards">${s.features.map(([title,desc],i)=>`<article><small>0${i+1}</small><h3>${e(title)}</h3><p>${e(desc)}</p></article>`).join('')}</section>
${s.advisors?.length?'<h2>المستشارين</h2><div class="chips">'+chips(s.advisors,'span')+'</div>':''}
<h2>الأوامر</h2><p>اضغط على الأمر حتى تنسخه.</p><div class="chips">${chips(s.commands,'button')}</div><div role="status" id="notice"></div>
<h2>التنصيب</h2>${Object.entries(s.install).map(([platform,steps])=>`<article class="install"><h3>${e(platform)}</h3><ol>${steps.map(x=>'<li>'+(x.startsWith('~/')?'<code>'+e(x)+'</code>':e(x))+'</li>').join('')}</ol></article>`).join('')}
<aside><strong>تنبيه</strong>${s.warnings.map(x=>'<p>'+e(x)+'</p>').join('')}</aside>`
const $=id=>document.getElementById(id)
$('get').onclick=()=>{$('thanks').hidden=false}
async function copy(t,id){try{await navigator.clipboard.writeText(t);$(id).textContent='تم النسخ ✓'}catch{$(id).textContent='انسخ يدوياً: '+t}}
document.querySelectorAll('.chips button').forEach(b=>b.onclick=()=>copy(b.textContent,'notice'))
$('share').onclick=async()=>{const link=location.origin+linkFor(s.slug);if(navigator.share)try{await navigator.share({title:s.name,url:link});return}catch(err){if(err.name==='AbortError')return}await copy(link,'status')}
}
fetch('/skills.json').then(r=>r.json()).then(render).catch(()=>root.textContent='تعذّر تحميل المهارات. حدّث الصفحة للمحاولة من جديد.')
