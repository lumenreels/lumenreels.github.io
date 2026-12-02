import subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=720,1280;F='/usr/share/fonts/truetype/noto/'
B=lambda s:ImageFont.truetype(F+'NotoSans-Bold.ttf',s);K=lambda s:ImageFont.truetype(F+'NotoSans-Black.ttf',s);R=lambda s:ImageFont.truetype(F+'NotoSans-Regular.ttf',s)
ids=['2433','32457','4678','44001','13258'];caps=['Fresh pasta, made to order','Grilled and plated daily','Cooked right in front of you','Hot from the oven','Chef-made, every plate'];D=3.5
def cap(txt,i):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);f=B(50)
    words=txt.split();lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=600:cur=t
        else:lines.append(cur);cur=w
    lines.append(cur);y=880
    for l in lines:
        tw=d.textlength(l,font=f);d.rounded_rectangle((W/2-tw/2-22,y,W/2+tw/2+22,y+74),14,fill=(255,214,10,255));d.text((W/2,y+37),l,font=f,fill=(20,20,20,255),anchor='mm');y+=86
    d.text((W/2,1190),'Sample reel by Lumen Reels',font=R(26),fill=(255,255,255,235),anchor='mm')
    im.save('/tmp/cap%d.png'%i)
for i,c in enumerate(caps):cap(c,i)
end=Image.new('RGB',(W,H),(16,20,30));d=ImageDraw.Draw(end)
d.text((W/2,420),'Your restaurant,',font=K(64),fill=(255,255,255),anchor='mm');d.text((W/2,500),'in 15 seconds.',font=K(64),fill=(255,196,80),anchor='mm')
d.text((W/2,640),'Free sample reel.',font=B(46),fill=(255,255,255),anchor='mm');d.text((W/2,710),'Pay only if you love it.',font=B(46),fill=(255,255,255),anchor='mm')
d.text((W/2,1190),'Sample reel by Lumen Reels',font=R(26),fill=(210,210,210),anchor='mm');end.save('/tmp/end.png')
inp=[];fc=[]
for i,v in enumerate(ids):
    inp+=['-ss','1','-t',str(D),'-i','/downloads/video/stock/%s.mp4'%v]
for i in range(5):inp+=['-loop','1','-t',str(D),'-i','/tmp/cap%d.png'%i]
inp+=['-loop','1','-t','3.2','-i','/tmp/end.png','-f','lavfi','-t','20.7','-i','anullsrc=r=44100:cl=stereo']
for i in range(5):
    fc.append('[%d:v]crop=405:720,scale=720:1280,setsar=1,fps=30[v%d];[v%d][%d:v]overlay[s%d]'%(i,i,i,5+i,i))
fc.append('[10:v]fps=30,format=yuv420p[e]')
fc.append(''.join('[s%d]'%i for i in range(5))+'[e]concat=n=6:v=1:a=0,format=yuv420p[out]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fc),'-map','[out]','-map','11:a','-c:v','libx264','-crf','26','-preset','medium','-c:a','aac','-shortest','-movflags','+faststart','/downloads/video/sample_restaurant_en.mp4'],check=True)
