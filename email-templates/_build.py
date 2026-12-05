# Generates Nahj email signature + templates (fluid / mobile-friendly, email-safe HTML)
import os, sys
OUT = sys.argv[1]
B = "https://nahg.com.sa"
D, M, TXT, MUTED = "#0d3b3b", "#4ecfb0", "#334e4e", "#7d9494"
FONT = "Tahoma,Arial,sans-serif"
os.makedirs(OUT, exist_ok=True)

def img(src, w, h, alt="", extra=""):
    return (f'<img src="{B}/{src}" alt="{alt}" width="{w}" height="{h}" '
            f'style="display:block;border:0;outline:none;width:{w}px;height:{h}px;{extra}">')

def fluid_img(src, w, h, alt=""):
    return (f'<img src="{B}/{src}" alt="{alt}" width="{w}" '
            f'style="display:block;border:0;outline:none;width:100%;max-width:{w}px;height:auto;">')

# one grid cell: inline-block so it wraps to one column on narrow screens (no media query needed)
def cell(inner):
    return (f'<div style="display:inline-block;vertical-align:top;width:100%;max-width:250px;'
            f'font-size:13px;direction:rtl;text-align:right;padding:6px 0;">{inner}</div>')

def item(icon, label, val, href=None, ltr=False):
    d = ' dir="ltr"' if ltr else ''
    vs = f'font-size:13px;font-weight:bold;color:{D};text-decoration:none;line-height:1.4;'
    v = f'<a href="{href}" style="{vs}"{d}>{val}</a>' if href else f'<span style="{vs}"{d}>{val}</span>'
    return cell(f'''<table cellpadding="0" cellspacing="0" border="0" dir="rtl" role="presentation" style="border-collapse:collapse;"><tr>
<td style="padding-left:10px;vertical-align:middle;">{img(f"email-icons/chip-{icon}.png",34,34)}</td>
<td style="vertical-align:middle;font-family:{FONT};"><div style="font-size:11px;color:{MUTED};line-height:1.3;">{label}</div>{v}</td>
</tr></table>''')

def soc(icon, alt, href):
    return (f'<td style="padding-right:6px;vertical-align:middle;"><a href="{href}" title="{alt}">'
            f'{img(f"email-icons/chip-{icon}.png",28,28,alt)}</a></td>')

CONTACT = cell(f'''<table cellpadding="0" cellspacing="0" border="0" dir="rtl" role="presentation" style="border-collapse:collapse;"><tr>
<td style="vertical-align:middle;font-family:{FONT};font-size:12px;font-weight:bold;color:{D};padding-left:4px;">تواصل معنا:</td>
{soc("whatsapp","واتساب","https://wa.me/966580762699")}
{soc("linkedin","LinkedIn","https://www.linkedin.com/company/nahg-com/")}
{soc("location","الرياض، المملكة العربية السعودية","https://maps.google.com/?q=Riyadh")}
</tr></table>''')

def wrap_table(inner, bg="#ffffff"):
    return (f'<table width="600" cellpadding="0" cellspacing="0" border="0" dir="rtl" role="presentation" '
            f'style="width:100%;max-width:600px;border-collapse:collapse;background:{bg};font-family:{FONT};'
            f'direction:rtl;text-align:right;">{inner}</table>')

PX = "28px"
FOOTER = "<!-- ===== التوقيع ===== -->\n" + wrap_table(f'''
<tr><td style="padding:0 {PX};"><div style="height:3px;line-height:3px;font-size:0;background:{M};border-radius:2px;">&nbsp;</div></td></tr>
<tr><td style="padding:12px {PX} 2px;font-size:15px;font-weight:bold;color:{D};">نهج التنفيذ</td></tr>
<tr><td style="padding:2px {PX} 0;font-size:0;direction:rtl;text-align:right;">
{item("phone","رقم الهاتف","+966 58 076 2699","tel:+966580762699",True)}{item("globe","الموقع الرسمي","nahg.com.sa",B)}
</td></tr>
<!-- الصف ده ltr عمدًا: على الكمبيوتر "تواصل معنا" يمين والسجل شمال، وعلى الموبايل السجل الأول وتواصل معنا آخر حاجة -->
<tr><td dir="ltr" style="padding:0 {PX} 6px;font-size:0;direction:ltr;text-align:right;">
{item("cr","رقم السجل التجاري","7050118376",None,True)}{CONTACT}
</td></tr>
<tr><td style="padding:0;">{fluid_img("email/footer.png",600,70)}</td></tr>
''') + "\n<!-- ===== نهاية التوقيع ===== -->"

HEADER = wrap_table(f'<tr><td style="padding:0;"><a href="{B}">{fluid_img("email/header.png",600,180,"نهج التنفيذ")}</a></td></tr>')

def page(title, inner, bg="#f4f7f7", align="center"):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting"><title>{title}</title></head>
<body style="margin:0;padding:0;background:{bg};">
<table width="100%" cellpadding="0" cellspacing="0" border="0" dir="rtl" role="presentation" style="background:{bg};direction:rtl;"><tr><td align="{align}" style="padding:16px 8px;">
<!--[if mso]><table width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
{inner}
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body></html>
'''

P = f"font-size:14px;line-height:1.9;color:{TXT};"
H = f"font-weight:bold;color:{D};"
def body(html):
    return "<!-- ===== المحتوى: عدّل الكلام اللي بين [ ] ===== -->\n" + wrap_table(
        f'<tr><td style="padding:20px {PX} 26px;{P}">{html}</td></tr>')

def box(html):
    return (f'<table cellpadding="0" cellspacing="0" border="0" width="100%" role="presentation" '
            f'style="border-collapse:collapse;margin:10px 0 12px;background:#f6fbfa;border-right:3px solid {M};">'
            f'<tr><td style="padding:12px 16px;{P}color:{D};">{html}</td></tr></table>')

SIGN_OFF = f'<br><div style="{H}">مع خالص التحية،</div><div style="{H}">فريق نهج التنفيذ</div>'
TAG = f'color:{D};background:#e3f6f0;padding:1px 8px;border-radius:4px;font-weight:bold;'

templates = {
"general.html": ("قالب عام", f'''
<div style="{H}font-size:16px;">مرحبًا [اسم العميل]،</div>
<div>[اكتب نص رسالتك هنا.]</div>
{SIGN_OFF}'''),

"order-confirmation.html": ("تأكيد طلب", f'''
<div style="{H}font-size:16px;">مرحبًا [اسم العميل]،</div>
<div>شكرًا لاختيارك <b style="color:{D};">نهج التنفيذ</b>.</div>
<div>تم استلام طلبك بنجاح، ورقم الطلب: <span dir="ltr" style="{TAG}">[رقم الطلب]</span></div>
<div style="padding-top:6px;">برجاء إرسال البيانات التالية حتى نتمكن من خدمتك بشكل أفضل:</div>
{box("• اسم الجهة / المنشأة:<br>• رقم الجوال:")}
<div style="font-size:13px;color:{MUTED};">في حال سبق إرسال هذه البيانات، يمكنك تجاهل هذه الرسالة.</div>
<div style="padding-top:6px;">لمعرفة المزيد عن خدماتنا، تفضّل بزيارة موقعنا <a href="{B}" style="color:#3bbf9f;font-weight:bold;text-decoration:none;">nahg.com.sa</a></div>
{SIGN_OFF}'''),

"quotation.html": ("عرض سعر", f'''
<div style="{H}font-size:16px;">السادة / [اسم الجهة] المحترمين،</div>
<div>السلام عليكم ورحمة الله وبركاته،</div>
<div>بالإشارة إلى طلبكم، يسعدنا في <b style="color:{D};">نهج التنفيذ</b> أن نقدّم لكم عرض السعر التالي:</div>
<div style="padding:4px 0;">رقم العرض: <span dir="ltr" style="{TAG}">[Q-0001]</span> &nbsp; التاريخ: <b style="color:{D};">[--/--/----]</b></div>
<table cellpadding="0" cellspacing="0" border="0" width="100%" dir="rtl" role="presentation" style="border-collapse:collapse;margin:10px 0;font-size:13px;">
<tr style="background:{D};color:#ffffff;"><td style="padding:8px 10px;font-weight:bold;">الخدمة</td><td style="padding:8px 10px;font-weight:bold;text-align:center;">الكمية</td><td style="padding:8px 10px;font-weight:bold;text-align:left;">السعر (ر.س)</td></tr>
<tr style="background:#f6fbfa;"><td style="padding:8px 10px;color:{D};">[اسم الخدمة الأولى]</td><td style="padding:8px 10px;text-align:center;">1</td><td style="padding:8px 10px;text-align:left;" dir="ltr">0.00</td></tr>
<tr><td style="padding:8px 10px;color:{D};">[اسم الخدمة الثانية]</td><td style="padding:8px 10px;text-align:center;">1</td><td style="padding:8px 10px;text-align:left;" dir="ltr">0.00</td></tr>
<tr style="border-top:1px solid #e3eeee;"><td colspan="2" style="padding:8px 10px;color:{MUTED};">ضريبة القيمة المضافة (15%)</td><td style="padding:8px 10px;text-align:left;" dir="ltr">0.00</td></tr>
<tr style="background:#e3f6f0;"><td colspan="2" style="padding:10px;font-weight:bold;color:{D};">الإجمالي</td><td style="padding:10px;text-align:left;font-weight:bold;color:{D};" dir="ltr">0.00</td></tr>
</table>
{box("• مدة التنفيذ: [ ... ]<br>• طريقة الدفع: [ ... ]<br>• صلاحية العرض: [30 يومًا من تاريخه]")}
<div>نأمل أن ينال العرض رضاكم، ونسعد بالرد على أي استفسار.</div>
{SIGN_OFF}'''),

"official-letter.html": ("خطاب رسمي", f'''
<table cellpadding="0" cellspacing="0" border="0" width="100%" role="presentation" style="border-collapse:collapse;font-size:13px;color:{MUTED};margin-bottom:10px;"><tr>
<td style="text-align:right;">التاريخ: <b style="color:{D};">[--/--/----]</b></td>
<td style="text-align:left;">المرجع: <b dir="ltr" style="color:{D};">[NHG-000]</b></td></tr></table>
<div style="{H}">سعادة / [اسم المسؤول] &nbsp;&nbsp;&nbsp; المحترم</div>
<div style="{H}">[المنصب] – [اسم الجهة]</div>
<div style="padding-top:8px;">السلام عليكم ورحمة الله وبركاته، وبعد:</div>
<div style="padding:6px 0;"><b style="color:{D};">الموضوع:</b> [موضوع الخطاب]</div>
<div>[نص الخطاب.]</div>
<br><div>وتفضّلوا بقبول فائق الاحترام والتقدير،،،</div>
<br><div style="{H}">[الاسم]</div><div style="color:{MUTED};font-size:13px;">[المنصب] – نهج التنفيذ</div>'''),
}

# القوالب الكاملة متركونة في فولدر archive، والمستخدم حاليًا هو التوقيع بس
os.makedirs(os.path.join(OUT, "archive"), exist_ok=True)
for fn, (title, html) in templates.items():
    open(os.path.join(OUT, "archive", fn), "w", encoding="utf-8", newline="\n").write(
        page(f"{title} | نهج التنفيذ", HEADER + "\n" + body(html) + "\n" + FOOTER))
open(os.path.join(OUT, "signature.html"), "w", encoding="utf-8", newline="\n").write(
    page("توقيع إيميل نهج التنفيذ", FOOTER, bg="#ffffff", align="right"))
print("written:", sorted(os.listdir(OUT)))

# التوقيع: الصور بتتحط جوه الملف نفسه (base64) عشان ميعتمدش على موقع nahg.com.sa
import re, base64
_sig = os.path.join(OUT, "signature.html")
_pub = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
_s = open(_sig, encoding="utf-8").read()
_s = re.sub(r'src="https://nahg\.com\.sa/((?:email|email-icons)/[\w-]+\.png)"',
            lambda m: 'src="data:image/png;base64,' + base64.b64encode(open(os.path.join(_pub, m.group(1)), "rb").read()).decode() + '"', _s)
open(_sig, "w", encoding="utf-8", newline="\n").write(_s)
