#!/usr/bin/env python3
"""Generate QR codes for URLs."""

import argparse
import qrcode


def generate_qr(url: str, output_file: str = "qrcode.png") -> None:
    """Generate a QR code for the given URL and save it as an image.

    Args:
        url: The URL to encode in the QR code
        output_file: The output filename for the QR code image
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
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

    args = parser.parse_args()
    generate_qr(args.url, args.output)


if __name__ == "__main__":
    main()
