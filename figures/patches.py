"""A photo, and the same photo cut into the 8 by 8 patches vitrax reads. Usage: patches.py flower.jpg
Photo: vultilion on Flickr, CC BY 2.0 (ships with scikit-learn)."""
import sys
from PIL import Image
p = Image.open(sys.argv[1]).convert('RGB').crop((98, 0, 522, 424)); P, GAP, MID = 53, 7, 60
side = 8*P + 7*GAP
out = Image.new('RGB', (2*side + MID, side), 'white')
out.paste(p.resize((side, side), Image.LANCZOS), (0, 0))
for n in range(64):
    r, c = divmod(n, 8)
    out.paste(p.crop((c*P, r*P, c*P + P, r*P + P)), (side + MID + c*(P + GAP), r*(P + GAP)))
out.save('images/patches.jpg', quality=88, subsampling=0, optimize=True); print(out.size)
