(function(){
var h=document.documentElement,menu=document.getElementById("menu"),burger=document.querySelector(".burger");
function setLang(l){h.dataset.lang=l;h.lang=l==="zh"?"zh-Hans":l;try{localStorage.setItem("imp-lang",l)}catch(e){}
document.querySelectorAll("[data-set]").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.set===l)});
document.querySelectorAll("option[data-en]").forEach(function(o){o.textContent=o.getAttribute("data-"+l)});
document.querySelectorAll(".err").forEach(function(e){e.textContent=""});}
document.querySelectorAll("[data-set]").forEach(function(b){b.onclick=function(){setLang(b.dataset.set)}});
setLang(h.dataset.lang);
burger.onclick=function(){var o=menu.classList.toggle("open");burger.setAttribute("aria-expanded",o)};
var f=document.getElementById("inquiry");if(!f)return;
var REQ={en:"Please complete this field.",zh:"请填写此项。",id:"Mohon isi bagian ini."},
CON={en:"Please tick to give consent.",zh:"请勾选同意。",id:"Mohon centang untuk menyetujui."},
BAD={en:"Enter a valid phone number or email address.",zh:"请输入有效的电话号码或电邮。",id:"Masukkan nomor telepon atau email yang valid."};
f.addEventListener("submit",function(ev){
ev.preventDefault();var l=h.dataset.lang,first=null;
[].forEach.call(f.elements,function(el){if(!el.name)return;var msg="",v=(el.value||"").trim();
if(el.type==="checkbox"){if(!el.checked)msg=CON[l]}else if(!v)msg=REQ[l];
else if(el.name==="contact"){var mail=/^\S+@\S+\.\S+$/.test(v),tel=/^\+?[\d\s\-()]{8,20}$/.test(v);
if(f.elements.channel.value==="Email"?!mail:!tel)msg=BAD[l]}
el.closest("label").querySelector(".err").textContent=msg;el.setAttribute("aria-invalid",!!msg);if(msg&&!first)first=el});
if(first){first.focus();return}
document.getElementById("sent").hidden=false;});
})();
(function(){
if(matchMedia("(prefers-reduced-motion: reduce)").matches){document.querySelectorAll("svg animateMotion").forEach(function(a){a.remove()});return}
if(!("IntersectionObserver" in window))return;
document.documentElement.classList.add("js");
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12});
document.querySelectorAll(".reveal").forEach(function(el){io.observe(el)});
})();
