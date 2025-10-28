#!/usr/bin/env python3
"""Unit tests for qrgen.py"""

import os
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from qrgen import generate_qr


class TestQRGeneration(unittest.TestCase):
    """Test QR code generation functionality."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_url = "https://example.com"
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Clean up test files."""
        import shutil
        shutil.rmtree(self.temp_dir)

    def test_basic_qr_generation(self):
        """Test basic QR code generation without logo."""
        output_file = os.path.join(self.temp_dir, "test_qr.png")
        generate_qr(self.test_url, output_file)

        self.assertTrue(os.path.exists(output_file))

        # Verify it's a valid image
        img = Image.open(output_file)
        self.assertIsNotNone(img)
        self.assertEqual(img.mode, "RGB")

    def test_qr_with_logo(self):
        """Test QR code generation with logo overlay."""
        # Create a test logo
        logo_file = os.path.join(self.temp_dir, "test_logo.png")
        test_logo = Image.new("RGBA", (100, 100), (255, 0, 0, 255))
        test_logo.save(logo_file)

        # Generate QR code with logo
        output_file = os.path.join(self.temp_dir, "test_qr_with_logo.png")
        generate_qr(self.test_url, output_file, logo_file)

        self.assertTrue(os.path.exists(output_file))

        # Verify output
        img = Image.open(output_file)
        self.assertIsNotNone(img)
        self.assertEqual(img.mode, "RGB")

        # Check that the image is larger than just the logo
        self.assertGreater(img.size[0], 100)
        self.assertGreater(img.size[1], 100)

    def test_qr_with_transparent_logo(self):
        """Test QR code generation with transparent PNG logo."""
        # Create a transparent logo
        logo_file = os.path.join(self.temp_dir, "test_logo_transparent.png")
        test_logo = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
        # Draw a red circle in the center
        from PIL import ImageDraw
        draw = ImageDraw.Draw(test_logo)
        draw.ellipse([25, 25, 75, 75], fill=(255, 0, 0, 255))
        test_logo.save(logo_file)

        # Generate QR code with transparent logo
        output_file = os.path.join(self.temp_dir, "test_qr_transparent.png")
        generate_qr(self.test_url, output_file, logo_file)

        self.assertTrue(os.path.exists(output_file))

        # Verify output
        img = Image.open(output_file)
        self.assertIsNotNone(img)

    def test_qr_with_dots_style(self):
        """Test QR code generation with dots style."""
        output_file = os.path.join(self.temp_dir, "test_qr_dots.png")
        generate_qr(self.test_url, output_file, style="dots")

        self.assertTrue(os.path.exists(output_file))

        # Verify it's a valid image
        img = Image.open(output_file)
        self.assertIsNotNone(img)

    def test_qr_with_logo_and_style(self):
        """Test QR code generation with both logo and custom style."""
        # Create a test logo
        logo_file = os.path.join(self.temp_dir, "test_logo_style.png")
        test_logo = Image.new("RGB", (50, 50), (0, 0, 255))
        test_logo.save(logo_file)

        # Generate QR code with logo and dots style
        output_file = os.path.join(self.temp_dir, "test_qr_logo_dots.png")
        generate_qr(self.test_url, output_file, logo_file, style="dots")

        self.assertTrue(os.path.exists(output_file))

        # Verify output
        img = Image.open(output_file)
        self.assertIsNotNone(img)


if __name__ == "__main__":
    unittest.main()
