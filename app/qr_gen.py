# app/qr_generator.py

import qrcode
from io import BytesIO

def generate_qr_code(url: str) -> BytesIO:
    """
    Generates a QR code image from a URL and returns it as an in-memory bytes buffer.
    Args:
        url: The URL to encode into the QR code.
    Returns:
        BytesIO: An in-memory bytes buffer containing the PNG image data.
    """
    qr = qrcode.QRCode(
        version=1,          # Controls the size of the QR Code (1 is smallest)
        error_correction=qrcode.constants.ERROR_CORRECT_L, # About 7% or less errors can be corrected
        box_size=10,        # Size of each box in pixels
        border=4,           # Thickness of the border (in boxes)
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img_buffer = BytesIO()  # Create a bytes buffer to hold the image in memory
    img.save(img_buffer, format="PNG")
    img_buffer.seek(0)  # Move the pointer to the start of the buffer so it can be read again

    return img_buffer