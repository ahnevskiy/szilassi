// Embedded verbatim in the offline pages by tools/localization.py.
const szLocale = (() => {
  const page = new URL(location.href);
  const en = page.searchParams.get("lang") !== "ru";
  document.documentElement.lang = en ? "en" : "ru";
  const words = JSON.parse(document.getElementById("english-text").textContent);
  function t(s) {
    if (!en) return s;
    const key = s.trim();
    if (Object.hasOwn(words, key)) return s.replace(key, () => words[key]);
    if (/^[\d\s,–%]+%$/.test(key)) return s.replace(/(\d),(\d)/g, "$1.$2");
    return s;
  }
  function translate(root) {
    const texts = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (texts.nextNode()) {
      const node = texts.currentNode;
      if (node.parentElement?.matches("script,style,noscript")) continue;
      const translated = t(node.data);
      if (translated !== node.data) node.data = translated;
    }
    for (const el of root.querySelectorAll("[aria-label],[title],[placeholder],[alt]")) {
      for (const attr of ["aria-label","title","placeholder","alt"]) {
        if (el.hasAttribute(attr)) el.setAttribute(attr, t(el.getAttribute(attr)));
      }
    }
    for (const template of root.querySelectorAll("template")) translate(template.content);
  }
  if (en) translate(document);
  const toggle = document.getElementById("language");
  toggle.textContent = en ? "Русский" : "English";
  toggle.lang = toggle.hreflang = en ? "ru" : "en";
  function updateLink() {
    const target = new URL(location.href);
    target.searchParams.set("lang", toggle.hreflang);
    toggle.href = target.href;
  }
  updateLink();
  addEventListener("hashchange", updateLink);
  // Some viewers change the fragment with history.replaceState.
  toggle.addEventListener("click", updateLink);
  function target(path) {
    if (!path || /^(?:[a-z]+:|#|\/)/i.test(path)) return path;
    if (/\.html(?:#|$)/.test(path)) {
      return en ? path : path.replace(/\.html(?=#|$)/, ".html?lang=ru");
    }
    if (!en) {
      if (/^(research-overview|blind-results|generator-results)\.md$/.test(path)) return path.replace(".md", ".ru.md");
      return path.replace(/^\.\.\/README\.md$/, "../README.ru.md");
    }
    if (/^\.\.\/experiments\/.*\/README\.md$/.test(path)) return path.replace(/\.md$/, ".en.md");
    if (/^(?:\d\d-|publications\/|blind\.md|blind-gpu\.md|search-(?:profiles|rules)\.md|reproduce\.md|history\.md)/.test(path)) return "en/" + path;
    return path;
  }
  for (const link of document.querySelectorAll("a[href]:not(#language)")) {
    const href = link.getAttribute("href");
    if (target(href) !== href) link.setAttribute("href", target(href));
  }
  return {en, t, target, region: en ? "en-US" : "ru-RU", decimal: en ? "." : ","};
})();
