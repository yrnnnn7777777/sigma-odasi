# Sığma Odası — 5 işaretli baskı setini üretir (pip install reportlab)
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import glob

for p in glob.glob('/usr/share/fonts/**/DejaVuSans.ttf', recursive=True):
    pdfmetrics.registerFont(TTFont('DV', p)); break
for p in glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf', recursive=True):
    pdfmetrics.registerFont(TTFont('DVB', p)); break

# ARUCO sözlüğü (js-aruco2) kodları; 1 = beyaz hücre
CODES = {7: "1000010000100001011101110", 476: "1011101110101110111010000",
         628: "0100110111011101011110000", 385: "1011101001100001000010111",
         16: "1000010000101111000010000"}
SET = [(7, 'MERKEZ', 'Masanın ortası'), (476, 'ARKA', 'Merkezin 1 m arkası'),
       (628, 'SAĞ', 'Merkezin 1 m sağı'), (385, 'ÖN', 'Merkezin 1 m önü'),
       (16, 'SOL', 'Merkezin 1 m solu')]

W, H = A4
c = canvas.Canvas('isaret/sigma-isaret-seti-5-sayfa.pdf', pagesize=A4)
c.setFont('DVB', 16); c.drawCentredString(W / 2, H - 22 * mm, 'Sığma Odası — işaret seti yerleşimi')
c.setFont('DV', 10.5)
lines = ['1. Sonraki 5 sayfayı %100 / "Gerçek boyut" ile yazdır. Siyah kareler 18 cm olmalı.',
         '2. MERKEZ kâğıdını masanın duracağı yere koy.',
         '3. Diğer dördünü, kâğıtların ortasından ölçerek, MERKEZ\'in tam 1 metre',
         '    önüne, arkasına, sağına ve soluna koy.',
         '4. ÖNEMLİ: Beş kâğıdın da üst kenarı (başlık yazan kenar) AYNI yöne,',
         '    "ARKA" tarafına baksın.',
         '5. Kâğıtları düz koy, köşelerinden bantla. Mesafeleri mezurayla kontrol et.']
y = H - 34 * mm
for l in lines:
    c.drawString(18 * mm, y, l); y -= 6.5 * mm
cx, cy = W / 2, 118 * mm; u = 55 * mm; s = 14 * mm
pos = {'MERKEZ': (0, 0), 'ARKA': (0, 1), 'SAĞ': (1, 0), 'ÖN': (0, -1), 'SOL': (-1, 0)}
c.setStrokeColorRGB(.6, .6, .6); c.setDash(3, 3)
c.line(cx - u, cy, cx + u, cy); c.line(cx, cy - u, cx, cy + u); c.setDash()
for name, (dx, dy) in pos.items():
    x, y2 = cx + dx * u, cy + dy * u
    c.setFillColorRGB(0, 0, 0); c.rect(x - s / 2, y2 - s / 2, s, s, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1); c.rect(x - s / 2 + 2 * mm, y2 + s / 2 - 4 * mm, s - 4 * mm, 2 * mm, stroke=0, fill=1)
    c.setFillColorRGB(.1, .1, .12); c.setFont('DVB', 9); c.drawCentredString(x, y2 - s / 2 - 5 * mm, name)
c.setFont('DV', 9); c.drawString(cx + 4 * mm, cy + u / 2, '1 m'); c.drawString(cx + u / 2 - 4 * mm, cy + 3 * mm, '1 m')
c.setStrokeColorRGB(.76, .31, .13); c.setLineWidth(1.5)
ax = cx + u + 18 * mm
c.line(ax, cy - 10 * mm, ax, cy + 14 * mm); c.line(ax, cy + 14 * mm, ax - 3 * mm, cy + 9 * mm); c.line(ax, cy + 14 * mm, ax + 3 * mm, cy + 9 * mm)
c.setFillColorRGB(.6, .24, .09); c.setFont('DV', 8.5)
c.drawCentredString(ax, cy - 15 * mm, 'başlıklar'); c.drawCentredString(ax, cy - 19 * mm, 'bu yöne')
c.setFillColorRGB(.3, .3, .3); c.setFont('DV', 9)
c.drawCentredString(W / 2, 24 * mm, 'Katılımcı genelde ÖN tarafından başlar. Odada her yöne en az 1,5 m boş alan olsun.')
c.showPage()
for mid, name, desc in SET:
    code = CODES[mid]; S = 180 * mm; x0 = (W - S) / 2; y0 = (H - S) / 2; cell = S / 7
    c.setFillColorRGB(0, 0, 0); c.rect(x0, y0, S, S, stroke=0, fill=1); c.setFillColorRGB(1, 1, 1)
    for r in range(5):
        for q in range(5):
            if code[r * 5 + q] == '1':
                c.rect(x0 + (q + 1) * cell, y0 + S - (r + 2) * cell, cell, cell, stroke=0, fill=1)
    c.setFillColorRGB(.1, .1, .12); c.setFont('DVB', 22); c.drawCentredString(W / 2, H - 24 * mm, name)
    c.setFont('DV', 10); c.drawCentredString(W / 2, H - 31 * mm, desc + '  ·  ↑ bu kenar ARKA yönüne baksın  ·  ID ' + str(mid))
    c.drawCentredString(W / 2, y0 - 10 * mm, 'Siyah kare 18 cm olmalı. %100 ölçekle yazdırın.')
    c.showPage()
c.save()
print('ok')
