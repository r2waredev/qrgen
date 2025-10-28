# QR Code Generator

Generate QR codes with optional logo overlays and custom styles.

## Installation

```bash
uv sync
```

## Usage

### Basic QR Code

```bash
uv run qrgen.py https://r2ware.dev
```

### QR Code with Logo

```bash
uv run qrgen.py https://r2ware.dev -l logo.png -o output.png
```

### QR Code with Custom Style

```bash
uv run qrgen.py https://r2ware.dev -s dots
```

Available styles: `square` (default), `dots`, `rounded`, `gapped`

### QR Code with Logo and Style

```bash
uv run qrgen.py https://r2ware.dev -l logo.png -s dots -o output.png
```

## Example: Logo Overlay

Generate a QR code with a logo:

```bash
uv run qrgen.py https://r2ware.dev -l favicon-only.png -o qr-with-logo.png
```

With dots style:

```bash
uv run qrgen.py https://r2ware.dev -l favicon-only.png -s dots -o qr-with-logo-dots.png
```

## Options

- `url` - The URL to encode (required)
- `-o, --output` - Output filename (default: qrcode.png)
- `-l, --logo` - PNG file to superimpose in the center
- `-s, --style` - Module style: square, dots, rounded, or gapped

## Testing

Run tests:

```bash
uv run python -m pytest test_qrgen.py -v
```

Or with unittest:

```bash
uv run python test_qrgen.py
```