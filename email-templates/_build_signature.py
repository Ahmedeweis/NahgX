# يبني signature-hostinger.html: توقيع نهج المتجاوب (كمبيوتر: صف واحد زي الصورة، موبايل: يترص تحت بعضه)
# الاستخدام: python _build_signature.py [BASE_URL] [OUT_FILE]
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://nahg.com.sa/email/signature/"
OUT = sys.argv[2] if len(sys.argv) > 2 else "signature-hostinger.html"
F = "Tahoma,Arial,sans-serif"
D, TXT = "#013035", "#1f2f2f"


def img(name, w, h, alt=""):
    return (f'<img src="{BASE}{name}.png" alt="{alt}" width="{w}" height="{h}" '
            f'style="display:block;border:0;outline:none;width:{w}px;height:{h}px;">')


def item(label, value, icon, href=None, iw=24):
    vs = f"display:block;font-size:13px;line-height:17px;font-weight:bold;color:{D};text-decoration:none;text-align:right;"
    v = f'<a href="{href}" dir="ltr" style="{vs}">{value}</a>' if href else f'<span dir="ltr" style="{vs}">{value}</span>'
    return f'''<table cellpadding="0" cellspacing="0" border="0" dir="ltr" role="presentation" style="border-collapse:collapse;margin-left:auto;margin-right:0;"><tr>
<td dir="rtl" style="padding:0 4px 0 0;vertical-align:middle;text-align:right;direction:rtl;font-family:{F};white-space:nowrap;">
<div style="font-size:11px;line-height:15px;color:{TXT};">{label}</div>{v}</td>
<td style="padding:0;vertical-align:middle;line-height:0;font-size:0;">{img(icon, iw, 26)}</td>
</tr></table>'''


CONTACT = f'''<table cellpadding="0" cellspacing="0" border="0" dir="ltr" role="presentation" style="border-collapse:collapse;margin-left:auto;margin-right:0;"><tr>
<td dir="rtl" style="padding:0 5px 0 0;vertical-align:middle;font-family:{F};font-size:12px;line-height:26px;color:{TXT};white-space:nowrap;">تواصل معنا</td>
<td style="padding:0;vertical-align:middle;line-height:0;font-size:0;"><a href="https://maps.google.com/?q=Riyadh" title="الرياض، المملكة العربية السعودية">{img("location", 13, 26, "الموقع")}</a></td>
<td style="padding:0;vertical-align:middle;line-height:0;font-size:0;"><a href="https://www.linkedin.com/company/nahg-com/" title="LinkedIn">{img("linkedin", 16, 26, "LinkedIn")}</a></td>
<td style="padding:0;vertical-align:middle;line-height:0;font-size:0;"><a href="https://wa.me/966580762699" title="واتساب">{img("whatsapp", 21, 26, "واتساب")}</a></td>
</tr></table>'''

GAP = '<div style="height:36px;line-height:36px;font-size:0;">&nbsp;</div>'


def block(width, inner, pad_left=0, extra=""):
    # inline-block: بيقفوا جنب بعض لو فيه مساحة، وبينزلوا تحت بعض في الشاشات الضيقة
    return (f'<div dir="ltr" style="display:inline-block;vertical-align:middle;width:{width}px;max-width:100%;'
            f'padding-left:{pad_left}px;direction:ltr;text-align:right;{extra}">{inner}</div>')


# مهم: الترتيب هنا من الشمال لليمين (ltr) عمدًا.
# محرر هوستنجر بيشيل اتجاه rtl من الحاوية، فلو اعتمدنا عليه الترتيب بيتقلب.
# كده الشكل ثابت: الشعار شمال ← السجل/تواصل معنا ← الهاتف/الموقع ← الشريط يمين.
# على الموبايل بيترص: الشعار الأول، وبعده الأعمدة تحت بعض.
ART = ('<div dir="ltr" style="display:inline-block;vertical-align:middle;width:205px;max-width:100%;line-height:0;font-size:0;">'
       f'<a href="https://nahg.com.sa" style="text-decoration:none;">{img("art2", 205, 200, "شركة نهج التنفيذ")}</a></div>')

# مجموعة الكلام: عمود السجل/تواصل معنا + عمود الهاتف/الموقع + الشريط (395px)
TEXT_GROUP = (
    '<div dir="ltr" style="display:inline-block;vertical-align:middle;width:100%;max-width:395px;font-size:0;direction:ltr;text-align:left;">'
    + block(130, item("رقم السجل التجاري", "7050118376", "cr") + GAP + CONTACT, 23)
    + block(155, item("رقم الهاتف", "+966 50 950 5588", "phone", "tel:+966509505588", 23) + GAP
            + item("الموقع الرسمي", "nahg.com.sa", "globe", "https://nahg.com.sa", 23), 39)
    + block(25, img("pill", 25, 200), 23, "line-height:0;")
    + '</div>'
)

SIGNATURE = (
    '<!-- ===== بداية التوقيع ===== -->\n'
    f'<div dir="ltr" style="direction:ltr;text-align:left;width:100%;max-width:600px;'
    f'background:#ffffff;font-family:{F};font-size:0;line-height:0;">'
    + ART + TEXT_GROUP +
    '</div>\n<!-- ===== نهاية التوقيع ===== -->'
)

HTML = f'''<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>توقيع نهج التنفيذ - هوستنجر</title>
<!--
  اتعمل بـ _build_signature.py (عدّل هناك مش هنا)
  الاستخدام: افتح الملف في Chrome ← Ctrl+A ← Ctrl+C ← Hostinger Mail: Settings ← Signature ← الصق واحفظ
  الصور على https://nahg.com.sa/email/signature/
-->
</head>
<body style="margin:0;padding:24px;background:#ffffff;">
{SIGNATURE}
</body>
</html>
'''

with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)
print("wrote", OUT)
