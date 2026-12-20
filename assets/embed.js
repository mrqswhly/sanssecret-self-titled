/* Sans Secret Self-Titled: runs inside the Readymag page frame.
   Hands page links and mail links to the Readymag page, which owns the address bar. */
(()=>{
  if(window.top===window)return;
  document.documentElement.classList.add("embedded");
  const pages={"index.html":"","talent.html":"talent"};
  document.addEventListener("click",e=>{
    const a=e.target.closest("a[href]");if(!a)return;
    const h=a.getAttribute("href");
    if(a.dataset.page){e.preventDefault();parent.postMessage({ss:"nav",slug:a.dataset.page,hash:""},"*");return}
    if(/^mailto:/i.test(h)){e.preventDefault();parent.postMessage({ss:"mail",href:h},"*");return}
    if(/^https?:/i.test(h)){a.target="_blank";a.rel="noopener";return}
    const m=h.match(/^([a-z0-9-]+)\.html(#[\w=&-]*)?$/);
    if(m){e.preventDefault();parent.postMessage({ss:"nav",slug:m[1]==="index"?"":m[1],hash:m[2]||""},"*")}
  },true);
})();
