(function(){
  if(window.top!==window.self)return;
  var URL="https://whatsapp.com/channel/0029VbEKMe8I7BeBmS7iPc0I",KEY="mp_jc_closed";
  function closed(){try{var t=+localStorage.getItem(KEY);return t&&Date.now()-t<864e5}catch(e){return false}}
  function remember(){try{localStorage.setItem(KEY,String(Date.now()))}catch(e){}}
  if(closed())return;
  setTimeout(function(){
    if(document.getElementById("mp-jc"))return;
    var b=document.createElement("div");b.id="mp-jc";b.setAttribute("role","complementary");b.setAttribute("aria-label","Join WhatsApp channel");
    b.style.cssText="position:fixed;left:0;right:0;bottom:0;z-index:9999;background:#0B2147;color:#fff;box-shadow:0 -4px 18px rgba(0,0,0,.25);border-top:3px solid #25D366;font:600 .95rem/1.35 Arial,sans-serif";
    b.innerHTML='<div style="max-width:1100px;margin:0 auto;padding:10px 14px;display:flex;align-items:center;gap:12px;flex-wrap:wrap"><span style="flex:1 1 220px"><b style="color:#FFD23C">Free live results on WhatsApp.</b> Join MP Solutions Election Desk: ward results, Parliament updates, analysis. Telugu + English.</span><a id="mp-jc-go" href="'+URL+'" target="_blank" rel="noopener" style="background:#25D366;color:#073B1C;text-decoration:none;padding:10px 18px;border-radius:8px;font-weight:800;white-space:nowrap">Join channel</a><button id="mp-jc-x" type="button" aria-label="Close" style="background:none;border:0;color:#fff;font-size:1.4rem;line-height:1;padding:4px 8px;cursor:pointer">&times;</button></div>';
    document.body.appendChild(b);
    var h=b.offsetHeight;document.body.style.paddingBottom=h+"px";
    document.getElementById("mp-jc-x").onclick=function(){b.remove();document.body.style.paddingBottom="";remember()};
    document.getElementById("mp-jc-go").onclick=function(){remember();try{if(typeof gtag==="function")gtag("event","join_channel_click",{location:"sticky_bar",page:location.pathname})}catch(e){}};
  },6000);
})();
