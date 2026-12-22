(function(){var l="en";try{var q=new URLSearchParams(location.search).get("lang");l=q||localStorage.getItem("imp-lang")||"en"}catch(e){}
if(["en","zh","id"].indexOf(l)<0)l="en";var h=document.documentElement;h.dataset.lang=l;h.lang=l==="zh"?"zh-Hans":l;})();
