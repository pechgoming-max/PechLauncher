import glob,os,re
from PIL import Image,ImageDraw,ImageFilter
def edit(f,fn):
    s=open(f,encoding='utf-8').read(); n=fn(s)
    if n!=s: open(f,'w',encoding='utf-8').write(n)
def man(s):
    s=s.replace('android:name=".CustomControlsActivity"','android:name="net.kdt.pojavlaunch.CustomControlsActivity"')
    return s.replace('net.kdt.pojavlaunch.debug','com.pechlauncher')
edit('d/AndroidManifest.xml',man)
def res(s):
    for k,v in dict(application_package='com.pechlauncher',shareProviderAuthority='com.pechlauncher.controlfolder',
        storageProviderAuthorities='com.pechlauncher.gamefolder',app_short_name='PechLauncher',app_name='PechLauncher').items():
        s=re.sub(r'(<string name="%s"[^>]*>).*?(</string>)'%k,r'\g<1>%s\2'%v,s)
    return s
for f in glob.glob('d/res/values*/strings.xml'): edit(f,res)
edit('d/apktool.yml',lambda s:re.sub(r'versionName: .*','versionName: 1.0.0',s))
# original icon: pixel "P" on a dark-pink to purple hexagon
S=432; bg=Image.new('RGBA',(S,S))
g=ImageDraw.Draw(bg)
for y in range(S):
    t=y/S; g.line([(0,y),(S,y)],fill=(int(190-110*t),int(24+6*t),int(110+80*t),255))
m=Image.new('L',(S,S),0); h=[(216,8),(400,112),(400,320),(216,424),(32,320),(32,112)]
ImageDraw.Draw(m).polygon(h,fill=255)
ic=Image.new('RGBA',(S,S)); ic.paste(bg,(0,0),m); d=ImageDraw.Draw(ic)
d.line(h+[h[0]],fill=(255,120,200,255),width=10,joint='curve')
for r,row in enumerate(['11110','11011','11011','11110','11000','11000','11000']):
    for c,v in enumerate(row):
        if v=='1': d.rectangle([136+c*34,101+r*34,136+c*34+31,101+r*34+31],fill=(255,235,250,255))
ic.save('icon.png')
for f in glob.glob('d/res/mipmap-anydpi*/ic_launcher*.xml'): os.remove(f)
for dn,px in dict(mdpi=48,hdpi=72,xhdpi=96,xxhdpi=144,xxxhdpi=192).items():
    for n in ('ic_launcher','ic_launcher_round'):
        for o in glob.glob(f'd/res/mipmap-{dn}/{n}.*'): os.remove(o)
        ic.resize((px,px),Image.LANCZOS).save(f'd/res/mipmap-{dn}/{n}.png')
