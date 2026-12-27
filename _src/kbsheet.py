import sys
from PIL import Image
pre=sys.argv[1]; names=sys.argv[2].split(','); scale=float(sys.argv[3]) if len(sys.argv)>3 else 0.5
ims=[Image.open(f'{pre}_{n}.png') for n in names]
W=sum(i.width for i in ims)+12*(len(ims)-1); H=max(i.height for i in ims)
sheet=Image.new('RGB',(W,H),(70,70,70)); x=0
for i in ims: sheet.paste(i,(x,0)); x+=i.width+12
sheet=sheet.resize((int(W*scale),int(H*scale))); sheet.save(pre+'_sheet.png'); print(sheet.size)
