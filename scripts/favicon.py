# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools[woff]>=4.47", "pillow>=10.1"]
# ///
"""Draw the favicons from the site's own JetBrains Mono: a "B" in Snow on Dusk.

Writes, into static/:
  favicon.svg           for browsers that take SVG (most);
  favicon.ico           16, 32 and 48 px, for the rest;
  apple-touch-icon.png  180 px for iOS home screens, full bleed, because iOS
                        rounds the corners itself.

Run from the repo root with `make favicon`.
"""

import io
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont

LETTER = "B"
# The heaviest weight the subset carries: thinner strokes blur at 16 px.
WEIGHT = 600
SNOW, DUSK = "#ffffff", "#4f6379"
# The letter's height as a share of the icon's, and the corner radius as a
# share of its side.
CAP = 0.58
RADIUS = 0.18
# Raster icons are drawn this many times larger, then scaled down, which
# antialiases the edges evenly.
SUPERSAMPLE = 8

STATIC = Path("static")
font = instantiateVariableFont(TTFont(STATIC / "fonts/jetbrains-mono.woff2"), {"wght": WEIGHT})


def svg() -> str:
	"""The glyph's outline as an SVG path, centred on a rounded square."""
	glyphs = font.getGlyphSet()
	glyph = glyphs[font.getBestCmap()[ord(LETTER)]]
	bounds = BoundsPen(glyphs)
	glyph.draw(bounds)
	xmin, ymin, xmax, ymax = bounds.bounds
	height = ymax - ymin
	side = round(height / CAP)
	# Font units point up and SVG units down: flip y while centring the ink.
	dx = (side - (xmax - xmin)) / 2 - xmin
	dy = ymax + (side - height) / 2
	pen = SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
	glyph.draw(TransformPen(pen, (1, 0, 0, -1, dx, dy)))
	return (
		f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}">'
		f'<rect width="{side}" height="{side}" rx="{round(side * RADIUS)}" fill="{DUSK}"/>'
		f'<path fill="{SNOW}" d="{pen.getCommands()}"/></svg>\n'
	)


def raster(size: int, rounded: bool) -> Image.Image:
	"""The same icon at size × size pixels."""
	big = size * SUPERSAMPLE
	icon = Image.new("RGBA", (big, big), (0, 0, 0, 0))
	draw = ImageDraw.Draw(icon)
	if rounded:
		draw.rounded_rectangle((0, 0, big - 1, big - 1), radius=round(big * RADIUS), fill=DUSK)
	else:
		draw.rectangle((0, 0, big, big), fill=DUSK)

	ttf = io.BytesIO()
	font.save(ttf)
	ttf.seek(0)
	units = font["head"].unitsPerEm
	cap = font["OS/2"].sCapHeight
	face = ImageFont.truetype(ttf, size=round(big * CAP * units / cap))
	# Draw the letter on its own layer and centre its ink, not its advance box.
	layer = Image.new("L", (big * 2, big * 2), 0)
	ImageDraw.Draw(layer).text((big // 2, big // 2), LETTER, font=face, fill=255)
	ink = layer.crop(layer.getbbox())
	icon.paste(SNOW, ((big - ink.width) // 2, (big - ink.height) // 2), ink)
	return icon.resize((size, size), Image.LANCZOS)


(STATIC / "favicon.svg").write_text(svg())
raster(48, rounded=True).save(
	STATIC / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)],
	append_images=[raster(16, rounded=True), raster(32, rounded=True)],
)
raster(180, rounded=False).convert("RGB").save(STATIC / "apple-touch-icon.png", optimize=True)
for name in ("favicon.svg", "favicon.ico", "apple-touch-icon.png"):
	print(f"static/{name}: {(STATIC / name).stat().st_size} bytes")
