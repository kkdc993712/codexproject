"""Typeset original film titles and subtitles as individual coverage masks."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import struct
serif='/usr/share/fonts/opentype/noto/NotoSerifCJK-'
brush='assets/brush.ttf'
roman='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
out=open('build/type','wb')
def mask(line,size,tracking,font=serif+'Bold.ttc'):
    face=ImageFont.truetype(font,size,index=2 if font.endswith('.ttc') else 0)
    mask=Image.new('L',((size+tracking)*len(line)+100,size*2))
    pen=ImageDraw.Draw(mask)
    x=32
    for c in line:
        pen.text((x,size),c,font=face,anchor='lm',fill=255)
        x+=face.getlength(c)+tracking
    mask=mask.crop(mask.getbbox())
    out.write(struct.pack('<II',*mask.size))
    out.write(mask.tobytes())
for line in [
'泰山的清晨，从一道弧开始',
'十八盘，一步一步把人送上云端',
'挑山工的扁担，弯成另一道弧',
'晨光落在岱庙的琉璃瓦上',
'风一过，檐角就有了声音',
'一勺面糊，在热鏊子上转个圈',
'最脆的那一口，留给你',
'一双手，撑起一台戏',
'一盏灯，照活了泰山皮影',
'东平湖上，船尾写下一弯金色',
'桨声渐远，水把夕阳留了下来',
'山下，万家灯火次第亮起']:
    mask(line,38,5)
mask('一弧山河',148,9,brush)
mask("T A I ’ A N     •     S H A N D O N G",21,2,roman)
mask('泰安',231,12,brush)
mask('登 泰 山    保 平 安',35,5,serif+'Regular.ttc')
mask("T A I ’ A N",23,5,roman)
mask('泰',29,0,brush)
mask('安',29,0,brush)
