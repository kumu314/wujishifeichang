"""Usage: python tools/font.py path/to/NotoSansSC.ttf. Keep OFL.txt with the subset."""
from pathlib import Path
import sys
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
p=Path(__file__).resolve().parents[1]/'project'
s=(p/'Flight.gd').read_text(encoding='utf8')
font=TTFont(sys.argv[1])
sub=subset.Subsetter();sub.populate(text=s+''.join(map(chr,range(32,127))))
sub.subset(font)
font=instantiateVariableFont(font,{'wght':610},inplace=True)
for record in font['name'].names:
 if record.nameID in [1,3,4,6,16,17]:
  record.string=('FiveFlightSans' if record.nameID!=17 else 'Regular').encode(record.getEncoding())
font.save(p/'assets/Flight.ttf')
print('Subset glyphs',len(font.getBestCmap()))

