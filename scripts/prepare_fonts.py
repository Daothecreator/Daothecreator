"""Build static outlines from the included OFL Inter variable source.
Requires fonttools[woff] and skia-pathops. Profile is the derivative font name.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
root=Path(__file__).resolve().parents[1]/'assets/fonts'
source=TTFont(root/'InterVariable.woff2');source.flavor=None
for label,weight,optical in [('Display',550,32),('Text',430,14)]:
 font=instantiateVariableFont(source,{'wght':weight,'opsz':optical},inplace=False)
 removeOverlaps(font)
 for record in font['name'].names:
  if record.nameID in [1,3,4,6,16,17]:record.string=record.toUnicode().replace('Inter','Profile').encode(record.getEncoding(),errors='replace')
 font.save(root/f'Profile-{label}.ttf')
