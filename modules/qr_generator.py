
import qrcode
from io import BytesIO


def make_qr_png(chatty_id):
    qr = qrcode.make(chatty_id)

    buffer = BytesIO()
    qr.save(buffer, format="PNG")

    return buffer.getvalue()
