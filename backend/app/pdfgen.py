from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from pathlib import Path
from datetime import datetime
import textwrap

def generate_signed_pdf(contract_path, signed_pdf_path, signer, org, signature, sig_type):
    text = Path(contract_path).read_text(encoding="utf-8", errors="ignore")
    Path(signed_pdf_path).parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(signed_pdf_path), pagesize=A4)
    w,h = A4
    top=h-50
    c.setFont("Helvetica-Bold",14); c.drawString(50,top,"SIGNED CONTRACT")
    c.setFont("Helvetica",10); c.drawString(50,top-20,f"Signer: {signer} ({org})")
    c.drawString(50,top-35,f"Signed at: {datetime.utcnow().isoformat()} UTC")
    c.drawString(50,top-50,f"Signature type: {sig_type}")
    c.line(50,top-60,w-50,top-60)
    y=top-80; c.setFont("Helvetica",9)
    for line in textwrap.wrap(text,95):
        if y<100: c.showPage(); y=h-80; c.setFont("Helvetica",9)
        c.drawString(50,y,line); y-=12
    if y<150: c.showPage(); y=h-80
    c.setFont("Helvetica-Bold",11); c.drawString(50,y,"Digital Signature:")
    c.setFont("Helvetica",8); c.drawString(50,y-15,signature[:120]+"...")
    c.save(); return str(signed_pdf_path)
