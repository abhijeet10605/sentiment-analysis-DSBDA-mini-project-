from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

input_path = Path('sentiment_project_explanation.md')
output_path = Path('sentiment_project_explanation.pdf')
text = input_path.read_text(encoding='utf-8')

c = canvas.Canvas(str(output_path), pagesize=letter)
width, height = letter
margin = 0.7 * inch
x = margin

y = height - margin

text_object = c.beginText()
text_object.setTextOrigin(x, y)
text_object.setFont('Helvetica', 10)

for line in text.splitlines():
    if line.startswith('# '):
        text_object.setFont('Helvetica-Bold', 16)
        text_object.textLine(line[2:].strip())
        text_object.setFont('Helvetica', 10)
    elif line.startswith('## '):
        text_object.setFont('Helvetica-Bold', 14)
        text_object.textLine(line[3:].strip())
        text_object.setFont('Helvetica', 10)
    elif line.startswith('### '):
        text_object.setFont('Helvetica-Bold', 12)
        text_object.textLine(line[4:].strip())
        text_object.setFont('Helvetica', 10)
    elif line.startswith('> '):
        text_object.setFont('Helvetica-Oblique', 10)
        text_object.textLine(line[2:].strip())
        text_object.setFont('Helvetica', 10)
    else:
        if line.strip() == '':
            text_object.textLine('')
        elif line.startswith('```'):
            text_object.textLine(line)
        elif line.startswith('- '):
            text_object.textLine('  • ' + line[2:].strip())
        elif line.startswith('* '):
            text_object.textLine('  • ' + line[2:].strip())
        else:
            while len(line) > 110:
                chunk = line[:110]
                idx = chunk.rfind(' ')
                if idx > 60:
                    chunk = line[:idx]
                text_object.textLine(chunk)
                line = line[len(chunk):].strip()
            text_object.textLine(line)
    if text_object.getY() < margin + 20:
        c.drawText(text_object)
        c.showPage()
        text_object = c.beginText()
        text_object.setTextOrigin(x, height - margin)
        text_object.setFont('Helvetica', 10)

c.drawText(text_object)
c.save()
print(f'PDF generated at {output_path}')
