#!/usr/bin/env python3
"""Generate QR codes for URLs."""

import argparse
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import (
    RoundedModuleDrawer,
    GappedSquareModuleDrawer,
    CircleModuleDrawer,
    SquareModuleDrawer,
)
from PIL import Image, ImageDraw


def round_corners(img: Image.Image, radius: int) -> Image.Image:
    """Round the corners of an image.

    Args:
        img: The image to round
        radius: The radius of the rounded corners in pixels

    Returns:
        A new image with rounded corners
    """
    # Create a mask for rounded corners
    mask = Image.new('L', img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), img.size], radius=radius, fill=255)

    # Apply the mask
    output = Image.new('RGBA', img.size, (255, 255, 255, 0))
    output.paste(img.convert('RGBA'), (0, 0))
    output.putalpha(mask)

    return output


def generate_qr(
    url: str,
    output_file: str = "qrcode.png",
    logo_file: str = None,
    style: str = "square",
    eye_style: str = None,
    round_logo: int = 0,
) -> None:
    """Generate a QR code for the given URL and save it as an image.

    Args:
        url: The URL to encode in the QR code
        output_file: The output filename for the QR code image
        logo_file: Optional PNG file to superimpose in the center of the QR code
        style: Module style - "square", "rounded", "dots", or "gapped"
        eye_style: Corner square style - same options as style, defaults to match style
        round_logo: Radius in pixels for rounding logo corners (0 = no rounding)
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Higher error correction for logo
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # Helper function to get drawer from style name
    def get_drawer(style_name: str):
        if style_name == "rounded":
            return RoundedModuleDrawer()
        elif style_name == "dots":
            return CircleModuleDrawer()
        elif style_name == "gapped":
            return GappedSquareModuleDrawer()
        elif style_name == "square":
            return SquareModuleDrawer()
        return None

    # Select module drawer based on style
    module_drawer = get_drawer(style)

    # Select eye drawer (defaults to match module style if not specified)
    eye_drawer = get_drawer(eye_style) if eye_style else None

    # Generate image with style if specified
    if module_drawer or eye_drawer:
        img = qr.make_image(
            image_factory=StyledPilImage,
            module_drawer=module_drawer,
            eye_drawer=eye_drawer,
            fill_color="black",
            back_color="white"
        ).convert('RGB')
    else:
        img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Add logo if provided
    if logo_file:
        logo = Image.open(logo_file)

        # Calculate logo size (about 30% of QR code size)
        qr_width, qr_height = img.size
        logo_size = int(min(qr_width, qr_height) * 0.3)

        # Resize logo maintaining aspect ratio
        logo.thumbnail((logo_size, logo_size), Image.Resampling.LANCZOS)

        # Round corners if requested
        if round_logo > 0:
            logo = round_corners(logo, round_logo)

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
    parser.add_argument(
        "-s", "--style",
        choices=["square", "rounded", "dots", "gapped"],
        default="square",
        help="QR code module style (default: square)"
    )
    parser.add_argument(
        "-e", "--eye-style",
        choices=["square", "rounded", "dots", "gapped"],
        help="Corner square (finder pattern) style (default: matches --style)"
    )
    parser.add_argument(
        "-r", "--round-logo",
        type=int,
        default=0,
        metavar="RADIUS",
        help="Radius in pixels for rounding logo corners (default: 0, no rounding)"
    )

    args = parser.parse_args()
    generate_qr(args.url, args.output, args.logo, args.style, args.eye_style, args.round_logo)


if __name__ == "__main__":
    main()
