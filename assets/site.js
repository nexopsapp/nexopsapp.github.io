(function(){
 var root=document.documentElement,b=document.getElementById('mode');
 b.onclick=function(){root.classList.toggle('dark');try{localStorage.setItem('nx_site_mode',root.classList.contains('dark')?'dark':'light')}catch(e){}};
 var cta=document.getElementById('cta');
 if(cta&&/Windows/i.test(navigator.userAgent)){var w=cta.querySelector('[data-os=win]'),a=cta.querySelector('[data-os=apk]');cta.insertBefore(w,a);w.classList.remove('line');a.classList.add('line')}
 var figs=document.querySelectorAll('[data-fig]');
 if(figs.length&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(!es.some(function(e){return e.isIntersecting}))return;io.disconnect();var s=document.createElement('script');s.src='assets/figures.js?v=1';document.body.appendChild(s)},{rootMargin:'200px'});figs.forEach(function(f){io.observe(f)})}
 // Naya release aaye to version, size aur SHA256 khud taza
 var sp=document.querySelectorAll('[data-rel]');if(!sp.length||!window.fetch)return;
 fetch('version.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(d){sp.forEach(function(e){if(e.dataset.k==='ver')e.textContent=d.version})}).catch(function(){});
 fetch('https://api.github.com/repos/nexopsapp/nexopsapp.github.io/releases/latest').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){var by={};d.assets.forEach(function(x){by[x.name]=x});sp.forEach(function(e){var f=by[e.dataset.rel];if(!f)return;if(e.dataset.k==='size')e.textContent=Math.round(f.size/1e6)+' MB';if(e.dataset.k==='sha'&&f.digest)e.textContent=f.digest.replace('sha256:','')})}).catch(function(){});
})();
