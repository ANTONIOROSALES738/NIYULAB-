from reportlab.pdfgen import canvas

def generate_order_pdf(order):

    filename = f"orden_{order.id}.pdf"

    pdf = canvas.Canvas(filename)

    pdf.drawString(100, 800, "LABORATORIO NIYULAB")
    pdf.drawString(100, 780, f"Paciente: {order.patient}")
    pdf.drawString(100, 760, f"Orden: {order.id}")

    pdf.save()

    return filename
    