/* The ReadyMag page owns the address bar. Preserve its navigation and deep-link protocol. */
(() => {
  if (window.top === window) return;

  const hosts = new Set([
    "sanssecret.agency", "www.sanssecret.agency",
    "my.readymag.com", "readymag.com", "www.readymag.com", "readymag.website"
  ]);
  let parentOrigin;
  try {
    const referrer = new URL(document.referrer);
    if (referrer.origin === location.origin || (referrer.protocol === "https:" && hosts.has(referrer.hostname))) {
      parentOrigin = referrer.origin;
    }
  } catch {
    // A standalone preview may have an empty referrer. In that case, keep ordinary links.
  }
  if (!parentOrigin) return;

  document.documentElement.classList.add("embedded");
  function send(message) {
    window.parent.postMessage(message, parentOrigin);
  }

  function deepHash(url) {
    const params = new URLSearchParams(url.search);
    const hashParams = new URLSearchParams(url.hash.slice(1));
    const deep = new URLSearchParams();
    for (const key of ["m", "f", "t"]) {
      const value = params.get(key) || hashParams.get(key);
      if (value) deep.set(key, value);
    }
    return deep.size ? "#" + deep.toString() : url.hash;
  }

  document.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 ||
        event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;

    const anchor = event.target.closest?.("a[href]");
    if (!anchor || anchor.hasAttribute("download")) return;
    const href = anchor.getAttribute("href");
    if (href.startsWith("#")) return;

    if (/^mailto:/i.test(href)) {
      event.preventDefault();
      send({ss: "mail", href});
      return;
    }

    const url = new URL(href, location.href);
    const file = url.origin === location.origin && url.pathname.match(/\/([a-z0-9-]+)\.html$/);
    const declaredPage = anchor.dataset.page;
    const slug = typeof declaredPage === "string" ? declaredPage :
      file ? (file[1] === "index" ? "" : file[1]) : null;

    if (slug !== null && /^[a-z0-9-]*$/.test(slug)) {
      const hash = deepHash(url);
      if (file && url.pathname === location.pathname && hash && !/^#(?:m|f|t)=/.test(hash)) return;
      event.preventDefault();
      send({ss: "nav", slug, hash});
      return;
    }

    if (/^https?:/i.test(href) && url.origin !== location.origin) {
      anchor.target = "_blank";
      const rel = new Set(anchor.rel.split(/\s+/).filter(Boolean));
      rel.add("noopener");
      anchor.rel = [...rel].join(" ");
    }
  }, true);
})();
