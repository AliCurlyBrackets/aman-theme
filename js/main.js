"use strict";
const $ = (selector) => document.querySelector(selector),
  $$ = (selector) => Array.from(document.querySelectorAll(selector));
const number = window.AMAN.whatsapp.replace(/\D/g, "");
const chatUrl = (text) => "https://wa.me/" + number + "?text=" + encodeURIComponent(text);
const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const params = new URLSearchParams(location.search);
const icons = () => window.lucide?.createIcons();
$$("[data-wa]").forEach((a) => {
  a.href = chatUrl(a.dataset.wa || "السلام عليكم، أود الاستفسار عن خدمات أمان الرفع والنقل.");
  a.title = "فتح المحادثة في واتساب";
});
$$("[data-tel]").forEach((a) => {
  a.href = "tel:+" + number;
  a.querySelector("bdi").textContent = "+" + number.replace(/^(\d{2})(\d{3})(\d{3})(\d{4})$/, "$1 $2 $3 $4");
});
const header = $("header"),
  menu = $("#menu");
function toggleMenu(open) {
  header.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", String(open));
}
menu.onclick = () => toggleMenu(!header.classList.contains("open"));
document.addEventListener("click", (event) => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") toggleMenu(false);
});
function updateHeader() {
  header.classList.toggle("stuck", scrollY > 32);
  $("#top").hidden = scrollY < 460;
}
window.addEventListener("scroll", updateHeader, { passive: true });
updateHeader();
$("#top").onclick = () => window.scrollTo(0, 0);
// شرائح الصفحة الرئيسية
if ($(".hero")) {
  const list = $$(".slide"),
    dots = $$("[data-slide]"),
    hero = $(".hero");
  let index = 0,
    enabled = !reduced,
    timer,
    touch;
  function start() {
    clearInterval(timer);
    if (enabled && !document.hidden) timer = setInterval(() => show(index + 1), 9000);
  }
  function show(n) {
    index = (n + list.length) % list.length;
    list.forEach((slide, i) => {
      slide.classList.toggle("active", index === i);
      slide.inert = index !== i;
      if (i === index) dots[i].setAttribute("aria-current", "true");
      else dots[i].removeAttribute("aria-current");
    });
    start();
  }
  function play() {
    $("#pause").innerHTML = '<i data-lucide="' + (enabled ? "pause" : "play") + '"></i>';
    $("#pause").setAttribute("aria-label", enabled ? "إيقاف العرض" : "تشغيل العرض");
    icons();
    start();
  }
  $("#pause").onclick = () => {
    enabled = !enabled;
    play();
  };
  dots.forEach((el, i) => (el.onclick = () => show(i)));
  $("#next").onclick = () => show(index + 1);
  $("#prev").onclick = () => show(index - 1);
  document.addEventListener("visibilitychange", start);
  hero.addEventListener("touchstart", (e) => (touch = e.touches[0].clientX), { passive: true });
  hero.addEventListener(
    "touchend",
    (e) => {
      const diff = e.changedTouches[0].clientX - touch;
      if (Math.abs(diff) > 58) show(index + (diff < 0 ? 1 : -1));
    },
    { passive: true },
  );
  hero.addEventListener("focusin", (e) => {
    if (e.target.closest(".slide")) clearInterval(timer);
  });
  hero.addEventListener("focusout", start);
  show(0);
  play();
}
icons();
// البحث في الكتالوج
function normal(v) {
  return v
    .normalize("NFKD")
    .toLowerCase()
    .replace(/[\u064b-\u065fـ]/g, "")
    .replace(/ة/g, "ه")
    .replace(/ى/g, "ي")
    .replace(/\s+/g, " ")
    .trim();
}
if ($(".filters")) {
  const search = $(".filters input"),
    buttons = $$("[data-category-button]"),
    cards = $$(".tile");
  let active = "";
  function filter() {
    let matched = 0;
    for (const btn of buttons) btn.setAttribute("aria-pressed", String(btn.dataset.categoryButton === active));
    for (const el of cards) {
      const match =
        (!active || active === el.dataset.category) &&
        normal(el.innerText + " " + el.dataset.category + " " + el.textContent).includes(normal(search.value));
      el.hidden = !match;
      if (match) {
        matched++;
        el.style.visibility = "visible";
      }
    }
    $("#empty").hidden = matched > 0;
    window.dispatchEvent(new Event("scroll"));
  }
  buttons.forEach(
    (b) =>
      (b.onclick = () => {
        active = b.dataset.categoryButton;
        filter();
      }),
  );
  search.oninput = filter;
  $("#reset").onclick = () => {
    search.value = "";
    active = "";
    filter();
    search.focus();
  };
}
// تجهيز رسالة محلية من النموذج دون إرسال تلقائي
if ($("#inquiry")) {
  const form = $("#inquiry"),
    fields = form.elements,
    statusBox = $("form [role=status]"),
    box = $("#fallback");
  const initialHint = statusBox.textContent;
  if (fields.namedItem("item")) {
    const opts = Array.from(fields.namedItem("item").options);
    if (opts.some((o) => o.value === params.get("item"))) fields.namedItem("item").value = params.get("item");
    fields.city.value = (params.get("city") || "").slice(0, 60);
    const now = new Date();
    fields.date.min = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }
  function message() {
    const val = (k) => fields.namedItem(k)?.value?.trim();
    return [
      "السلام عليكم، فريق أمان الرفع والنقل.",
      fields.namedItem("item") ? "أرغب في الحصول على عرض سعر." : "لدي استفسار عن خدماتكم.",
      "الاسم: " + val("client"),
      val("phone") && "الجوال: " + val("phone"),
      val("item") && "الطلب: " + fields.namedItem("item").selectedOptions[0].textContent,
      val("city") && "المدينة: " + val("city"),
      val("date") && "التاريخ: " + val("date"),
      val("notes") && "التفاصيل: " + val("notes"),
    ]
      .filter(Boolean)
      .join("\n");
  }
  form.addEventListener("input", () => {
    statusBox.textContent = initialHint;
    box.hidden = true;
    box.value = "";
  });
  form.onsubmit = (e) => {
    e.preventDefault();
    const url = chatUrl(message());
    const link = document.createElement("a");
    link.href = url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    document.body.append(link);
    link.click();
    link.remove();
    statusBox.textContent = "إذا لم يُفتح واتساب، يمكنك نسخ الرسالة والتواصل من رقم الهاتف المعروض.";
  };
  $("#copy").onclick = async () => {
    if (!form.reportValidity()) return;
    const draft = message();
    try {
      await navigator.clipboard.writeText(draft);
      statusBox.textContent = "تم نسخ الرسالة.";
    } catch {
      box.hidden = false;
      box.value = draft;
      box.focus();
      box.select();
      statusBox.textContent = "حدّد النص وانسخه يدويًا.";
    }
  };
}
// حركات دخول الأقسام
if (window.WOW && !reduced) {
  const nodes = $$(
    ".heading,.tile,.intro>div,.steps>div,.coverage>div,.ribbon .container>div,.foot>div,.sectors>div,.details>div,.request>*,.cta .container",
  );
  nodes.forEach((el, i) => {
    el.classList.add("wow", "reveal");
    if (el.parentElement.matches(".grid,.steps,.foot,.sectors"))
      el.dataset.wowDelay = ([...el.parentElement.children].indexOf(el) % 3) * 0.07 + "s";
  });
  try {
    new WOW({ live: false, mobile: true, offset: 0 }).init();
  } catch {
    nodes.forEach((el) => {
      el.classList.remove("reveal");
      el.style.visibility = "visible";
    });
  }
  document.addEventListener("focusin", (e) => {
    const el = e.target.closest(".wow");
    if (el) el.style.visibility = "visible";
  });
}
