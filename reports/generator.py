from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_pdf_report(output: str | Path, title: str, sections: dict) -> Path:
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    y = height - 50
    pdf.setTitle(title)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, title)
    y -= 35
    pdf.setFont("Helvetica", 10)
    for heading, text in sections.items():
        if y < 70:
            pdf.showPage()
            y = height - 50
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y, str(heading))
        y -= 18
        pdf.setFont("Helvetica", 9)
        for line in str(text).splitlines() or [""]:
            if y < 50:
                pdf.showPage()
                y = height - 50
            pdf.drawString(50, y, line[:110])
            y -= 12
        y -= 12
    pdf.save()
    return path
