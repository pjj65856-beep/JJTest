from PIL import Image, ImageDraw, ImageFilter
import math

W, H = 400, 350
img = Image.new('RGBA', (W, H), (255, 255, 255, 0))
draw = ImageDraw.Draw(img)

# Helper: cubic bezier point sampling
def bezier_curve(p0, p1, p2, p3, steps=100):
    points = []
    for i in range(steps + 1):
        t = i / steps
        t2 = t * t
        t3 = t2 * t
        mt = 1 - t
        mt2 = mt * mt
        mt3 = mt2 * mt
        x = mt3 * p0[0] + 3 * mt2 * t * p1[0] + 3 * mt * t2 * p2[0] + t3 * p3[0]
        y = mt3 * p0[1] + 3 * mt2 * t * p1[1] + 3 * mt * t2 * p2[1] + t3 * p3[1]
        points.append((x, y))
    return points

# Banana outer curve (convex side, top)
outer = bezier_curve((80, 80), (180, 30), (280, 60), (340, 200), 200)

# Banana inner curve (concave side, bottom)
inner = bezier_curve((340, 200), (300, 250), (160, 230), (80, 80), 200)

# Combine to form the banana body polygon
body = outer + list(reversed(inner))

# Draw banana body
draw.polygon(body, fill=(255, 214, 0), outline=(230, 150, 0))

# Inner shadow overlay (gradient-like by drawing a slightly offset polygon)
shadow_outer = bezier_curve((80, 80), (180, 30), (280, 60), (340, 200), 200)
shadow_inner = bezier_curve((340, 200), (290, 245), (150, 225), (75, 85), 200)
shadow_poly = shadow_outer + list(reversed(shadow_inner))
draw.polygon(shadow_poly, fill=(245, 180, 0, 100))

# Ridge highlight
ridge = bezier_curve((95, 100), (160, 70), (240, 100), (320, 175), 200)
for i in range(len(ridge) - 1):
    draw.line([ridge[i], ridge[i+1]], fill=(255, 250, 200, 100), width=2)

# Stem
stem_top = bezier_curve((78, 82), (72, 55), (68, 35), (65, 25), 50)
stem_bot = bezier_curve((65, 25), (70, 20), (78, 25), (82, 78), 50)
stem = stem_top + list(reversed(stem_bot))
draw.polygon(stem, fill=(109, 76, 65), outline=(78, 52, 46))

# Stem cap
draw.ellipse([63, 21, 73, 28], fill=(93, 64, 55))

# Bottom tip
tip_pts = [(330, 200), (345, 195), (340, 210)]
draw.polygon(tip_pts, fill=(62, 39, 35))

# Brown speckles
speckles = [(200, 100, 3), (240, 120, 2.5), (160, 130, 2), (270, 160, 2),
            (145, 170, 2.5), (190, 180, 2), (300, 180, 2), (255, 130, 2)]
for cx, cy, r in speckles:
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(161, 136, 127, 120))

# Save
img.save('banana_svg.png')
print('banana_svg.png created')
