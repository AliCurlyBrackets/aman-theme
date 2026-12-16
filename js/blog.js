"use strict";
(() => {
  const posts = window.BLOG_POSTS || [],
    box = document.getElementById("sidebar"),
    current = document.body.dataset.post,
    KEY = "aman_views_v1";
  let views = {};
  try {
    views = JSON.parse(localStorage.getItem(KEY) || "{}");
    // تسجيل مشاهدة واحدة لكل جلسة (على هذا المتصفح فقط)
    if (current && !sessionStorage.getItem("seen_" + current)) {
      sessionStorage.setItem("seen_" + current, "1");
      views[current] = (views[current] || 0) + 1;
      localStorage.setItem(KEY, JSON.stringify(views));
    }
  } catch {}
  const score = (p) => p.seed + (views[p.slug] || 0);
  const popular = [...posts].sort((a, b) => score(b) - score(a)).slice(0, 4);
  const latest = [...posts].sort((a, b) => b.date.localeCompare(a.date)).slice(0, 4);
  const cats = {};
  posts.forEach((p) => (cats[p.cat] = (cats[p.cat] || 0) + 1));
  const num = (n) => String(n).replace(/\d/g, (d) => "٠١٢٣٤٥٦٧٨٩"[d]);
  const mini = (p, i) =>
    `<a class="mini" href="blog-${p.slug}.html"><span class="thumb"><img src="assets/${p.img}.webp" alt="" loading="lazy" />${
      i === undefined ? "" : `<b>${num(i + 1)}</b>`
    }</span><span><h4>${p.title}</h4><small>${p.adate}</small></span></a>`;
  if (box) {
    box.innerHTML = `
      <div class="widget"><h3>بحث في المدونة</h3>
        <form action="blog.html" role="search"><input type="search" name="q" placeholder="ابحث عن مقال" aria-label="بحث في المدونة" /><button aria-label="بحث"><i data-lucide="search" aria-hidden="true"></i></button></form></div>
      <div class="widget"><h3>التصنيفات</h3><div class="cats">${Object.keys(cats)
        .map((c) => `<a href="blog.html?cat=${encodeURIComponent(c)}"><span>${c}</span><bdi>${num(cats[c])}</bdi></a>`)
        .join("")}</div></div>
      <div class="widget"><h3>الأكثر مشاهدة</h3>${popular.map(mini).join("")}</div>
      <div class="widget"><h3>أحدث المقالات</h3>${latest.map((p) => mini(p)).join("")}</div>
      <div class="widget cta-w"><h3>تحتاج رافعة أو نقل؟</h3><p>أرسل تفاصيل مشروعك واحصل على عرض سعر.</p><a class="btn" href="quote.html">اطلب عرض سعر</a></div>`;
    window.lucide?.createIcons();
  }
  // تصفية صفحة المدونة حسب ?cat= و ?q=
  const list = document.getElementById("posts");
  if (list) {
    const params = new URLSearchParams(location.search),
      cat = params.get("cat") || "",
      q = (params.get("q") || "").trim().toLowerCase();
    if (cat || q) {
      let n = 0;
      list.querySelectorAll(".post-card").forEach((el) => {
        const ok = (!cat || el.dataset.cat === cat) && (!q || el.textContent.toLowerCase().includes(q));
        el.hidden = !ok;
        if (ok) n++;
      });
      const info = document.getElementById("filterinfo");
      info.textContent = (cat ? "التصنيف: " + cat : "") + (cat && q ? " · " : "") + (q ? "نتائج البحث عن: " + q : "");
      info.hidden = false;
      document.getElementById("noposts").hidden = n > 0;
    }
  }
})();
