# -*- coding: utf-8 -*-
# تشغيل: python3 tools/build_blog.py  (من داخل مجلد aman) لتوليد blog.html وصفحات المقالات وjs/blog-data.js
import re, json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
MONTHS = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
WA = "السلام عليكم، فريق أمان الرفع والنقل.&#10;قرأت مقال «{t}» وأرغب في الاستفسار وطلب عرض سعر.&#10;المدينة: …&#10;الموعد المطلوب: …"

# seed = ترتيب افتراضي للأكثر مشاهدة قبل بدء تسجيل مشاهدات الزوار
POSTS = [
 dict(slug="choose-crane", cat="الرافعات", date="2026-12-14", img="structure", seed=6,
  title="كيف تختار الرافعة المناسبة لمشروعك؟",
  excerpt="وزن الحمولة وارتفاع الرفع ومساحة الموقع ثلاثة عوامل تحسم اختيار الرافعة قبل التسعير.",
  body=[("ابدأ بالحمولة والمدى", ["حدّد وزن أثقل قطعة بدقة، ثم المسافة الأفقية بين مركز الرافعة ومكان تركيب القطعة. قدرة الرافعة تتناقص كلما زاد المدى، لذلك لا يكفي النظر إلى القدرة القصوى المكتوبة على الجهاز."]),
        ("راجع الموقع وأرضيته", ["مساحة الوصول وسعة الأرض وأسلاك الكهرباء القريبة كلها تؤثر في نوع الرافعة وطريقة تثبيتها. أرسل صورًا للموقع إن أمكن لتوفر وقت المعاينة."]),
        ("معلومات تسرّع العرض", [["وزن القطعة وأبعادها", "ارتفاع الرفع والمدى المطلوب", "مدة العمل والمدينة والموعد"], "بهذه البيانات يقترح الفريق الرافعة الأنسب ويحدد التوفر والتكلفة."])]),
 dict(slug="lifting-safety-checks", cat="السلامة", date="2026-12-10", img="yard", seed=5,
  title="فحوصات سريعة قبل أي عملية رفع",
  excerpt="قائمة مختصرة تساعد فريق الموقع على اكتشاف المشكلات قبل رفع الحمولة لا بعده.",
  body=[("افحص المعدة والملحقات", ["تأكد من سلامة الحبال والسلاسل والأحزمة والكلابات، وأن عليها بيانات الحمل الآمن. أي تلف أو تآكل ظاهر سبب كافٍ لاستبدال الملحق قبل الاستخدام."]),
        ("جهّز الموقع والفريق", [["تحديد منطقة الرفع ومنع مرور الأفراد تحتها", "تعيين شخص واحد لإعطاء الإشارات", "التأكد من وضوح الاتصال بين المشغل وفريق التثبيت"]]),
        ("ابدأ برفعة تجريبية", ["ارفع الحمولة مسافة قصيرة عن الأرض وتأكد من اتزانها وسلامة التثبيت قبل المتابعة. هذه قائمة عامة، ويبقى اتباع إجراءات السلامة المعتمدة في موقعك وتعليمات الجهة المشغّلة هو الأساس."])]),
 dict(slug="lowbed-or-flatbed", cat="النقل الثقيل", date="2026-12-07", img="haul", seed=4,
  title="متى تحتاج سطحة لوبد بدل السطحة العادية؟",
  excerpt="الارتفاع والوزن وطريقة التحميل تحدد نوع الشاحنة المناسبة لنقل المعدات الثقيلة.",
  body=[("السطحة العادية", ["مناسبة للحمولات المتوسطة والمواد المعبأة على منصات، وتتميز بسهولة التحميل من الجانب أو بالرافعة."]),
        ("اللوبد", ["منصتها منخفضة، فتناسب المعدات العالية والثقيلة مثل الحفارات والمعدات الإنشائية، وتساعد على البقاء ضمن ارتفاع الطريق المسموح. تحتاج عادة إلى منحدر تحميل ومساحة مناورة."]),
        ("كيف تقرر؟", [["أرسل نوع المعدة ووزنها وأبعادها", "حدّد موقعي التحميل والتسليم", "اذكر إن كان الطريق يتطلب تصاريح أو توقيتًا محددًا"], "والفريق يقترح الشاحنة المناسبة ويؤكد التوفر."])]),
 dict(slug="port-warehouse-handling", cat="المناولة", date="2026-12-03", img="port", seed=3,
  title="تنظيم المناولة في الموانئ والمستودعات",
  excerpt="تخطيط مسبق لترتيب الشحنات ومسارات الحركة يقلل التأخير ويرفع مستوى الأمان.",
  body=[("خطط قبل وصول الشحنة", ["اعرف أوزان الشحنات وأبعادها وترتيب تفريغها، وحدّد مكان التخزين المؤقت قبل بدء العمل حتى لا تتكدس المعدات في الممرات."]),
        ("فصل المسارات", ["افصل مسارات المشاة عن مسارات الرافعات الشوكية والشاحنات، وضع علامات واضحة وإضاءة كافية في أماكن التحميل."]),
        ("اختر المعدة الصحيحة", ["الرافعة الشوكية للمنصات داخل المستودع، والرافعات المتحركة للقطع الأثقل في الساحات. حدّد مع الفريق نوع الشحنة ليقترح الأنسب."])]),
 dict(slug="slings-chains-webbing", cat="معدات الرفع", date="2026-11-28", img="store", seed=2,
  title="حبال وسلاسل وأحزمة الرفع: الفرق وأماكن الاستخدام",
  excerpt="لكل ملحق رفع طبيعة استخدام تناسب نوع الحمولة وسطحها وظروف الموقع.",
  body=[("حبال الصلب", ["قوية ومناسبة للأحمال الثقيلة والاستخدام الشاق، لكنها تحتاج فحصًا منتظمًا للتآكل وتقطع الأسلاك."]),
        ("السلاسل", ["مناسبة للأسطح الخشنة والأجواء القاسية، وتتحمل الحرارة أكثر من الأحزمة. تُستخدم كثيرًا مع الرافعات اليدوية."]),
        ("الأحزمة", ["خفيفة وتحمي الأسطح الحساسة والمطلية من الخدش، لكنها تتضرر من الحواف الحادة، فتحتاج واقيات عند الزوايا."]),
        ("نصيحة عامة", ["اختر الملحق حسب الوزن وشكل الحمولة، وتأكد دائمًا من الحمل الآمن المسجل عليه قبل الاستخدام."])]),
 dict(slug="quote-details", cat="عروض الأسعار", date="2026-11-22", img="power", seed=1,
  title="ما المعلومات التي تسرّع عرض السعر لخدمة رفع؟",
  excerpt="كلما كانت بيانات الطلب أوضح، حصلت على عرض أدق وتوفر أسرع.",
  body=[("نوع العمل", ["اذكر إن كنت تحتاج رفعًا أو نقلًا أو مناولة، ونوع الحمولة مثل مولد أو خزان أو هيكل فولاذي."]),
        ("بيانات الحمولة والموقع", [["الوزن التقريبي والأبعاد", "مدينة الموقع وإمكانية وصول الشاحنات والرافعات", "الموعد المطلوب ومدة العمل المتوقعة"]]),
        ("أرسل طلبك", ["يمكنك إرسال هذه البيانات عبر نموذج الطلب أو واتساب، ثم يراجع الفريق التفاصيل ويشاركك عرض السعر. إرسال الرسالة لا يعني تأكيد الحجز."])]),
]
POSTS.sort(key=lambda p: p["date"], reverse=True)

def adate(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m)-1]} {y}".translate(AR)
def render_body(b):
    out = []
    for h, items in b:
        out.append(f"<h2>{h}</h2>")
        for it in items:
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in it) + "</ul>" if isinstance(it, list) else f"<p>{it}</p>")
    return "\n".join(out)
def text_of(p):
    return " ".join(p["body"] and [h + " " + " ".join(" ".join(i) if isinstance(i, list) else i for i in its) for h, its in p["body"]])
for p in POSTS:
    p["mins"] = str(max(2, math.ceil(len(text_of(p).split()) / 150))).translate(AR)
    p["adate"] = adate(p["date"])

# --- القالب من صفحة موجودة
tpl = open(os.path.join(ROOT, "projects.html"), encoding="utf-8").read()
cut = tpl.index('<main id="main">') + len('<main id="main">')
head, tail = tpl[:cut], tpl[tpl.index("</main>"):]
head = head.replace('<a href="projects.html" aria-current="page">', '<a href="projects.html">')
head = head.replace('<a href="blog.html">المدونة</a>', '<a href="blog.html" aria-current="page">المدونة</a>')
head = head.replace('<script defer src="js/main.js"></script>', '<script defer src="js/main.js"></script>\n    <script defer src="js/blog-data.js"></script>\n    <script defer src="js/blog.js"></script>')
CTA = tpl[tpl.index('<section class="cta">'):tpl.index("</main>")]
def page(title, desc, body_attr, main):
    h = re.sub(r"<title>.*?</title>", f"<title>{title} | أمان الرفع والنقل</title>", head, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + desc + m.group(2), h, flags=re.S)
    h = h.replace('<body data-page="projects">', f"<body {body_attr}>")
    return h + main + tail
def hero(img, crumbs, h1):
    return f'''
      <section class="inner">
        <img src="assets/{img}.webp" alt="" loading="eager" />
        <div class="container">
          <div class="crumb">{crumbs}</div>
          <h1>{h1}</h1>
        </div>
      </section>'''
CH = '\n            <i data-lucide="chevron-left" aria-hidden="true"></i>\n            '
HOME = '<a href="index.html">الرئيسية</a>'
def meta(p):
    return (f'<span class="meta"><i data-lucide="calendar" aria-hidden="true"></i>{p["adate"]}'
            f'<i data-lucide="clock" aria-hidden="true"></i>{p["mins"]} دقائق قراءة</span>')

cards = "\n".join(f'''            <article class="post-card" data-cat="{p["cat"]}">
              <a href="blog-{p["slug"]}.html">
                <div class="image"><img src="assets/{p["img"]}.webp" alt="{p["title"]}" loading="lazy" /></div>
                <div class="body">
                  <span class="cat">{p["cat"]}</span>
                  <h3>{p["title"]}</h3>
                  <p>{p["excerpt"]}</p>
                  {meta(p)}
                </div>
              </a>
            </article>''' for p in POSTS)
main = hero("yard", HOME + CH + "المدونة", "المدونة") + f'''
      <section class="block">
        <div class="container blog-layout">
          <div>
            <p id="filterinfo" class="filterinfo" hidden></p>
            <div class="grid blog-grid" id="posts">
{cards}
            </div>
            <div hidden id="noposts"><p>لا توجد مقالات مطابقة</p><a class="btn" href="blog.html">عرض كل المقالات</a></div>
          </div>
          <aside id="sidebar" class="sidebar" aria-label="الشريط الجانبي"></aside>
        </div>
      </section>
      ''' + CTA
open(os.path.join(ROOT, "blog.html"), "w", encoding="utf-8").write(
    page("المدونة", "مقالات ونصائح من أمان الرفع والنقل حول الرافعات والنقل الثقيل والمناولة وسلامة الرفع.", 'data-page="blog"', main))

for i, p in enumerate(POSTS):
    newer = POSTS[i-1] if i > 0 else None
    older = POSTS[i+1] if i < len(POSTS)-1 else None
    nav = ""
    if older: nav += f'<a href="blog-{older["slug"]}.html"><small>المقال السابق</small>{older["title"]}</a>'
    else: nav += "<span></span>"
    if newer: nav += f'<a class="next" href="blog-{newer["slug"]}.html"><small>المقال التالي</small>{newer["title"]}</a>'
    main = hero(p["img"], HOME + CH + '<a href="blog.html">المدونة</a>' + CH + p["cat"], p["title"]) + f'''
      <section class="block">
        <div class="container blog-layout">
          <article class="single">
            <div class="meta-row"><a class="cat" href="blog.html?cat={p["cat"]}">{p["cat"]}</a>{meta(p)}</div>
            <img class="cover" src="assets/{p["img"]}.webp" alt="{p["title"]}" loading="eager" />
            {render_body(p["body"])}
            <div class="post-cta">
              <div><h3>تحتاج خدمة رفع أو نقل؟</h3><p>أرسل تفاصيل طلبك ويتواصل معك الفريق بعرض مناسب.</p></div>
              <div class="actions">
                <a class="btn navy" data-wa="{WA.format(t=p["title"])}" target="_blank" rel="noopener" href="contact.html">واتساب</a>
                <a class="btn" href="quote.html">اطلب عرض سعر</a>
              </div>
            </div>
            <nav class="post-nav" aria-label="التنقل بين المقالات">{nav}</nav>
          </article>
          <aside id="sidebar" class="sidebar" aria-label="الشريط الجانبي"></aside>
        </div>
      </section>
      '''
    open(os.path.join(ROOT, f"blog-{p['slug']}.html"), "w", encoding="utf-8").write(
        page(p["title"], p["excerpt"], f'data-page="blog" data-post="{p["slug"]}"', main))

data = [dict(slug=p["slug"], title=p["title"], cat=p["cat"], date=p["date"], adate=p["adate"], img=p["img"], seed=p["seed"]) for p in POSTS]
open(os.path.join(ROOT, "js", "blog-data.js"), "w", encoding="utf-8").write(
    "// يُولَّد تلقائيًا بواسطة tools/build_blog.py\nwindow.BLOG_POSTS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
print("built", len(POSTS), "posts")
