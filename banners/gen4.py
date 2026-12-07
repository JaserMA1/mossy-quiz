"""Mossy Matcha homepage banners for Raed (Plus): cream cards on the Raed page colour."""
import os
A = 'file:///home/claude/b4/a/'
PAGE = '#f9fafb'
F, CO, PK, LP, GR, LG, CR, KR, SOFT = '#0F3D2E', '#FF7F7A', '#FFBDBD', '#FFDCD6', '#A7C957', '#DCE8B0', '#F3E7D3', '#EADBC2', '#FBF5EA'
AR = {'cloud': 'ناعمة وكريمية', 'grove': 'عطرية ويومية', 'wild': 'غنية وواضحة'}
TONE = {'cloud': (LP, F), 'grove': (LG, F), 'wild': (F, CR)}
ids = ['cloud', 'grove', 'wild']
N = lambda k: k.capitalize()
QUIZ = 'https://jaserma1.github.io/mossy-quiz/'

ff = ''.join(f"@font-face{{font-family:'B';src:url({A}baloo-bhaijaan-2-{s}-{w}-normal.woff2) format('woff2');font-weight:{w};"
             f"unicode-range:{'U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E,U+2010-2011,U+204F,U+2E41' if s=='arabic' else 'U+0000-00FF,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212'}}}"
             for s in ['arabic', 'latin'] for w in [500, 600, 700, 800])
ff += f"@font-face{{font-family:'K';src:url({A}kaushan-script-latin-400-normal.woff2) format('woff2')}}"

css = ff + f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#999}}
.fr{{position:relative;overflow:hidden;background:{PAGE};color:{F};direction:rtl;font-family:'B',sans-serif;line-height:1.5;margin:0 auto 30px}}
.cd{{position:absolute;inset:0;border-radius:48px;overflow:hidden}}
h1,h2,h3{{font-weight:800;line-height:1.12}}
.k{{font-family:'K',cursive;font-weight:400}}
.pill{{display:inline-block;background:{GR};color:{F};border-radius:99px;padding:7px 24px;font:800 17px/1.5 'B';letter-spacing:.12em;direction:ltr}}
.btn{{display:inline-flex;align-items:center;gap:12px;border-radius:99px;padding:18px 38px;font-weight:800;font-size:25px;background:{F};color:{CR};white-space:nowrap}}
.btn.c{{background:{CO};color:{F}}} .btn.o{{background:none;box-shadow:inset 0 0 0 3px {F};color:{F}}}
.o{{position:absolute;border-radius:50%}}
.leaf{{position:absolute;border-radius:100% 0 100% 0}}
.tin{{position:absolute;filter:drop-shadow(0 26px 30px rgba(15,61,46,.22))}}
.sp{{position:absolute;font-size:40px;color:{CO};font-weight:800}}
.scal{{position:absolute;inset-inline:0;height:46px;background:radial-gradient(ellipse 60px 40px at 50% 100%,var(--c) 98%,#0000 100%) 0 0/120px 46px repeat-x}}
.chip{{display:inline-flex;align-items:center;gap:10px;border-radius:99px;padding:10px 22px;font-weight:700;font-size:22px}}
.tag{{display:inline-block;border-radius:99px;padding:9px 22px;font-weight:700;font-size:22px;margin:6px;background:#fff;border:2px dashed #CDBF9F;color:#8A7C62;position:relative}}
.tag:after{{content:'';position:absolute;inset-inline:12px;top:50%;height:3px;background:{CO};transform:rotate(-6deg);border-radius:3px}}
.num{{display:grid;place-items:center;width:62px;height:62px;border-radius:50%;font-weight:800;font-size:30px;flex:none}}
.bar{{height:16px;border-radius:99px;background:#0f3d2e1a;position:relative;overflow:hidden}}
.bar i{{position:absolute;inset-block:0;right:0;border-radius:99px}}
.wc{{background:#fff;border-radius:34px;box-shadow:0 10px 30px rgba(15,61,46,.06)}}
'''

def tin(k, x, y, w, rot=0, z=1):
    return f'<img class="tin" src="{A}{k}-tin-raw.png" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}">'

def leaf(x, y, w, rot, c=GR, op=1):
    return f'<div class="leaf" style="left:{x}px;top:{y}px;width:{w}px;height:{w//2}px;background:{c};transform:rotate({rot}deg);opacity:{op}"></div>'

def orb(x, y, d, c, op=1):
    return f'<div class="o" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;background:{c};opacity:{op}"></div>'

frames = {}
def fr(fid, w, h, inner, bg=CR, inset=0):
    frames[fid] = (w, h, f'<div class="fr" id="{fid}" style="width:{w}px;height:{h}px"><div class="cd" style="background:{bg};inset:{inset}px">{inner}</div></div>')

# ================= HERO SLIDES =================
def trio(x, y, s=1.0):
    return (orb(x+40*s, y+30*s, int(500*s), PK) + orb(x+0, y+0, int(140*s), CO) +
            leaf(int(x+470*s), int(y+20*s), int(120*s), -25) + leaf(int(x+500*s), int(y+420*s), int(100*s), 35, LG) +
            tin('cloud', int(x-10*s), int(y+170*s), int(250*s), -9) + tin('wild', int(x+340*s), int(y+170*s), int(250*s), 9) +
            tin('grove', int(x+150*s), int(y+70*s), int(290*s), 0, 2))

def s1(m=False):
    if not m:
        inner = (trio(110, 110) +
                 f'<div style="position:absolute;right:110px;top:130px;width:600px"><span class="pill">GOOD ENERGY GROWS HERE.</span>'
                 f'<h1 style="font-size:100px;margin:24px 0 20px">طاقة جميلة<br>تبدأ من هنا.</h1>'
                 f'<p style="font-size:28px;color:#2b5546">ماتشا يابانية فاخرة بثلاث شخصيات: ناعمة، ومتوازنة، وغنية.</p>'
                 f'<div style="margin-top:36px;display:flex;gap:16px"><span class="btn c">تسوّق الماتشا ←</span></div></div>'
                 f'<div class="scal" style="--c:{F};bottom:0"></div>')
        return fr('s1-d', 1440, 760, inner)
    inner = (f'<div style="position:absolute;inset-inline:40px;top:70px;text-align:center"><span class="pill" style="font-size:15px">GOOD ENERGY GROWS HERE.</span>'
             f'<h1 style="font-size:84px;margin:22px 0 14px">طاقة جميلة<br>تبدأ من هنا.</h1>'
             f'<p style="font-size:28px;color:#2b5546">ماتشا يابانية فاخرة بثلاث شخصيات.</p>'
             f'<div style="margin-top:26px"><span class="btn c">تسوّق الماتشا ←</span></div></div>' + trio(110, 520, 0.92) +
             f'<div class="scal" style="--c:{F};bottom:0"></div>')
    return fr('s1-m', 750, 1000, inner)

def s2(m=False):
    chips = ''.join(f'<span class="chip" style="background:{TONE[k][0]};color:{TONE[k][1]}"><b class="k" style="font-size:26px">{N(k)}</b> {AR[k]}</span>' for k in ids)
    img = lambda x, y, w, h: (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:50% 50% 44px 44px;overflow:hidden;box-shadow:0 30px 50px rgba(15,61,46,.18)">'
                              f'<img src="{A}powder_new.png" style="width:100%;height:100%;object-fit:cover"></div>')
    head = ('<span class="pill">100% JAPANESE MATCHA</span><h1 style="font-size:{s}px;margin:22px 0 16px">ماتشا يابانية فاخرة.<br>بدون مسميات تحيّر.</h1>'
            '<p style="font-size:{p}px;color:#2b5546">ما نبيع لك «درجة أولى» و«احتفالية». نقول لك وش طعمها، وأنت تختار.</p>')
    if not m:
        inner = (orb(80, 80, 560, LG) + img(150, 110, 440, 560) + leaf(540, 90, 130, -30) + orb(110, 560, 120, CO) +
                 f'<div class="sp" style="left:620px;top:520px">✳</div>'
                 f'<div style="position:absolute;right:100px;top:130px;width:700px">{head.format(s=74,p=26)}'
                 f'<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:30px">{chips}</div></div>')
        return fr('s2-d', 1440, 760, inner, bg=SOFT)
    inner = (f'<div style="position:absolute;inset-inline:40px;top:60px;text-align:center">{head.format(s=70,p=26)}'
             f'<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-top:22px">{chips}</div></div>' +
             orb(170, 600, 420, LG) + img(225, 600, 300, 380) + orb(150, 820, 100, CO) + leaf(510, 590, 100, -30))
    return fr('s2-m', 750, 1000, inner, bg=SOFT)

def s3(m=False):
    qs = ['كيف تشرب الماتشا غالبًا؟', 'أي طعم يعجبك أكثر؟', 'كيف تحب طعم الماتشا؟']
    cards = lambda w, fs: ''.join(f'<div class="wc" style="display:flex;align-items:center;gap:18px;padding:18px 24px;width:{w}px;margin-top:14px;transform:rotate({[-2,1.5,-1][i]}deg)">'
                                  f'<span class="num" style="background:{[CO,GR,PK][i]};width:52px;height:52px;font-size:26px">{"١٢٣"[i]}</span>'
                                  f'<b style="font-size:{fs}px">{q}</b></div>' for i, q in enumerate(qs))
    head = ('<span class="pill" style="background:{c}">FIND YOUR MOSSY</span><h1 style="font-size:{s}px;margin:20px 0 14px">ما تدري وش تبي؟</h1>'
            '<p style="font-size:{p}px">عادي. جاوب على ٣ أسئلة بسيطة، ونقول لك أي ماتشا تناسب ذوقك.</p>')
    if not m:
        inner = (orb(-80, -80, 300, CO, .35) + orb(1180, 560, 300, GR, .5) +
                 f'<div style="position:absolute;right:90px;top:180px;width:640px">{head.format(c="#fff",s=88,p=26)}'
                 f'<div style="margin-top:34px"><span class="btn">ابدأ الاختبار ←</span></div></div>'
                 f'<div style="position:absolute;left:80px;top:200px">{cards(500,27)}</div>'
                 f'<div class="sp" style="left:600px;top:150px;color:{F}">✳</div>')
        return fr('s3-d', 1440, 760, inner, bg=PK)
    inner = (orb(-80, -80, 260, CO, .35) + orb(520, 820, 300, GR, .5) +
             f'<div style="position:absolute;inset-inline:40px;top:80px;text-align:center">{head.format(c="#fff",s=84,p=27)}</div>'
             f'<div style="position:absolute;left:75px;top:430px">{cards(600,28)}</div>'
             f'<div style="position:absolute;inset-inline:0;top:820px;text-align:center"><span class="btn">ابدأ الاختبار ←</span></div>')
    return fr('s3-m', 750, 1000, inner, bg=PK)

for f in (s1, s2, s3):
    f(); f(True)

# ================= WHY =================
tags = ['درجة أولى', 'احتفالية', 'فاخرة', 'Ceremonial', 'Premium', 'Culinary']
pts = [('ماتشا يابانية فاخرة', 'الثلاثة 100% يابانية، من شيزوكا وياميه وأوجي.', GR, '❦'),
       ('ثلاث أسماء بس', 'Cloud وGrove وWild، بدل مسميات ما لها معيار.', CO, '≡'),
       ('شرح تحت كل منتج', 'الطعم، ولمن يناسب، ومع وش يحلى.', PK, 'i'),
       ('اختبار ذوق', '٣ أسئلة، وتعرف أي ماتشا تناسبك.', LG, '✓')]
def why_parts(m):
    w = 600 if m else 560
    tg = ''.join(f'<span class="tag">{t}</span>' for t in tags)
    left = (f'<div class="wc" style="width:{w}px;padding:36px;position:relative;min-height:330px">'
            f'<h3 style="font-size:34px;margin-bottom:16px">المسميات المعتادة</h3><div style="margin:-6px">{tg}</div>'
            f'<div style="position:absolute;left:30px;bottom:6px;font-size:120px;font-weight:800;color:{CO};line-height:1">؟</div></div>')
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:16px;background:{TONE[k][0]};color:{TONE[k][1]};border-radius:24px;padding:10px 20px;margin-top:12px">'
                   f'<img src="{A}{k}-tin-raw.png" style="width:56px"><b class="k" style="font-size:32px">{N(k)}</b><span style="font-size:23px;font-weight:700">{AR[k]}</span></div>' for k in ids)
    right = (f'<div style="width:{w}px;padding:36px;border-radius:34px;background:{GR};position:relative;overflow:hidden;min-height:330px">{orb(-60,-80,200,CO,.3)}'
             f'<h3 style="font-size:34px;position:relative">مع موسي، أبسط</h3><div style="position:relative">{rows}</div></div>')
    pt = lambda wd: ''.join(f'<div class="wc" style="padding:26px;width:{wd}px"><span class="num" style="background:{c}">{ic}</span>'
                            f'<h3 style="font-size:27px;margin:14px 0 6px">{t}</h3><p style="font-size:21px;color:#2b5546">{d}</p></div>' for t, d, c, ic in pts)
    head = lambda s, p: (f'<span class="pill">WHY MOSSY</span><h2 style="font-size:{s}px;margin:16px 0 12px">كل ماتشا عندنا يابانية فاخرة.<br>الفرق في الطعم، مو في الاسم.</h2>'
                         f'<p style="font-size:{p}px;color:#2b5546;max-width:860px;margin:auto">عالم الماتشا مليان درجات ومسميات ما لها معيار موحّد. فاخترنا نوصف لك المذاق نفسه بثلاث أسماء بسيطة.</p>')
    return left, right, pt, head
def why():
    l, r, pt, head = why_parts(False)
    inner = (orb(1250, -60, 240, PK, .7) + leaf(60, 60, 120, -20) +
             f'<div style="position:absolute;inset-inline:0;top:56px;text-align:center">{head(62,24)}</div>'
             f'<div style="position:absolute;inset-inline:0;top:330px;display:flex;gap:28px;justify-content:center">{l}{r}</div>')
    fr('why-d', 1440, 760, inner)
    inner2 = (f'<div style="position:absolute;inset-inline:0;top:50px;text-align:center"><h2 style="font-size:52px">وش يميّز موسي؟</h2></div>'
              f'<div style="position:absolute;inset-inline:0;top:150px;display:flex;gap:20px;justify-content:center">{pt(290)}</div>')
    fr('pts-d', 1440, 470, inner2)
    l, r, pt, head = why_parts(True)
    fr('why-m1', 750, 780, f'<div style="position:absolute;inset-inline:40px;top:60px;text-align:center">{head(54,24)}</div>'
       f'<div style="position:absolute;left:75px;top:390px">{l}</div>' + orb(620, 680, 160, PK, .7))
    fr('why-m2', 750, 680, f'<div style="position:absolute;left:75px;top:50px">{r}</div>'
       f'<div style="position:absolute;inset-inline:0;top:470px;text-align:center"><h2 style="font-size:50px">وش يميّز موسي؟</h2></div>'
       f'<div style="position:absolute;left:55px;top:560px;display:grid;grid-template-columns:310px 310px;gap:20px">{pt(310)[:pt(310).find("</div></div>",0)]}</div>'
       if False else
       f'<div style="position:absolute;left:75px;top:50px">{r}</div>'
       f'<div style="position:absolute;inset-inline:0;top:480px;text-align:center"><h2 style="font-size:50px">وش يميّز موسي؟</h2>'
       f'<p style="font-size:24px;color:#2b5546;margin-top:8px">أربعة أشياء تخلي اختيارك أسهل.</p></div>' + leaf(60, 520, 110, -20) + orb(600, 600, 120, CO, .5))
    fr('why-m3', 750, 600, f'<div style="position:absolute;left:45px;top:50px;display:grid;grid-template-columns:320px 320px;gap:20px">{pt(320)}</div>')
why()

# ================= QUIZ HEADER + TASTE CARDS =================
def qh(m=False):
    if not m:
        inner = (orb(1180, -80, 220, CO, .45) + orb(100, 170, 160, GR, .6) +
                 f'<div style="position:absolute;inset-inline:0;top:62px;text-align:center"><h2 style="font-size:72px">ما تدري وش تبي؟</h2>'
                 f'<p style="font-size:26px;margin-top:8px">اختر الوصف اللي يشبه ذوقك تحت، أو جاوب على الاختبار الكامل.</p>'
                 f'<div style="margin-top:22px"><span class="btn">ابدأ الاختبار ←</span></div></div>')
        return fr('qh-d', 1440, 400, inner, bg=PK)
    inner = (orb(540, -70, 220, CO, .45) + orb(-40, 420, 160, GR, .6) +
             f'<div style="position:absolute;inset-inline:40px;top:70px;text-align:center"><h2 style="font-size:66px">ما تدري وش تبي؟</h2>'
             f'<p style="font-size:26px;margin-top:10px">اختر الوصف اللي يشبه ذوقك، أو جاوب على الاختبار الكامل.</p>'
             f'<div style="margin-top:26px"><span class="btn">ابدأ الاختبار ←</span></div></div>')
    return fr('qh-m', 750, 560, inner, bg=PK)
qh(); qh(True)
QC = {'cloud': ('أول مرة تجربها، أو تحب الطعم الناعم؟', 'تبيها ناعمة<br>وحلوة، بدون مرارة'),
      'grove': ('تشربها لاتيه كل يوم؟', 'تحب ريحة عطرية<br>تبان مع الحليب'),
      'wild': ('تضيف سيرب أو نكهات؟', 'تبي طعم ماتشا<br>غني وواضح')}
for k in ids:
    tn, tx = TONE[k]
    inner = (orb(-60, 330, 340, CO if k != 'grove' else GR, .35 if k != 'wild' else .25) + leaf(330, 60, 90, -20, GR if k != 'grove' else '#fff', .9) +
             tin(k, 30, 120, 330, -6) +
             f'<div style="position:absolute;right:50px;top:110px;width:470px;color:{tx}"><p style="font-size:26px;font-weight:700;opacity:.85">{QC[k][0]}</p>'
             f'<h3 style="font-size:56px;margin:12px 0 28px">{QC[k][1]}</h3>'
             f'<span class="btn" style="background:{tx};color:{tn}"><b class="k" style="font-size:28px;font-weight:400">{N(k)}</b> · {AR[k]} ←</span></div>')
    fr(f'q-{k}', 900, 600, inner, bg=tn)

# ================= TASTE GUIDE =================
LV = {'cloud': (1, 1), 'grove': (2, 2), 'wild': (3, 1)}
LVW = {'cloud': ('خفيف', 'قليلة جدًا'), 'grove': ('متوسط', 'خفيفة'), 'wild': ('غني', 'قليلة')}
STAR = {'cloud': 'حلاوة طبيعية وملمس كريمي', 'grove': 'ريحة عطرية بلمسة مكسرات', 'wild': 'طعم يبقى واضح مع السيرب والنكهات'}
BEST = {'cloud': 'أول تجربة، ولاتيه ناعم', 'grove': 'لاتيه يومي بالحليب', 'wild': 'لاتيه بسيرب أو حليب بنكهة'}
def meter(n, tx, hot=False, k='cloud'):
    off = '#ffffff30' if k == 'wild' else '#0f3d2e1f'
    return ''.join(f'<i style="display:inline-block;width:30px;height:12px;border-radius:99px;margin-inline-start:5px;background:{(CO if hot else tx) if j < n else off}"></i>' for j in range(3))
def grow(label, val, word, tx, hot, k, fs=20):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px;font-size:{fs}px;font-weight:700">'
            f'<span>{label} <em style="font-style:normal;opacity:.7;font-weight:600">· {word}</em></span><span>{meter(val, tx, hot, k)}</span></div>')
def gbox(k, w):
    tn, tx = TONE[k]
    p, b = LV[k]; pw, bw = LVW[k]
    return (f'<div style="background:{tn};color:{tx};border-radius:36px;padding:28px 30px;width:{w}px;position:relative;overflow:hidden">'
            f'<img src="{A}{k}-tin-raw.png" style="position:absolute;left:16px;top:12px;width:96px">'
            f'<h3 class="k" style="font-size:54px;font-weight:400">{N(k)}</h3><p style="font-size:23px;font-weight:700;opacity:.85">{AR[k]}</p>'
            f'{grow("حضور طعم الماتشا", p, pw, tx, False, k)}{grow("المرارة", b, bw, tx, True, k)}'
            f'<div style="margin-top:18px;background:{"#ffffff1a" if k=="wild" else "#ffffff99"};border-radius:22px;padding:14px 18px;font-size:21px">'
            f'<b>الأبرز فيها:</b> {STAR[k]}<br><b>نقترحها لـ:</b> {BEST[k]}</div></div>')
def guide():
    head = lambda s: (f'<span class="pill">TASTE GUIDE</span><h2 style="font-size:{s}px;margin:16px 0 10px">دليل المذاق</h2>'
                      f'<p style="font-size:24px;color:#2b5546">قارن بين الثلاثة بنظرة وحدة، واختر اللي يشبه ذوقك.</p>')
    fr('guide-d', 1440, 720, leaf(1260, 60, 120, 20) + orb(60, 580, 200, PK, .6) +
       f'<div style="position:absolute;inset-inline:0;top:56px;text-align:center">{head(62)}</div>'
       f'<div style="position:absolute;inset-inline:0;top:290px;display:flex;gap:26px;justify-content:center">{"".join(gbox(k,420) for k in ids)}</div>')
    fr('guide-m1', 750, 1000, f'<div style="position:absolute;inset-inline:40px;top:56px;text-align:center">{head(60)}</div>'
       f'<div style="position:absolute;left:55px;top:300px;display:flex;flex-direction:column;gap:20px">{gbox("cloud",640)}{gbox("grove",640)}</div>')
    fr('guide-m2', 750, 470, f'<div style="position:absolute;left:55px;top:30px">{gbox("wild",640)}</div>')
guide()

# ================= PREP =================
steps = [('انخلها', '٤ جم ماتشا، يعني ملعقة صغيرة، عشان ما تتكتل.', CO),
         ('اخفقها', 'مع ٤٠ مل ماء حرارته ٦٥–٧٥°م لين تصير رغوة.', GR),
         ('اسكبها', 'على ١٢٠ مل حليب مع ثلج. وصار لاتيهك جاهز.', PK)]
ICON = ['<svg viewBox="0 0 80 80" width="74" height="74"><ellipse cx="40" cy="28" rx="28" ry="9" fill="none" stroke="#0F3D2E" stroke-width="5"/><path d="M12 28 L28 58 H52 L68 28" fill="none" stroke="#0F3D2E" stroke-width="5" stroke-linejoin="round"/><g fill="#6B8F3E"><circle cx="34" cy="68" r="4"/><circle cx="43" cy="74" r="4"/><circle cx="49" cy="66" r="4"/></g></svg>',
        '<svg viewBox="0 0 80 80" width="74" height="74"><path d="M40 6 V36" stroke="#0F3D2E" stroke-width="6" stroke-linecap="round"/><path d="M22 36 Q22 74 40 74 Q58 74 58 36 Z" fill="none" stroke="#0F3D2E" stroke-width="5"/><path d="M31 42 V64 M40 42 V68 M49 42 V64" stroke="#0F3D2E" stroke-width="3"/></svg>',
        '<svg viewBox="0 0 80 80" width="74" height="74"><path d="M16 18 H64 L58 74 H22 Z" fill="none" stroke="#0F3D2E" stroke-width="5" stroke-linejoin="round"/><path d="M19 46 H61 L58 74 H22 Z" fill="#A7C957"/><rect x="27" y="26" width="11" height="11" rx="2" fill="#0F3D2E" transform="rotate(12 32 31)"/><rect x="43" y="30" width="11" height="11" rx="2" fill="#0F3D2E"/></svg>']
def prep():
    card = lambda i, w, row: (f'<div class="wc" style="padding:30px;width:{w}px;{"display:flex;gap:22px;align-items:center" if row else ""}">'
                              f'<div style="display:flex;align-items:center;gap:14px;flex:none"><span class="num" style="background:{steps[i][2]}">{"١٢٣"[i]}</span>{ICON[i]}</div>'
                              f'<div><h3 style="font-size:{34 if not row else 32}px;margin:{"16px 0 6px" if not row else "0 0 4px"}">{steps[i][0]}</h3><p style="font-size:22px;color:#2b5546">{steps[i][1]}</p></div></div>')
    head = lambda s: f'<span class="pill">ICED MATCHA LATTE</span><h2 style="font-size:{s}px;margin:16px 0 8px">تحضيرها أسهل مما تتوقع</h2><p style="font-size:24px;color:#2b5546">ثلاث خطوات، ودقيقتين بس.</p>'
    fr('prep-d', 1440, 640, orb(1240, 420, 260, LG, .8) + leaf(90, 70, 130, -25, PK) +
       f'<div style="position:absolute;inset-inline:0;top:56px;text-align:center">{head(60)}</div>'
       f'<div style="position:absolute;inset-inline:0;top:290px;display:flex;gap:26px;justify-content:center">{"".join(card(i,400,False) for i in range(3))}</div>')
    fr('prep-m', 750, 820, orb(560, -60, 220, LG, .8) +
       f'<div style="position:absolute;inset-inline:40px;top:56px;text-align:center">{head(56)}</div>'
       f'<div style="position:absolute;left:45px;top:330px;display:flex;flex-direction:column;gap:18px">{"".join(card(i,660,True) for i in range(3))}</div>')
prep()

# ================= PAIRINGS =================
PAIR = {'cloud': ['حليب عادي', 'حليب الشوفان', 'سكر خفيف'], 'grove': ['شوفان أو لوز', 'رشة قرفة', 'رشة هيل'],
        'wild': ['سيرب فانيلا', 'سيرب فراولة', 'حليب جوز الهند']}
def pbox(k, w, row=False):
    tn, tx = TONE[k]
    ch = ''.join(f'<span style="display:inline-block;background:{"#ffffffaa" if k!="wild" else "#ffffff1f"};border-radius:99px;padding:8px 18px;margin:5px;font-size:22px;font-weight:700">{c}</span>' for c in PAIR[k])
    if row:
        return (f'<div style="background:{tn};color:{tx};border-radius:34px;padding:20px 26px;width:{w}px;display:flex;align-items:center;gap:18px">'
                f'<img src="{A}{k}-tin-raw.png" style="width:120px;flex:none"><div><b class="k" style="font-size:42px;font-weight:400">{N(k)}</b><div style="margin:2px -5px 0">{ch}</div></div></div>')
    return (f'<div style="background:{tn};color:{tx};border-radius:36px;padding:28px;width:{w}px;text-align:center">'
            f'<img src="{A}{k}-tin-raw.png" style="width:150px"><h3 class="k" style="font-size:48px;font-weight:400">{N(k)}</h3>'
            f'<p style="font-size:22px;font-weight:700;opacity:.85">{AR[k]}</p><div style="margin-top:10px">{ch}</div></div>')
def pair():
    head = lambda s: f'<span class="pill">PAIRS WELL WITH</span><h2 style="font-size:{s}px;margin:16px 0 8px">اقتراحاتنا لأحلى كوب</h2><p style="font-size:24px;color:#2b5546">كل أنواعنا تحلى مع أي حليب أو إضافة تحبها. وهذي اللي نقترحها لتجربة أحلى مع كل وحدة.</p>'
    fr('pair-d', 1440, 680, orb(-60, 560, 260, PK, .7) + leaf(1250, 80, 130, 25) +
       f'<div style="position:absolute;inset-inline:0;top:56px;text-align:center">{head(62)}</div>'
       f'<div style="position:absolute;inset-inline:0;top:280px;display:flex;gap:26px;justify-content:center">{"".join(pbox(k,400) for k in ids)}</div>', bg=SOFT)
    fr('pair-m', 750, 960, f'<div style="position:absolute;inset-inline:40px;top:56px;text-align:center">{head(60)}</div>'
       f'<div style="position:absolute;left:45px;top:320px;display:flex;flex-direction:column;gap:18px">{"".join(pbox(k,660,True) for k in ids)}</div>', bg=SOFT)
pair()

# ================= TIN & STORAGE =================
facts = [('١٠٠٪ ماتشا يابانية', 'مسحوق شاي أخضر بس، بدون سكر أو إضافات.'),
         ('علبة فضية ٣٠ جم', 'محكمة الإغلاق، وتكفي تقريبًا ٧ أكواب لاتيه.'),
         ('احفظها صح', 'سكّرها زين، وخلها في مكان بارد وجاف بعيد عن الضوء.'),
         ('استمتع فيها طازجة', 'أطيب طعم ولون خلال أسابيع قليلة من الفتح.')]
def tins():
    fl = ''.join(f'<div style="display:flex;gap:16px;align-items:flex-start;margin-top:20px"><span class="num" style="background:{[GR,PK,LG,CO][i]};width:48px;height:48px;font-size:22px">✓</span>'
                 f'<div><h3 style="font-size:28px">{t}</h3><p style="font-size:21px;opacity:.85">{d}</p></div></div>' for i, (t, d) in enumerate(facts))
    art = lambda x, y, s: (orb(x, y, int(460*s), '#1f5a43') + leaf(int(x+380*s), int(y+10*s), int(120*s), -25) + orb(int(x+20*s), int(y+330*s), int(110*s), CO) +
                           tin('grove', int(x+100*s), int(y+30*s), int(300*s), 0))
    fr('tin-d', 1440, 620, art(150, 100, 1) +
       f'<div style="position:absolute;right:120px;top:70px;width:620px;color:{CR}"><span class="pill">THE SILVER TIN</span>'
       f'<h2 style="font-size:58px;margin:16px 0 0">علبة صغيرة، تحفظ الطعم.</h2>{fl}</div>', bg=F)
    fr('tin-m', 750, 1000, art(170, 60, .9) +
       f'<div style="position:absolute;inset-inline:60px;top:500px;color:{CR}"><span class="pill" style="font-size:15px">THE SILVER TIN</span>'
       f'<h2 style="font-size:50px;margin:12px 0 0">علبة صغيرة، تحفظ الطعم.</h2>{fl.replace("margin-top:20px","margin-top:14px")}</div>', bg=F)
tins()

# ================= STORY =================
def story():
    t = ('<h2 style="font-size:{s}px">من الطبيعة، إلى يومك.</h2>'
         '<p style="font-size:{p}px;max-width:900px;margin:16px auto 0">موسي اسم مستوحى من الحزازيات الخضراء وهدوء الطبيعة. نحب فكرة أن الأشياء الصغيرة تنمو بهدوء، وتضيف شيئًا جميلًا إلى يومنا.</p>'
         '<p style="font-size:{p}px;max-width:900px;margin:10px auto 0">صممنا ثلاث تجارب ماتشا، لكل وحدة شخصيتها، عشان تلقى المذاق اللي يشبهك.</p>')
    fr('story-d', 1440, 520, leaf(110, 70, 160, -25) + leaf(1170, 330, 150, 30, LG) + orb(1240, 40, 120, CO, .8) +
       f'<div style="position:absolute;inset-inline:0;top:110px;text-align:center"><img src="{A}logo.png" style="width:170px;margin-bottom:12px">{t.format(s=62,p=25)}</div>', bg=LG)
    fr('story-m', 750, 720, leaf(40, 60, 130, -25) + orb(620, 600, 130, CO, .8) +
       f'<div style="position:absolute;inset-inline:50px;top:110px;text-align:center"><img src="{A}logo.png" style="width:170px;margin-bottom:14px">{t.format(s=56,p=26)}</div>', bg=LG)
story()

# ================= TIKTOK =================
def tiktok():
    logo = ('<svg viewBox="0 0 48 48" width="{w}" height="{w}"><path fill="{c}" d="M33.6 4h-6.9v27.6a5.9 5.9 0 1 1-5.9-5.9c.6 0 1.2.1 1.7.3v-7.1a13 13 0 1 0 11.1 12.8V17.6a15 15 0 0 0 8.7 2.8v-6.9A8.7 8.7 0 0 1 33.6 4z"/></svg>')
    phone = lambda x, y, s: (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{int(260*s)}px;height:{int(500*s)}px;border-radius:{int(44*s)}px;background:{F};padding:{int(12*s)}px;transform:rotate(-6deg);box-shadow:0 30px 60px rgba(15,61,46,.25)">'
                             f'<div style="width:100%;height:100%;border-radius:{int(34*s)}px;background:{LG};position:relative;overflow:hidden">'
                             + orb(int(40*s), int(60*s), int(180*s), PK) + tin('grove', int(40*s), int(90*s), int(170*s)) +
                             f'<div style="position:absolute;inset-inline:0;bottom:{int(26*s)}px;text-align:center;font-weight:800;font-size:{int(22*s)}px">@mossy.matcha</div></div></div>')
    txt = lambda s, p: (f'<span class="pill" style="background:#fff">FOLLOW US</span><h2 style="font-size:{s}px;margin:16px 0 10px">تابعنا على تيك توك</h2>'
                        f'<p style="font-size:{p}px">وصفات لاتيه، كواليس موسي، وكل جديد يوصل أول بأول.</p>')
    fr('tt-d', 1440, 560, orb(1200, -80, 260, CO, .35) + leaf(700, 380, 120, -20) + phone(170, 30, 1) +
       f'<div style="position:absolute;right:120px;top:110px;width:640px">{txt(64,27)}'
       f'<div style="margin-top:30px"><span class="btn">{logo.format(w=30,c=CR)} @mossy.matcha</span></div></div>', bg=PK)
    fr('tt-m', 750, 900, orb(560, -60, 220, CO, .35) +
       f'<div style="position:absolute;inset-inline:40px;top:60px;text-align:center">{txt(60,26)}'
       f'<div style="margin-top:22px"><span class="btn">{logo.format(w=30,c=CR)} @mossy.matcha</span></div></div>' + phone(250, 400, .9), bg=PK)
tiktok()

# ================= ORIGINS =================
ORIG = {'cloud': ('شيزوكا', 'SHIZUOKA', 'أكبر منطقة لإنتاج الشاي في اليابان، عند جبل فوجي.'),
        'grove': ('ياميه، فوكوكا', 'YAME', 'مشهورة بالشاي المزروع في الظل وريحته العطرية.'),
        'wild': ('أوجي، كيوتو', 'UJI', 'موطن الماتشا التاريخي في اليابان من قرون.')}
def origins():
    def card(k, w, row=False):
        tn, tx = TONE[k]; ar, en, fact = ORIG[k]
        pin = f'<svg viewBox="0 0 40 52" width="34" height="44"><path d="M20 2C10 2 3 9.5 3 19c0 12 17 31 17 31s17-19 17-31C37 9.5 30 2 20 2z" fill="{CO}"/><circle cx="20" cy="19" r="7" fill="{tn}"/></svg>'
        return (f'<div style="background:{tn};color:{tx};border-radius:36px;padding:28px 30px;width:{w}px;position:relative;overflow:hidden">'
                f'<img src="{A}{k}-tin-raw.png" style="position:absolute;left:14px;bottom:-26px;width:{110 if row else 130}px;opacity:.95">'
                f'<div style="display:flex;align-items:center;gap:10px">{pin}<span style="font:800 16px/1 \'B\';letter-spacing:.14em;direction:ltr;opacity:.8">{en} · JAPAN</span></div>'
                f'<h3 style="font-size:40px;margin:12px 0 4px">{ar}</h3><p style="font-size:22px;font-weight:700;margin-bottom:6px"><span class="k" style="font-size:30px;font-weight:400">{N(k)}</span> · {AR[k]}</p>'
                f'<p style="font-size:21px;opacity:.88;max-width:{w-170}px">{fact}</p></div>')
    sun = orb(0, 0, 0, CO)
    head = lambda s: (f'<span class="pill">FROM JAPAN</span><h2 style="font-size:{s}px;margin:16px 0 8px">ثلاث مناطق، ثلاث شخصيات</h2>'
                      f'<p style="font-size:24px;color:#2b5546">كل ماتشا عندنا يابانية 100%، ولكل وحدة منطقتها اللي تعطيها طابعها.</p>')
    fr('orig-d', 1440, 640, orb(1210, 40, 170, CO, .9) + leaf(90, 90, 140, -25) +
       f'<svg style="position:absolute;left:0;top:250px" width="1440" height="80"><path d="M120 40 C 400 -10, 600 90, 720 40 S 1100 -10, 1320 40" stroke="{F}" stroke-width="3" stroke-dasharray="4 12" fill="none" opacity=".35"/></svg>'
       f'<div style="position:absolute;inset-inline:0;top:56px;text-align:center">{head(62)}</div>'
       f'<div style="position:absolute;inset-inline:0;top:300px;display:flex;gap:26px;justify-content:center">{"".join(card(k,410) for k in ids)}</div>', bg=CR)
    fr('orig-m', 750, 1130, orb(600, -40, 160, CO, .9) +
       f'<div style="position:absolute;inset-inline:40px;top:56px;text-align:center">{head(56)}</div>'
       f'<div style="position:absolute;left:45px;top:300px;display:flex;flex-direction:column;gap:18px">{"".join(card(k,660,True) for k in ids)}</div>', bg=CR)
origins()

# ================= PRODUCT GALLERY: TASTE CARD (square) =================
def pcard(k):
    tn, tx = TONE[k]; p, b = LV[k]; pw, bw = LVW[k]; ar, en, fact = ORIG[k]
    rows = grow('حضور طعم الماتشا', p, pw, tx, False, k, 26) + grow('المرارة', b, bw, tx, True, k, 26)
    inner = (orb(-90, 700, 420, CO if k != 'grove' else GR, .3 if k != 'wild' else .2) + leaf(820, 60, 120, 20, GR if k != 'grove' else '#fff') +
             tin(k, 30, 560, 360, -6) +
             f'<div style="position:absolute;right:60px;top:56px;width:470px;color:{tx};zoom:1.32">'
             f'<span class="pill" style="background:{"#fff" if k!="wild" else GR}">TASTE CARD</span>'
             f'<h2 class="k" style="font-size:96px;font-weight:400;margin-top:14px;line-height:1.1">{N(k)}</h2>'
             f'<p style="font-size:34px;font-weight:800;margin-bottom:10px">{AR[k]}</p>{rows}'
             f'<div style="margin-top:22px;font-size:25px;line-height:1.6"><b>الأبرز فيها:</b> {STAR[k]}<br><b>نقترحها لـ:</b> {BEST[k]}<br><b>المنشأ:</b> {ar}، اليابان</div></div>')
    fr(f'pc-{k}', 1000, 1000, inner, bg=tn)
for k in ids: pcard(k)

html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(v[2] for v in frames.values())}</body></html>'
open('/home/claude/b4/all.html', 'w', encoding='utf-8').write(html)
import json
json.dump({k: [v[0], v[1]] for k, v in frames.items()}, open('/home/claude/b4/frames.json', 'w'))
print(len(frames), list(frames))
