"""
QR Code utilities for the School System.
"""
import os
import qrcode
from django.conf import settings


def generate_qr_code(data, filename):
    """
    Generate a QR code image from the given data.
    
    Args:
        data: The string data to encode in the QR code
        filename: The filename to save the QR code as (without extension)
    
    Returns:
        The relative URL path to the generated QR code image
    """
    # Create QR code directory if it doesn't exist
    qr_dir = os.path.join(settings.MEDIA_ROOT, 'qr')
    os.makedirs(qr_dir, exist_ok=True)
    
    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save image
    file_path = os.path.join(qr_dir, f"{filename}.png")
    img.save(file_path)
    
    # Return relative URL
    return f"{settings.MEDIA_URL}qr/{filename}.png"


def delete_qr_code(filename):
    """
    Delete a QR code image file.
    
    Args:
        filename: The filename of the QR code to delete
    """
    file_path = os.path.join(settings.MEDIA_ROOT, 'qr', f"{filename}.png")
    if os.path.exists(file_path):
        os.remove(file_path)
