"""After Hours / final grade, title animation, sound mastering & delivery."""
from pathlib import Path
import os,sys,subprocess as sp,json,hashlib,math,time,re
from functools import lru_cache
import numpy as np
import cv2 as cv
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv.setNumThreads(5)
ROOT=Path(__file__).resolve().parent.parent
FONT=ROOT/'assets/font'
FPS=30
DURATIONS={
 'encore':[('one',93),('two',61),('stamp',62),('open',62),('zero',92),('three',80)],
 'demand':[('last',49),('slit',66),('promise',111),('choice',134)],
 'idle':[('watch',64),('kind',63),('sharp',65),('calm',60),('enough',138)],
 'invite':[('press',159),('link',165),('order',186)],
 'quick':[('receipt',57),('hours',147),('monday',66)],
 'escape':[('review',55),('oak',81),('fire',57),('cold',48),('street',149)],
 'witness':[('front',134),('lounge',167),('view',119)],
 'walk':[('pool',54),('rise',68),('rose',74),('sweep',96),('entrance',54),('hinge',84),('reserved',80),('invitation',210)],
 'ice':[('crack',103),('hall',164),('home',93)],
 'city':[('seam',66),('flight',74),('riffle',91),('fan',70),('land',72),('neat',124)],
 'palace':[('red',95),('ascend',74),('peel',73),('edge',69),('fall',83),('true',116)],
 'nope':[('knock',71),('queue',78),('answer',87)],
 'theft':[('loss',44),('drag',76),('disguise',68),('line',62),('circuit',23),('launch',29),('fix',32),('laugh',82)],
 'crystal':[('prism',72),('chorus',176),('lie',112)],
 'kings':[('deal',69),('claim',49),('scan',68),('bell',36),('dare',78),('show',150)],
 'jewels':[('sign',54),('red',54),('invite',96),('change',87),('macro',48),('pair',54),('fan',129)],
 'suite':[('knock',75),('ribbon',72),('rattle',31),('keyhole',41),('shuffle',96),('tag',105)],
 'rain':[('street',79),('lie',177),('cross',138),('ace',116),('return',30)],
 'house':[('dial',114),('code',112),('order',96),('fees',189),('cut',111),('review',106)]}
from slate import NAMES
def clamp(x):return max(0.,min(1.,x))
def ease(a,b,t):
 f=clamp((t-a)/(b-a));return f*f*(3-2*f)
def fade(t,start,end,attack=.18,release=.18):return ease(start,start+attack,t)*ease(end,end-release,t)
def dec(t,a,b):return 1-(1-clamp((t-a)/(b-a)))**3
def slug(tag):return NAMES[tag]
def shots(tag):
 return [(tag+'_'+shot,n) for shot,n in DURATIONS[tag]]
def frames(tag):
 return sum(n for _,n in DURATIONS[tag])
def props(tag):
 return {i:(s,f+1) for i,(s,f) in enumerate((s,f) for s,n in shots(tag) for f in range(n))}
GOLD='#ffd689'; WHITE='#fff6e5'; BONE='#fff5dd'
faces={'serif':'Cormorant-Bold.ttf','italic':'Cormorant-Italic.ttf','small':'Cinzel-SemiBold.ttf','label':'Jost-Medium.ttf','bold':'Jost-Bold.ttf'}
@lru_cache(256)
def title(text,font,px,space,fill,maxw,stroke=0):
 scale=2
 f=ImageFont.truetype(str(FONT/faces[font]),round(px*scale))
 positions=[]
 if not space:
  positions=[(0,text)]
 else:
  offset=0
  for c in text:
   positions.append((offset,c));offset+=f.getlength(c)+space*scale
 w=int(max(p+f.getbbox(c)[2] for p,c in positions))
 gap=round(50*scale)
 canvas=Image.new('RGBA',(w+gap*2,int(scale*px*2.3+gap*2)))
 d=ImageDraw.Draw(canvas)
 for x,token in positions:d.text((x+gap,round(px*scale*1.5+gap)),token,font=f,fill=fill,anchor='ls',stroke_width=round(stroke*scale))
 ink=canvas.crop(canvas.getbbox())
 return ink.resize((maxw,round(ink.height*maxw/ink.width)),Image.Resampling.LANCZOS) if ink.width>maxw else ink
@lru_cache(4)
def emblem():
 return Image.open(ROOT/'assets/art/wordmark.png').convert('RGBA')
@lru_cache(220)
def layer(text,font,px,space,fill,maxw,stroke,w,shadow):
 if font=='brand':
  im=emblem();target=w*px/1080
 else:
  im=title(text,font,px,space,fill,round(2*maxw),stroke);target=w/1080*im.width/2
 if font=='divider':
  pass
 sz=max(1,round(target)),max(1,round(im.height*target/im.width));im=im.resize(sz,Image.Resampling.LANCZOS)
 pad=max(5,round(32*w/1080))
 over=Image.new('RGBA',(im.width+pad*2,im.height+pad*2))
 if shadow:
  m=Image.new('L',over.size)
  m.paste(im.getchannel('A'),(pad,pad+round(4*w/1080)))
  m1=m.filter(ImageFilter.GaussianBlur(w*.004))
  m2=m.filter(ImageFilter.GaussianBlur(w*.012))
  alpha=np.minimum(255,np.asarray(m1,dtype=np.float32)*1.35+np.asarray(m2,dtype=np.float32)*2.0).astype(np.uint8)
  over.putalpha(Image.fromarray(alpha))
 over.alpha_composite(im,(pad,pad))
 data=np.asarray(over).astype('float32')/255
 return data[:,:,2::-1].copy(),data[:,:,3:4].copy()
class Edit:
 def __init__(self,w,h,name):
  self.w=w;self.h=h;self.tag=name;self.sc=w/1080
  y,x=np.ogrid[-1:1:h*1j,-1:1:w*1j]
  self.vig=(1.-.104*(x*x+y*y)**1.5).clip(.71,1.).astype('float32')
  self.lines={}
  self.rng=np.random.default_rng(79)
 def grad(self,top=.24,reverse=False,amount=.65,at=0.0):
  y=np.linspace(0,1,self.h)
  if reverse:y=1-y
  t=np.clip((y-at)/(top-at),0,1)
  mask=(1-amount*(1-t*t*(3-2*t))).astype('float32')
  cv.multiply(self.v,np.broadcast_to(mask[:,None,None],self.v.shape),dst=self.v)
 def paste(self,layerdata,x,y,a):
  pix,alpha=layerdata;hh,ww=alpha.shape[:2]
  left=round(self.w*x-ww/2);top=round(self.h*y-hh/2)
  i0=max(-left,0);i1=min(ww,self.w-left);j0=max(-top,0);j1=min(hh,self.h-top)
  if i0>=i1 or j0>=j1:return
  v=self.v[top+j0:top+j1,left+i0:left+i1]
  f=alpha[j0:j1,i0:i1]*a
  v[:]=v+(pix[j0:j1,i0:i1]-v)*f
 def line(self,text,y,px,font='label',fill=WHITE,space=0,alpha=1.,maxw=865,x=.5,stroke=0,shadow=True):
  if alpha<=.001:return
  self.paste(layer(text,font,px,space,fill,maxw,stroke,self.w,shadow),x,y,alpha)
 def brand(self,y=.175,px=520,a=1.):
  self.line('',y,px,'brand',alpha=a)
 def set(self,raw,frame):
  return self.overlay(self.grade(raw),frame)
 def grade(self,raw):
  v=raw.astype(np.float32)*(1/65535. if raw.dtype==np.uint16 else 1/255.)
  # Restrained film halation, warm specular bloom, deep blue-black toe
  lite=cv.resize(v,(self.w//4,self.h//4),interpolation=cv.INTER_AREA)
  bright=np.maximum(lite-.59,0)
  bloom=.27*cv.GaussianBlur(bright,(0,0),.0029*self.w)+.37*cv.GaussianBlur(bright,(0,0),self.w*.012)
  bloom[:,:,0]*=.89
  v+=cv.resize(bloom,(self.w,self.h),interpolation=cv.INTER_LINEAR)
  v=cv.addWeighted(v,1.032,cv.GaussianBlur(v,(5,5),1.03),-.032,0)
  v*=self.vig[:,:,None]
  v=cv.transform(v,np.array([[.994,.013,.018,.008],[-.004,1.011,.012,.001],[.0,.001,1.012,-.002]],dtype=np.float32))
  return v
 def overlay(self,v,frame):
  self.f=frame;self.t=frame/FPS
  self.v=v
  getattr(self,self.tag)()
  # Fine film grain plus light dither for 10-bit mezzanine.
  noise=self.rng.standard_normal((self.h,self.w),dtype='float32')
  noise*=.0035 if self.w>=900 else .0018
  self.v+=noise[:,:,None]
  return (np.clip(self.v,0,1)*65535+.5).astype('uint16')
 def jewels(self):
  t=self.t
  if 1.8<=t<3.6:
   a=fade(t,2.11,3.5,.19,.15)
   self.grad(.376,True,.842*a,at=.225)
   self.line('Awkward.',.749-(.009*dec(t,2.11,2.52)),90,'italic',BONE,alpha=a,stroke=.6)
  if 3.6<=t<6.8:
   a=fade(t,3.91,6.8,.18,.12);self.grad(.38,True,.81*a,at=.18)
   self.line('Sign in and link',.708+.02*(1-dec(t,3.91,4.27)),58,'label',WHITE,alpha=a)
   self.line('a friend’s referral code.',.752+.023*(1-dec(t,3.97,4.38)),58,'label',WHITE,alpha=fade(t,3.97,6.8,.18,.12))
  if 13.1<=t:
   t-=1.8
   a=dec(t,11.96,12.46);b=dec(t,12.03,12.57);c=dec(t,12.23,12.74)
   self.grad(.29,False,.72*a,.105)
   self.grad(.401,True,.89*b,.249)
   self.brand(.178-.016*a,551,a)
   self.line('Midnight Invitation',.682+.021*(1-b),92,'italic',BONE,alpha=b,stroke=.38,maxw=871)
   self.line('FREE DECK SKIN',.732+.014*(1-c),47,'bold',GOLD,space=5,alpha=c)
   self.line('Link a code. No purchase needed.',.769+.011*(1-c),46,'label',WHITE,alpha=c,maxw=802,x=.476)
 def suite(self):
  t=self.t
  if t<2.5:
   a=fade(t,-.25,2.367,.21,.183)
   self.grad(.28,False,.772*a,.126)
   self.line('The room next door at 2 AM',.153,59,'label',WHITE,alpha=a,maxw=843)
  if t>=11.55:
   a=dec(t,11.55,12.057); b=dec(t,11.78,12.28)
   self.grad(.41,False,.786*a,.27)
   self.brand(.197-.017*a,669,a)
   self.line('Can you read the room?',.276+.02*(1-b),59,'label',WHITE,alpha=b,maxw=831)
 def rain(self):
  t=self.t
  if t<8.84:
   mix=1-ease(8.39,8.84,t)
   # Cool the blacks outside, leave the flame colours alone.
   self.v=cv.transform(self.v,np.array([[1.+.046*mix,.012*mix,.0,.009*mix],[.006*mix,1-.012*mix,.004*mix,.004*mix],[.008*mix,.006*mix,1-.055*mix,.001]],dtype='float32'))
  if t<2.61:
   a=fade(t,.123,2.556,.177,.17)
   self.grad(.388,True,.81*a,.172)
   self.line('Watch the puddle.',.746+.015*(1.-dec(t,.157,.617)),85,'italic',BONE,alpha=a,maxw=849,stroke=.54)
  if 8.265<t<8.93:
   g=np.exp(-((t-8.515)/.112)**2)
   small=cv.resize(self.v,(self.w//8,self.h//8),interpolation=cv.INTER_AREA)
   glow=cv.GaussianBlur(np.maximum(small-.341,0),(0,0),self.h*.013)
   self.v+=cv.resize(glow,(self.w,self.h))*g*1.78
   self.v+=np.array([.13,.26,.358],dtype='float32')*g
  if 14.01<t<17.:
   a=dec(t,14.097,14.644);b=dec(t,14.44,15.062)
   self.grad(.438,False,.866*a,.171)
   self.brand(.199+.023*(1-a),663,a)
   self.line('Even the door bluffs.',.313+.014*(1.-b),84,'italic',BONE,alpha=b,stroke=.63,maxw=827)
 def caption(self,first,second,y1,y2,start,end,px=62,q=54,top=True,initial='label',secondface='label',tint=GOLD):
  t=self.t
  if t<start or t>=end:return
  a=fade(t,start,end,.133,.139);b=fade(t,start+.052,end,.149,.139)
  if top:self.grad(max(.279,y2+.129),False,.878*a,at=y1)
  else:self.grad(max(.327,1.131-y1),True,.874*a,at=1.-y2)
  self.line(first,y1+.018*(1-dec(t,start,start+.413)),px,initial,WHITE,alpha=a,maxw=842)
  if second:self.line(second,y2+.018*(1-dec(t,start+.064,start+.45)),q,secondface,tint,alpha=b,maxw=852)
 def house(self):
  t=self.t
  if t<3.8:
   a=fade(t,-.12,1.76,.152,.187)
   self.grad(.263,False,.761*a,.108)
   self.line('30% of what?',.159-.016*dec(t,-.08,.386),98,'italic',BONE,alpha=a,stroke=.78)
   b=fade(t,1.747,3.8,.224,.129)
   self.grad(.293,False,.66*b,.121)
   self.brand(.181-.019*dec(t,1.751,2.138),581,b)
  if 3.8<=t<226/30:
   a=fade(t,3.813,7.503,.154,.132);b=fade(t,5.207,7.503,.129,.125)
   self.grad(.381,True,.871*a,.241)
   self.line('Buy the full game.',.702+.017*(1-dec(t,3.831,4.187)),67,'label',alpha=a)
   self.line('Share your referral code.',.755+.023*(1-dec(t,5.2,5.581)),58,'label',GOLD,alpha=b)
  if 226/30<=t<322/30:
   self.caption('A friend uses your code','to buy the full game.',.143,.193,7.533,10.713,59,61)
  if 322/30<=t<511/30:
   self.caption('Eligible order','− Transaction fees',.707,.761,10.74,12.792,57,67,False)
   self.caption('− Platform share','10% of the original order total',.707,.761,12.789,17.012,65,52,False)
  if 511/30<=t<622/30:
   a=fade(t,17.034,18.207,.161,.123)
   self.grad(.33,False,.815*a,.141)
   self.line('Your cut?',.179,116,'italic',BONE,alpha=a,stroke=.66)
   self.caption('30% of what’s left.','Eligible referrals only.',.141,.207,18.201,20.726,89,49,True,'italic')
  if t>=622/30:
   a=dec(t,20.881,21.293);b=dec(t,21.365,21.812)
   self.grad(.302,False,.914*a,.128);self.grad(.357,True,.981*b,.196)
   self.brand(.167+.018*(1-a),629,a)
   self.line('Payouts need manual review.',.721+.015*(1-b),57,'label',WHITE,alpha=b,maxw=840)
   self.line('Refunds reverse commissions.',.765+.015*(1-b),51,'label',GOLD,alpha=b,maxw=826)
 def kings(self):
  t=self.t
  if t<2.3:
   a=fade(t,-.23,2.287,.13,.132)
   self.grad(.291,False,.748*a,.141)
   self.line('I had all four kings.',.161-.013*dec(t,-.12,.461),89,'italic',BONE,alpha=a,maxw=841,stroke=.71)
  elif t<118/30:
   a=fade(t,2.3,3.928,.132,.121)
   self.grad(.293,False,.67*a,.107)
   self.line('Their claim',.16+.011*(1.-dec(t,2.3,2.616)),57,'label',WHITE,alpha=a)
  elif t<6.2:
   a=fade(t,3.933,6.191,.117,.134)
   self.grad(.358,True,.811*a,.176)
   self.line('Count them.',.759,81,'italic',BONE,alpha=a,stroke=.63)
  elif 7.4<=t<10:
   a=fade(t,7.401,9.999,.129,.105)
   self.grad(.188,False,.821*a,.126)
   self.line('Call the bluff?',.119+.008*(1.-dec(t,7.4,7.822)),94,'italic',BONE,alpha=a,stroke=.632)
   for i in range(2):
    glow=1.-ease(8.312+i,8.439+i,t)
    r=max(2,round(self.sc*(8+3*glow)))
    if a*glow>.08:
     cv.circle(self.v,(round(self.w*(.47+.06*i)),round(self.h*.166)),r,(.49*a*glow,.82*a*glow,1.*a*glow),-1,lineType=cv.LINE_AA)
  elif 11.73<t:
   a=ease(11.738,11.963,t)
   b=ease(12.241,12.493,t)
   self.grad(.293,False,.866*a,.175)
   self.brand(.203+.015*(1-dec(t,11.76,12.261)),495,a)
   self.grad(.317,True,.88*b,.201)
   self.line('I called. I lost.',.761+.022*(1-dec(t,12.25,12.687)),93,'italic',BONE,alpha=b,stroke=.71)
 def crystal(self):
  t=self.t
  if t<2.4:
   a=fade(t,.024,2.12,.14,.248)
   self.grad(.306,False,.621*a,.148)
   self.line('Headphones on.',.143+.017*(1.-dec(t,.06,.471)),66,'label',WHITE,alpha=a,maxw=818)
  if .706<t<1.191:
   g=math.exp(-((t-.856)/.062)**2)
   self.v+=np.array([.357,.373,.282],dtype='float32')*g
  if t>9.877:
   a=dec(t,9.877,10.423);b=dec(t,9.919,10.357)
   self.grad(.287,False,.879*a,.139)
   self.brand(.123+.016*(1-a),504,a)
   self.grad(.314,True,.854*b,.154)
   self.line('Which one lied?',.748+.016*(1.-b),91,'italic',BONE,alpha=b,stroke=.687)
 def theft(self):
  t=self.t
  if t<1.467:
   a=fade(t,-.172,1.407,.152,.128)
   self.grad(.333,True,.78*a,.153)
   self.line('Who stole the K?',.766-.018*dec(t,-.093,.322),94,'italic',BONE,alpha=a,stroke=.67)
  if 1.467<=t<4.:
   v=1.-ease(3.684,4.,t)
   self.v*=np.array([1.+.072*v,1.+.017*v,1.-.022*v],dtype='float32')
  if 8.33<t<10.9:
   a=math.exp(-((t-8.576)/.051)**2)+math.exp(-((t-10.438)/.073)**2)
   self.v+=np.array([.108,.154,.22],dtype='float32')*a
  if t>=11.15:
   a=dec(t,11.263,11.811);b=dec(t,11.868,12.28)
   self.grad(.319,False,.78*a,.167)
   self.line('Nice try, Q.',.181+.021*(1.-a),111,'italic',BONE,alpha=a,stroke=.632)
   self.grad(.334,True,.78*b,.165)
   self.brand(.729+.013*(1-b),594,b)
 def nope(self):
  t=self.t
  if t<2.36:
   a=fade(t,-.22,2.301,.137,.133)
   self.grad(.216,False,.788*a,.103)
   self.line('One minute till closing.',.116+.014*(1-dec(t,-.137,.371)),62,'label',WHITE,alpha=a)
  if t>5.09:
   pulse=math.exp(-((t-5.266)/.042)**2)
   self.v*=1.-.429*pulse
   glow=np.maximum(self.v-.587,0.)
   glow[:,:,2]*=1.41
   size=max(13,int(self.w*.043))|1
   small=cv.resize(glow,(self.w//4,self.h//4),interpolation=cv.INTER_AREA)
   self.v+=.249*cv.resize(cv.GaussianBlur(small,(0,0),size*.171),(self.w,self.h))
 def palace(self):
  t=self.t
  # Keep the camera flight and change of scale uninterrupted.
  if t<3.09:
   a=fade(t,.061,2.892,.191,.272)
   self.grad(.364,True,.775*a,.214)
   self.line('Watch the top floor.',.741+.016*(1.-dec(t,.066,.532)),82,'italic',BONE,alpha=a,maxw=816,stroke=.62)
  if 12.17<t<12.605:
   # Flecks of reflected light under the impact.
   a=.081*math.exp(-((t-12.271)/.086)**2)
   self.v+=np.array([.09,.481,.913],dtype='float32')*a
  if t>=14.93:
   a=dec(t,14.93,15.311)
   self.grad(.379,True,.931*a,.183)
   self.line('Even the house bluffs.',.744+.018*(1.-a),86,'italic',BONE,alpha=a,maxw=867,stroke=.75)
 def city(self):
  t=self.t
  if t<2.2:
   # Keep the luminous seam free of typography.
   a=fade(t,.043,2.137,.219,.237)
   self.grad(.265,False,.714*a,.101)
   self.line('Midnight on my street.',.149+.014*(1.-dec(t,.066,.529)),63,'label',WHITE,alpha=a,maxw=831)
  if t>=14.257:
   a=dec(t,14.257,14.727)
   self.grad(.331,True,.913*a,.171)
   self.line('New night. New deal.',.751+.016*(1-a),84,'italic',BONE,alpha=a,stroke=.61,maxw=829)
 def ice(self):
  t=self.t
  # Track and soundtrack are circular. Only the real marquee carries the name.
  pass
 def walk(self):
  end=fade(self.t,15.398,17.74 if getattr(self,'coda',False) else 17.142,.318,.349 if getattr(self,'coda',False) else .271)
  if end>0:
   self.grad(.30,False,end*.494,at=.201)
   self.line('We saved you a seat.',.171+.011*(1-end),68,'italic',BONE,alpha=end,maxw=775,stroke=.31)
 def witness(self):
  t=self.t
  from sentinel import apply
  apply(self)
 def escape(self):
  t=self.t
  def review(y,a):
   if a<=.001:return
   art=Image.new('RGBA',(1200,232))
   d=ImageDraw.Draw(art)
   for i in range(5):
    x0=600+(i-2)*223
    pts=[(x0+math.sin(math.pi*j/5)*(97 if j%2==0 else 44),114-math.cos(math.pi*j/5)*(97 if j%2==0 else 44)) for j in range(10)]
    if i==0:d.polygon(pts,fill='#ffb545')
    else:d.line(pts+[pts[0]],fill='#fff3da',width=11,joint='curve')
   z=max(12,round(self.w*.423))
   fg=art.resize((z,round(z*232/1200)),Image.Resampling.LANCZOS)
   over=Image.new('RGBA',(fg.width+42,fg.height+42))
   al=Image.new('L',over.size)
   al.paste(fg.getchannel('A'),(21,23))
   over.putalpha(al.filter(ImageFilter.GaussianBlur(max(2.,self.sc*4.5))).point(lambda p:min(255,p*2.71)))
   over.alpha_composite(fg,(21,21))
   v=np.asarray(over).astype('float32')/255
   self.paste((v[:,:,2::-1],v[:,:,3:4]),.484,y,a)
  if t<1.798:
   a=fade(t,-.18,1.682,.175,.204)
   self.grad(.329,False,.776*a,.161)
   review(.132,a)
   self.line('Great drinks.',.214,98,'italic',BONE,alpha=a,x=.484,stroke=.74,maxw=816)
  if 5.4<t<6.5:
   a=fade(t,5.422,6.46,.111,.112)
   self.grad(.274,False,.672*a,.114)
   self.line('Same table.',.159,78,'italic',BONE,alpha=a,x=.484,stroke=.58)
  if t>=10.838:
   a=dec(t,10.842,11.32)
   b=dec(t,11.089,11.56)
   c=dec(t,11.342,11.843)
   self.grad(.319,False,.767*a,.164)
   self.grad(.332,True,.793*c,.181)
   review(.132,a)
   self.line('Still trying to leave.',.212+.011*(1.-b),87,'italic',BONE,alpha=b,x=.484,stroke=.81,maxw=857)
   self.brand(.738+.023*(1.-c),485,c)
 def quick(self):
  t=self.t
  if t<1.9:
   # The audience can read the promise before the printer reveals 11:58.
   a=fade(t,-.187,1.868,.174,.228)
   self.grad(.318,False,.848*a,.157)
   self.line('Bed by midnight.',.152+.009*(1.-dec(t,-.19,.38)),82,'italic',BONE,alpha=a,x=.483,maxw=819,stroke=.66)
  if t>=6.81:
   a=dec(t,6.831,7.184);b=dec(t,6.997,7.394)
   self.grad(.334,False,.831*a,.18)
   self.line('One quick game,',.135+.013*(1.-a),79,'italic',BONE,alpha=a,x=.481,stroke=.613)
   self.line('they said.',.188+.011*(1.-b),76,'italic',BONE,alpha=b,x=.481,stroke=.64)
   self.grad(.321,True,.86*b,.246)
   self.brand(.736,441,b)
 def invite(self):
  t=self.t
  creator=os.getenv('KT_CREATOR_CUT','')=='1'
  code=os.getenv('KT_CREATOR_PRINT','') if creator else ''
  self.grad(.246,False,.739,.141)
  self.grad(.319,True,.884,.238)
  if t<1.849:
   a=fade(t,-.212,1.849,.153,.153)
   self.line('A free deck skin.' if creator else 'They get a free deck skin.',.129,56,'label',BONE,alpha=a,maxw=821,x=.482)
   self.line('Just link my code.' if creator else 'What do you get?',.179+.009*(1-dec(t,.0,.273)),72,'italic',GOLD,alpha=a,maxw=815,x=.481,stroke=.35)
  if 1.824<=t<4.214:
   if creator:
    a=fade(t,1.834,4.173,.153,.161)
    self.line('Buying the full game',.126,53,'label',WHITE,alpha=a,maxw=819,x=.483)
    self.line('unlocked my code.',.176,66,'serif',GOLD,alpha=a,maxw=814,x=.483)
   else:
    a=fade(t,1.834,4.173,.153,.161)
    self.line('Own the full game?',.127,61,'serif',BONE,alpha=a,x=.484)
    self.line('Share your referral code.',.178,51,'label',GOLD,alpha=a,maxw=833,x=.484)
  if 4.16<=t<7.706:
   a=fade(t,4.163,7.706,.161,.172)
   self.line('Sign in' if creator else 'Your friend signs in',.128,57,'label',BONE,alpha=a,x=.481)
   self.line('and link my code.' if creator else 'and links your code.',.177,63,'serif',GOLD,alpha=a,x=.481,maxw=824)
  if 7.67<=t<10.931:
   a=fade(t,7.679,10.916,.188,.171)
   self.line('Free deck skin',.125,67,'bold',GOLD,alpha=a,x=.481,maxw=821)
   self.line('No purchase needed.',.177,52,'label',BONE,alpha=a,x=.481)
  if 10.874<=t<13.473:
   a=fade(t,10.885,13.427,.141,.162)
   self.line('If you buy' if creator else 'If they buy',.127,56,'label',WHITE,alpha=a,x=.481)
   self.line('the full game…',.175,68,'serif',GOLD,alpha=a,x=.481)
  if t>=13.379:
   a=dec(t,13.406,13.681)
   self.line('Eligible orders only.' if creator else 'Eligible orders can',.127,54,'label',WHITE,alpha=a,maxw=824,x=.48)
   self.line('Payouts are reviewed.' if creator else 'earn you a commission.',.174,65,'serif',GOLD,alpha=a,maxw=833,x=.48)
  if creator:
   self.line(('Ad  •  My code   '+code) if code else 'Ad  •  My code is in the caption.',.737,48,'bold',GOLD,maxw=788,x=.474)
   self.line('I may earn a commission if you buy.',.772,46,'label',BONE,x=.474,maxw=793)
  elif t<7.65:
   self.brand(.753,446,fade(t,-.222,7.657,.197,.154))
  elif t<10.98:
   self.line('Midnight Invitation',.752,72,'italic',GOLD,alpha=fade(t,7.651,10.984,.189,.162),stroke=.593,x=.486,maxw=802)
  else:
   a=dec(t,11.141,11.442)
   self.line('Payouts are reviewed.',.733,53,'label',BONE,alpha=a,x=.476)
   self.line('Refunds reverse commissions.',.772,47,'label',WHITE,alpha=a,x=.476,maxw=774)
 def idle(self):
  t=self.t
  if t<2.113:
   a=fade(t,-.171,2.108,.156,.217)
   self.grad(.286,False,.694*a,.08)
   self.line('I went AFK',.134,67,'bold',WHITE,alpha=a,x=.48,maxw=829)
   self.line('for 15 seconds.',.198,89,'italic',GOLD,alpha=fade(t,.139,2.108,.154,.232),x=.481,maxw=819,stroke=.58)
  if t>=10.06:
   a=dec(t,10.161,10.554)
   b=dec(t,10.613,10.923)
   self.grad(.319,True,.857*a,.173)
   self.grad(.297,False,.716*b,.117)
   self.line('I didn’t play a card.',.707,60,'label',WHITE,alpha=a,x=.488,maxw=833)
   self.line('They did all the talking.',.762,74,'italic',GOLD,alpha=b,x=.482,maxw=841,stroke=.69)
   self.brand(.16,482,dec(t,10.811,11.214))
 def demand(self):
  t=self.t
  if 226<=self.f<=231:
   a=1.-ease(225.3,231.4,self.f)
   # Finish the whip through the lens. The dissolve ends before the door plaques move.
   r=cv.resize(self.v,(self.w//4,self.h//4),interpolation=cv.INTER_AREA)
   r=cv.GaussianBlur(r,(0,0),self.w*.00734*a+.22,sigmaY=self.w*.00349*a+.23)
   r=cv.resize(r,(self.w,self.h),interpolation=cv.INTER_LINEAR)
   self.v=cv.addWeighted(self.v,1.-a,r,a*(1.-.58*a),0.)
  if t<1.6334:
   a=fade(t,-.128,1.6,.151,.172)
   self.grad(.323,False,.711*a,.105)
   self.line('You won the hand.',.161,92,'italic',BONE,alpha=a,maxw=831,stroke=.56,x=.489)
  if 1.64<=t<3.711:
   a=fade(t,1.708,3.613,.216,.163)
   self.grad(.283,False,.727*a,.086)
   self.line('Then this came back.',.163,72,'serif',GOLD,alpha=a,maxw=819,x=.489)
  if t>=9.271:
   a=dec(t,9.313,9.712);b=dec(t,9.576,9.976)
   self.grad(.324,False,.791*a,.104)
   self.grad(.382,True,.88*b,.222)
   self.line('What would',.151,69,'serif',WHITE,alpha=a,x=.489,maxw=844)
   self.line('you ask for?',.214,99,'italic',GOLD,alpha=b,x=.487,maxw=849,stroke=.67)
   self.brand(.739,494,dec(t,9.707,10.089))
  self.v*=1.-.33*ease(11.518,11.986,t)
 def encore(self):
  t=self.t
  if t<1.415:
   a=fade(t,-.211,1.396,.209,.291)
   self.grad(.341,False,.767*a,.09)
   self.line('You beat Vanessa.',.159,79,'italic',BONE,alpha=a,maxw=837,stroke=.5,x=.481)
  if 3.19<=t<5.421:
   a=fade(t,3.279,5.253,.16,.136)
   self.grad(.315,False,.782*a,.102)
   self.line('“I brought my sister.”',.171,75,'italic',GOLD,alpha=a,maxw=844,stroke=.513,x=.483)
  if 6.121<=t<8.169:
   a=fade(t,6.153,8.166,.179,.171)
   self.grad(.341,False,.823*a,.141)
   self.line('“You know,',.139,67,'italic',WHITE,alpha=a,maxw=837,x=.481,stroke=.51)
   self.line('we have a friend.”',.198,74,'italic',GOLD,alpha=a,maxw=849,x=.483,stroke=.54)
  if 10.427<=t<12.321:
   a=fade(t,10.433,12.326,.187,.157)
   self.grad(.325,False,.823*a,.113)
   self.line('“She’s never lost.”',.139,78,'italic',GOLD,maxw=825,x=.481,alpha=a,stroke=.49)
  if t>=12.333:
   a=dec(t,12.361,12.634);b=dec(t,12.704,13.048)
   self.grad(.326,False,.812*a,.117)
   self.grad(.335,True,.821*b,.209)
   self.line('You beat both sisters.',.132,56,'label',BONE,alpha=a,x=.48,maxw=839)
   self.line('Can you beat the ace?',.195,81,'italic',GOLD,alpha=b,x=.48,stroke=.65,maxw=848)
   self.brand(.738,485,b)
def master_audio(tag):
 s=ROOT/'edit/audio'/f'{tag}-mix.wav'
 dst=ROOT/'edit/audio'/f'{tag}-master.wav'
 ff=['ffmpeg','-hide_banner','-nostats','-y','-i',str(s)]
 spec='loudnorm=I=-15.0:LRA=8.0:TP=-1.85'
 out=sp.run(ff+['-af',spec+':print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
 data=json.loads(out.stderr[out.stderr.rfind('{'):out.stderr.rfind('}')+1])
 (ROOT/'edit/audio'/f'{tag}-meter.json').write_text(json.dumps(data,indent=2))
 args=spec+f":measured_I={data['input_i']}:measured_LRA={data['input_lra']}:measured_TP={data['input_tp']}:measured_thresh={data['input_thresh']}:offset={data['target_offset']}:linear=true,aresample=48000"
 sp.run(ff+['-loglevel','error','-af',args,'-ar','48000','-c:a','pcm_s24le',str(dst)],check=True)
 return dst
def encode(tag,prev=False,source=None,saves=(),cover=False):
 if tag=='walk':
  import walkcut
  return walkcut.draw('ivory',prev)
 w=360 if prev else 1440;h=w*16//9;editor=Edit(w,h,tag)
 folder=source or ('previews' if prev else 'renders')
 data=props(tag)
 def frame(f):
  s,i=data[f]
  p=ROOT/folder/s/('f%04d.png'%i)
  from neg16 import camera_read
  r=camera_read(p)
  if r is None:raise FileNotFoundError(p)
  if r.shape[:2]!=(h,w):r=cv.resize(r,(w,h),interpolation=cv.INTER_AREA)
  if s=='ice_hall' and i>=153:
   # Two render scales. Blend matching views, with independent lighting, over the last 12 frames.
   handle=ROOT/folder/'ice_resolve'/('f%04d.png'%(i-152))
   if handle.exists() or not prev:
    z=camera_read(handle)
    if z is None:raise FileNotFoundError(handle)
    if z.shape[:2]!=(h,w):z=cv.resize(z,(w,h),interpolation=cv.INTER_AREA)
    a=ease(152,165,i)
    r=cv.addWeighted(r,1-a,z,a,0)
  return editor.set(r,f)
 if saves:
  for f in saves:
   img=frame(f)
   cv.imwrite(str(ROOT/'proof'/(tag+str(f)+'.png')),(img>>8).astype('uint8'))
  return
 audiofile=master_audio(tag)
 outname=ROOT/('previews/'+slug(tag)+'.mp4' if prev else 'masters/'+slug(tag)+'.mov')
 dest=outname.with_name(outname.stem+'-working'+outname.suffix)
 args=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr48le','-video_size',f'{w}x{h}','-framerate','30','-i','pipe:0','-i',str(audiofile),'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-threads','7','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-ar','48000']
 if prev:args+=['-pix_fmt','yuv420p','-c:v','libx264','-crf','14','-c:a','aac','-b:a','224k','-movflags','+faststart']
 else:args+=['-pix_fmt','yuv422p10le','-c:v','prores_ks','-profile:v','3','-vendor','apl0','-c:a','pcm_s24le','-movflags','+write_colr']
 args+=[str(dest)]
 (ROOT/'logs'/('cut-'+tag+('-prev' if prev else '')+'.json')).write_text(json.dumps(args,indent=2))
 start=time.time()
 with sp.Popen(args,stdin=sp.PIPE) as proc:
  for f in range(len(data)):
   pic=frame(f)
   proc.stdin.write(memoryview(np.ascontiguousarray(pic)))
   if f%50==0:print('Composited',f,len(data),time.time()-start,flush=True)
  proc.stdin.close()
  if proc.wait()!=0:raise RuntimeError('mux failed')
 dest.replace(outname);print(outname,flush=True)
def publish(tag,folder='release'):
 src=ROOT/'masters'/(slug(tag)+'.mov');target=ROOT/folder/(slug(tag)+'.mp4')
 candidate=ROOT/'edit'/(slug(tag)+'-candidate.mp4')
 args=['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','3','-filter_threads','2','-i',str(src),'-map','0:v:0','-map','0:a:0','-vf','scale=1080:1920:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-c:v','libx264','-profile:v','high','-level:v','4.2','-crf','15','-preset','slow','-maxrate','23500k','-bufsize','44000k','-g','60','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-threads','4','-movflags','+faststart','-metadata','title=King’s Table | '+slug(tag)[3:].replace('-',' '),str(candidate)]
 (ROOT/'logs'/('publish-'+tag+'.json')).write_text(json.dumps(args,indent=2))
 sp.run(args,check=True)
 verify_release(tag,candidate,target)
def verify_release(tag,candidate,target,w=1080,h=1920,duration=None,rate=30):
 target.parent.mkdir(exist_ok=True,parents=True)
 wb=ROOT/'tools/video_workbench.py'
 if not wb.exists():wb=Path('E:/CodexData/CodexHome/skills/video-editing/scripts/video_workbench.py')
 r=ROOT/'proof'/(target.stem+'-validation.json')
 sp.run([sys.executable,str(wb),'validate',str(candidate),'--report',str(r),'--width',str(w),'--height',str(h),'--duration',str(frames(tag)/FPS if duration is None else duration),'--duration-tolerance','.055','--fps',str(rate),'--audio-rate','48000','--video-streams','1','--audio-streams','1','--codec','h264','--pixel-format','yuv420p','--lufs','-15','--true-peak','-1'],check=True)
 verified=json.loads(r.read_bytes())
 stream=next(t for t in verified['probe']['streams'] if t['codec_type']=='video') if 'probe' in verified and 'streams' in verified['probe'] else json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',candidate]))['streams'][0]
 assert [stream.get(f) for f in ('color_space','color_primaries','color_transfer')]==['bt709']*3,stream
 verified['checks']['rec709']=True
 r.write_text(json.dumps(verified,indent=2,ensure_ascii=False),encoding='utf8')
 if target.exists():
  if hashlib.sha256(target.read_bytes()).digest()!=hashlib.sha256(candidate.read_bytes()).digest():
   history=ROOT/'edit/history';history.mkdir(exist_ok=True);target.rename(history/(target.stem+'-'+time.strftime('%H%M%S')+'.mp4'))
 candidate.replace(target)
 r.write_text(r.read_text().replace(str(candidate).replace(chr(92),chr(92)*2),str(target).replace(chr(92),chr(92)*2)))
 print('Verified',target,flush=True)
if __name__=='__main__':
 tag=sys.argv[1]
 if '--publish' not in sys.argv:
  encode(tag,prev='--preview' in sys.argv,saves=[int(x) for x in sys.argv[2:] if x.isdigit()])
 if '--deliver' in sys.argv or '--publish' in sys.argv:publish(tag)
