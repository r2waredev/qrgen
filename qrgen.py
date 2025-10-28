#!/usr/bin/env python3
"""Generate QR codes for URLs."""

import argparse
import qrcode
from PIL import Image


def generate_qr(url: str, output_file: str = "qrcode.png", logo_file: str = None) -> None:
    """Generate a QR code for the given URL and save it as an image.

    Args:
        url: The URL to encode in the QR code
        output_file: The output filename for the QR code image
        logo_file: Optional PNG file to superimpose in the center of the QR code
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Higher error correction for logo
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Add logo if provided
    if logo_file:
        logo = Image.open(logo_file)

        # Calculate logo size (about 30% of QR code size)
        qr_width, qr_height = img.size
        logo_size = int(min(qr_width, qr_height) * 0.3)

        # Resize logo maintaining aspect ratio
        logo.thumbnail((logo_size, logo_size), Image.Resampling.LANCZOS)

        # Calculate position to center the logo
        logo_pos = (
            (qr_width - logo.size[0]) // 2,
            (qr_height - logo.size[1]) // 2
        )

        # Paste logo onto QR code
        img.paste(logo, logo_pos, logo if logo.mode == 'RGBA' else None)

    img.save(output_file)
    print(f"QR code saved to {output_file}")


def main() -> None:
    """Parse arguments and generate QR code."""
    parser = argparse.ArgumentParser(description="Generate QR codes for URLs")
    parser.add_argument("url", help="The URL to encode in the QR code")
    parser.add_argument(
        "-o", "--output",
        default="qrcode.png",
        help="Output filename (default: qrcode.png)"
    )
    parser.add_argument(
        "-l", "--logo",
        help="PNG file to superimpose in the center of the QR code"
    )

    args = parser.parse_args()
    generate_qr(args.url, args.output, args.logo)


if __name__ == "__main__":
    main()
