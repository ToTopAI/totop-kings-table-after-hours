shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
uniform sampler2D paint_chart:filter_nearest,repeat_disable;
uniform sampler2D bark:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D bark_bump:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D wood:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D stone:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D brick:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D timber:source_color,filter_linear_mipmap_anisotropic;
uniform sampler2D wood_bump:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D stone_bump:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D brick_bump:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D timber_bump:hint_normal,filter_linear_mipmap_anisotropic;
uniform sampler2D cards:source_color,filter_linear_mipmap_anisotropic;
uniform sampler3D volume:filter_linear,repeat_disable;
uniform sampler2D contact:filter_linear_mipmap,repeat_disable;
vec3 bounce(vec3 xyz,vec3 norm){
 vec3 t=(xyz+norm*.119-vec3(7.82,.013,-6.86))/vec3(18.451,4.357,13.72);
 float gate=smoothstep(.0,.021,t.x)*(1.-smoothstep(.979,1.,t.x))*(1.-smoothstep(.474,.501,abs(t.z-.5)))*(1.-smoothstep(.973,1.0,t.y));
 vec3 w=clamp(t.xzy,vec3(.0,.0,.023),vec3(1.,1.,.975));
 w.z/=3.;
 vec4 k=vec4(1.,norm*.961);
 vec3 result=vec3(dot(k,texture(volume,w)),dot(k,texture(volume,w+vec3(.0,.0,.333333))),dot(k,texture(volume,w+vec3(.0,.0,.666667))));
 return gate*clamp(result,vec3(.0),vec3(.79,.71,.52));
}
float footprint(vec3 xyz){
 vec2 st=(xyz.xz-vec2(5.,-7.))/vec2(22.,14.);
 vec3 b=texture(contact,st).rgb;
 float w=1.-clamp(dot(b,vec3(.677,.526,.328)),.0,.977);
 return mix(1.,w,(1.-smoothstep(.248,.733,xyz.y))*smoothstep(.0,.014,st.x)*(1.-smoothstep(.477,.501,abs(st.y-.5))));
}
instance uniform vec4 car_paint:source_color=vec4(.367,.012,.016,1.);
instance uniform float parked=0.;
uniform float moment=0.;
uniform float arrival=0.;
varying vec3 model_pos;
varying vec3 wpos;
varying vec3 axis_u;
varying vec3 axis_v;
varying vec2 planar;
varying flat vec4 tone;
varying flat vec4 extra;
varying flat vec3 typ;
varying float ao;
float noise21(vec2 p){
 vec3 f=fract(p.xyx*vec3(.13489,.1561,.1427));
 f+=dot(f, f.yzx+23.551);
 return fract((f.x+f.z)*f.y);
}
float smog(vec2 p){
 vec2 q=floor(p);
 vec2 u=fract(p);
 u=u*u*(3.-2.*u);
 return mix(mix(noise21(q),noise21(q+vec2(1.,0.)),u.x),mix(noise21(q+vec2(0.,1.)),noise21(q+vec2(1.,1.)),u.x),u.y);
}
void vertex(){
 int i=int(UV2.x+.5);
 tone=texelFetch(paint_chart,ivec2(i,0),0);
 extra=texelFetch(paint_chart,ivec2(i,1),0);
 typ=texelFetch(paint_chart,ivec2(i,2),0).rgb;
 ao=UV2.y;
 if(typ.r==10.||typ.r==21.){
  float strength=clamp(VERTEX.y-.54,0.,1.)*.011+clamp(VERTEX.y-2.,0.,3.)*.018;
  VERTEX.x+=strength*(cos(VERTEX.z*.512+VERTEX.x*.617+moment*1.342)+.32*sin(VERTEX.z*3.24+VERTEX.x*2.1+moment*3.261));
  VERTEX.z+=strength*.51*sin(VERTEX.z*2.2+moment*1.662);
 }
 model_pos=VERTEX;
 wpos=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
 vec3 a=abs(NORMAL);
 vec3 u=vec3(1,0,0);
 vec3 v=vec3(0,-1,0);
 if (a.x>=max(a.y,a.z)) u=vec3(0,0,-1);
 if (a.y>max(a.x,a.z)) v=vec3(0,0,1);
 axis_u=normalize(mat3(MODELVIEW_MATRIX)*u);
 axis_v=normalize(mat3(MODELVIEW_MATRIX)*v);
 planar=vec2(dot(u,VERTEX),dot(v,VERTEX));
}
void fragment(){
 int kind=int(typ.r+.1);
 vec3 a=tone.rgb;
 vec3 e=extra.rgb;
 float r=tone.w;
 float mt=extra.w;
 float ct=typ.y;
 float mask=clamp(ao*typ.z,.0,1.);
 float facing=clamp(abs(dot(normalize(NORMAL),normalize(VIEW))),.00001,.999997);
 vec3 wn=(INV_VIEW_MATRIX*vec4(NORMAL,0.0)).xyz;
 vec3 wr=normalize((INV_VIEW_MATRIX*vec4(reflect(-normalize(VIEW),normalize(NORMAL)),0.0)).xyz);
 vec3 vecnm=vec3(0.,0.,1.);
 vec2 p=planar;
 float dep=.0;
 vec3 sheen=vec3(.0);
 if(kind==1){
  vec2 tc=vec2(p.x*.617,p.y*.439)+vec2(.071,.209)*floor((wpos.z-model_pos.z)*.841+.5);
  vec3 al=texture(wood,tc).rgb;
  float pat=clamp(dot(al,vec3(11.94,22.76,3.64)),.078,2.841);
  a*=vec3(.794,1.518,1.862)*mix(.344,1.578,clamp(pat*.719,.0,1.));
  a+=al*vec3(.217,.176,.126);
  r+=.101*(.961-al.r*9.84);
  a*=.74+.26*mask;
  vecnm=texture(wood_bump,tc).xyz*2.-1.;
  dep=.752;
 }else if(kind==2){
  vec3 al=texture(stone,p*.537).rgb*clamp(texture(brick,p*.609).g*4.6+.533,.3,1.6);
  a*=(al*.986+.623);
  vecnm=texture(stone_bump,p*.537).xyz*2.-1.;
  r=clamp(r+.139*al.r,.161,.913);
  dep=.857;
 }else if(kind==3){
  vec3 al=texture(brick,p*.376).rgb;
  a*=al*2.739+.17;
  vecnm=texture(brick_bump,p*.376).xyz*2.-1.;
  dep=.772;
 }else if(kind==4){
  vec3 veins=texture(stone,p*.72).rgb;
  vec2 off=p*.515+veins.rb*.253;
  float wobble=smog(off*2.633)+smog(off*7.6)*.174+smog(off*31.73)*.094;
  float line=abs(wobble-.635);
  float w=max(.001,fwidth(line));
  a*=.56+veins.g;
  a+=(1.-smoothstep(.0,.127,line))*vec3(.008,.009,.013);
  a+=vec3(.104,.059,.028)*(1.-smoothstep(.003,.014+w,line))*min(1.,.021/w);
  vecnm=texture(stone_bump,p*.85).rgb*2.-1.;
  dep=.094;
 }else if(kind==5){
  vec3 cl=texture(stone,p*2.785).rgb;
  a*=cl*.717+.78;
  if(a.g>a.r && wpos.x>10.7){
     a+=vec3(.004,.014,.005)*(.343+texture(brick,p*3.17).r*2.31);e+=vec3(.002,.008,.003);
     float centre=length(wpos.xz-vec2(14.959,-3.523));
     if(centre<1.131 && wpos.y>.944 && wpos.y<.979){
      float thread=texture(stone,wpos.xz*12.673).g;
      float brushed=texture(brick,wpos.xz*4.17).b;
      a*=vec3(.367,.434,.767)*(.743+thread*.396+brushed*.51);
      a*=1.-.714*smoothstep(.489,1.103,centre);
      float foot1=length(wpos.xz-vec2(14.373,-3.782));
      float foot2=length(wpos.xz-vec2(15.612,-3.564));
      vec2 delta=abs(wpos.xz-vec2(14.975,-3.896))-vec2(.329,.081);
      float foot3=length(max(delta,vec2(.0)));
      float edge=min(min(foot1-.059,foot2-.117),foot3);
      a*=.394+.606*smoothstep(.0,.127,edge);
      e*=.341;
      if(moment>28.8) {
       float approach=smoothstep(28.8,31.04,moment);
       vec2 nap=wpos.xz-vec2(14.959,-3.523);
       float footprint_x=max(length(dFdx(nap)),length(dFdy(nap)));
       vec2 uv1=mat2(vec2(.866,-.5),vec2(.5,.866))*nap;
       float grain=smog(uv1*vec2(1491.,783.))-.5;
       float tuft=smog(uv1*vec2(763.,1734.))-.5;
       float visibility=1.-smoothstep(.000397,.00197,footprint_x);
       float weave=visibility*(grain*.374+tuft*.282)+.129*(smog(uv1*256.)-.5);
       float fiber=visibility*max(.0,grain-.256)*max(.0,tuft-.21)*1.95;
       a*=1.+weave*approach;
       e*=1.+weave*approach;
       e+=vec3(.063,.154,.093)*fiber*approach;
      }
     }
    }
  vecnm=texture(stone_bump,p*1.641).xyz*2.-1.;
  dep=.473;
  sheen=(a*vec3(.75,1.317,1.55)+vec3(.021,.008,.007))*pow(1.-facing,3.39);
 }else if(kind==7){
  vec2 q=p*1.286;
  float light=texture(stone_bump,q*.763).r*.492+.124*smog(q*16.3);
  vecnm=texture(stone_bump,q*1.73).rgb*2.-1.;
  dep=.356;
  float ripple=.21*cos(38.*p.x)+.123*sin(6.061*p.x+light*3.);
  e*=(.516+light*.716+ripple)*(1.-.32*sin(wpos.y*2.13+.734)*sin(wpos.x+wpos.z));
  ct=.126;
  e*=.738;
  r=.351;
  a*=.66;
 }else if(kind==8||kind==9){
  if(kind==8){a=car_paint.rgb;mt=.451;}
  r*=.924;
  float edge=pow(1.-facing,3.);
  ct=.948;
  vec3 rims=vec3(.0);
  for (int i=0;i<2;i++){
   float n=2.*float(i)-1.;
   vec3 v=normalize(vec3(n,.27,.11));
   float star=pow(clamp(dot(v,wr),.0,1.),28.);
   rims+=vec3(1.,.314,.075)*star+vec3(.14,.427,.81)*pow(clamp(dot(normalize(vec3(n,.68,.18)),wr),0.,1.),41.);
  }
  vec3 horiz=vec3(.0);
  for(int j=-1;j<=1;j+=2){
   float ss=float(j);
   float k=(ss*10.52-wpos.x)/(wr.x+.000081);
   vec3 hit=wpos+wr*k;
   float cod=abs(fract((hit.z+.73)/4.447)-.5);
   float side=exp(-abs(hit.y-1.922)*.539);
   float beacon=exp(-abs(hit.y-3.379)*3.381);
   float gold=exp(-abs(cod-.348)*27.)*side+beacon*.127;
   horiz+=vec3(.891,.441,.153)*gold*step(.0,k);
   float blue=exp(-abs(hit.z-(ss>0.?13.213:-14.943))*.78)*exp(-abs(hit.y-4.37)*.384);
   horiz+=(ss>0.?vec3(.894,.051,.179):vec3(.051,.371,.897))*blue*step(.0,k);
  }
  e+=rims*(.15+edge*.418)+horiz*(.216+.691*edge);
 }else if(kind==10){
  float q=texture(stone,p*1.35).g;
  a*=q+.814;
  e+=a*(.031+.052*max(.0,wn.y));
  if(wpos.y>3.4){
   e+=vec3(.005,.009,.016)*(.671+wn.y*.462);
   e+=a*vec3(.231,.184,.113)*(1.-smoothstep(.129,2.3,abs(wpos.y-3.614)));
  }
  if(!FRONT_FACING)a*=1.381;
  r=.306+q*.28;
 }else if(kind==11){
  r=.094;
  ct=.83;
  mt=.456;
  a*=.613;
  e+=a*.217;
  e+=vec3(.369,.157,.027)*pow(1.-facing,2.974);
 }else if(kind==12){
  vec3 printed=texture(cards,UV).rgb;
  a=printed;
  e+=printed*.297;
  r=clamp(.57-.361*printed.g,.139,.57);
   vec2 arr=wpos.xz-vec2(14.959,-3.523);
   float angle=atan(arr.x,arr.y);
   float lane=mod((moment-26.074)*1.284,8.214);
   float cue=1.-smoothstep(.0,.267,abs(angle+.913-lane));
   float metal=pow(max(.0,printed.g),1.26);
   e+=vec3(1.,.553,.116)*cue*1.481*metal*step(.0,arr.y)*smoothstep(26.,26.78,moment)*(1.-smoothstep(27.67,28.036,moment));
   mt=.134+.637*metal;r-=.061*metal;
  }else if(kind==25||kind==26){
    float u=pow(.5+.5*sin(wr.x*13.474+wr.z*9.72),7.);
    float wall=pow(1.-facing,1.844);
    if(kind==25){
     a*=.39;
     e*=.23+1.876*wall+.444*u;
     e+=vec3(.359,.083,.012)*pow(.5+.5*cos(102.*wpos.y-.174),13.);
    }else{
     a*=.064;
     e=vec3(.311,.137,.052)*(.412+u)+wall*vec3(.703,.554,.321);
    }
   }else if(kind==23||kind==24){
   float shine=kind==23?smoothstep(27.34,27.984,moment):smoothstep(26.17,27.419,moment);
   float rimlight=1.;
   if(moment>28.8){
    vec2 nn=wpos.xz-vec2(14.959,-3.523);
    vec2 u=vec2(length(nn)*526.,atan(nn.x,nn.y)*12.4);
    float aniso=smog(u);
    float glint=pow(max(.0,cos(1.381*moment+nn.x*11.467+nn.y*8.645)),13.);
    float enter=smoothstep(28.8,30.27,moment);
    rimlight=mix(1.,kind==23?.352+.32*aniso+.512*glint:.846+.163*glint,enter);
    if(kind==23){
     a*=mix(1.,.614+.419*aniso,enter);
     r=mix(r,.269+.323*aniso,enter);
    }
   }
   e+=vec3(1.,.524,.131)*shine*(kind==23?1.217:.871)*rimlight;
  }else if(kind==13){
  vec2 tc=p*.296;
  vec3 al=texture(timber,tc).rgb;
  a*=al*4.+.075;
  vecnm=texture(timber_bump,tc).xyz*2.-1.;
  dep=.497;
  r+=.123*al.g;
 }else if(kind==14){
  float height=mod(wpos.y-1.278,.547);
  float d=wpos.x>23.617?wpos.z:wpos.x-18.138;
  float side=mod(d+.142,.373);
  float glow=pow(max(.0,sin(height*5.745)),1.811);
  float pin=exp(-1.72*length(vec2((side-.186)*4.24,(height-.481)*6.76)));
  e*=.154+.48*glow+.761*pin;
  e+=vec3(.714,.291,.076)*(pin*.287+exp(-height*7.11)*.638);
  a*=.641;ct=.085;
 }else if(kind==15){
  e*=.712;
 }else if(kind==16){
  vec3 thin=texture(wood,p*.826).rgb;
  a*=clamp(.611+thin.r*10.,.276,1.842);
  vecnm=texture(wood_bump,p*.826).xyz*2.-1.;
  dep=.43;
  float light=1.-smoothstep(.073,1.23,abs(wpos.y-2.47));
  e+=vec3(.013,.023,.015)*(.161+light);
 }else if(kind==17){
  float g=abs(wr.y);
  float side=wpos.x>23.81?wr.z:wr.x;
  float stripe=(exp(-abs(side-.647)*11.)+.74*exp(-abs(side+.811)*17.));
  e+=vec3(.72,.392,.121)*stripe*(.21+.613*g);
  e+=vec3(.68,.374,.172)*pow(g,8.);
  a+=.026*(1.-facing)*vec3(.76,.49,.19);
  mt=.354;r=.207;ct=.65;
 }else if(kind==18){
  float distance0=length(VERTEX);
  vec2 d=vec2(model_pos.x,model_pos.y);
  vec2 cell=vec2(floor((d.x+1.27)/2.543),floor((d.y-4.653)/3.291));
  float seed=noise21(cell+floor(wpos.z*.069));
  float x0=fract((d.x+1.271)/2.543)-.5;
  float h=fract((d.y-4.827)/3.291);
  float hv=clamp(h+.064*wr.y,.0,.927);
  float side=abs(wn.x)>.61?wr.z:wr.x;
  float u=x0+.119*side;
  float band=sin(u*146.331+seed*2.+h*.421);
  float bow=cos(u*17.621+3.141*hv+seed*38.);
  float pitch=mix(.017,.158,smoothstep(9.,16.,seed*20.));
  float fold=.237+.763*smoothstep(.023,.071,abs(u-.103*seed)-.047*sin(hv*2.)+pitch);
  float wave=.641+.149*sin(h*5.7)+.153*bow+.133*band;
  float curtain=mix(wave*fold,.456,smoothstep(19.,39.,distance0));
  float pin=exp(-21.11*length(vec2(u*1.163,(hv-.571)*.976)));
  float vignette=.66+.34*(1.-smoothstep(.19,.366,abs(h-.364)));
  a*=.32;
  e*=(curtain+.967*pin)*vignette;
   // The windows are the timing source of the deal. Each of the seven pairs
   // illuminates in three waves before its gold edge tips out into the street.
   float id=round((wpos.z+step(32.,-wpos.z)*9.612)/13.342)+5.;
   if(id>=.0 && id<=6. && wpos.y>4.7 && abs(wpos.x)<11.41){
    float t0=moment-(2.857+id*.314+.234*step(.0,wpos.x));
    float d0=t0-.014*abs(d.x)-.074*abs(d.y-9.31);
    float light=smoothstep(-.639,-.173,d0)*(1.-smoothstep(.039,.714,d0));
    float wave=smoothstep(-.176,.023,d0)*(1.-smoothstep(.083,.349,d0));
    float across=.293+.707*exp(-abs(d.x)*.55);
    float magic=.317+.683*exp(-abs(d.y-9.312)*.39);
    e+=vec3(3.681,1.027,.147)*(light+.774*wave)*across*magic*(.79+.514*curtain);
   }
  e+=vec3(.023,.031,.096)*(.121+.24*(1.-facing));
  r=.16;ct=.453;mt=.417;
 }else if(kind==19){
  float d=length(VERTEX);
  float room=smog(model_pos.zy*2.641+model_pos.xy*.573);
  float haze=mix(1.,.327,smoothstep(16.,145.,d));
  e*=haze*(.53+.643*room);
  a*=.121;
 }else if(kind==20){
  vec2 coord=vec2(p.x*.941,p.y*.817);
  vec3 stain=texture(bark,coord).rgb;
  a=stain*vec3(.661,.631,.713);
  vecnm=texture(bark_bump,coord).rgb*2.-1.;
  dep=.714;
  r=.43;
  mt=.113;
 }else if(kind==21){
  float leafh=clamp(.35+wn.y*.43,.13,.94);
  float n=texture(bark,planar*1.84).r;
  vec3 cc=a;
  a*=clamp(.791+n*1.63,.49,1.261);
  e+=cc*vec3(.179,.164,.132)*leafh;
  float edge=pow(1.-facing,2.21);
  e+=cc*vec3(.17,.12,.041)*edge;
  r=.483;
  mt=.031;
  ct=.084;
 }else if(mt>.53){
  float n=texture(stone,p*2.081).g;
  r+=.127*(n-.373);
  a*=.851+n*.412;
  e+=a*vec3(.077,.065,.081)*(.37+.63*max(.0,wn.y));
  if(wpos.x>9.81 && abs(wpos.z)<1.79){
   float s=0.;
   for(int j=-1;j<=1;j+=2){
    vec3 target=normalize(vec3(9.8,2.187,float(j)*1.589)-wpos);
    float d=clamp(dot(normalize(wr.xz),normalize(target.xz)),0.,1.);
    s+=(pow(d,21.)*.137+pow(d,214.)*.89)*exp(-max(abs(wr.y)-.14,.0)*2.371);
   }
   e+=a*vec3(1.,.71,.316)*s;
  }
 }
 if(abs(wn.z)>.958 && wpos.y>6.019 && abs(wpos.x)>10.582 && abs(wpos.x)<25.477 && kind!=18 && kind!=19){
   vec2 ds=vec2((abs(wpos.x)-10.61)/2.437,(wpos.y-4.552)/3.29);
   vec2 cell=fract(ds);
   vec2 shape=abs(cell-.5);
   float fw=.017;
   float recess=(1.-smoothstep(.223,.239,shape.x))*(1.-smoothstep(.291,.307,shape.y));
   float glass=(1.-smoothstep(.199,.206,shape.x))*(1.-smoothstep(.267,.278,shape.y));
   float frame=smoothstep(.008,.012,shape.x)*smoothstep(.007,.011,abs(cell.y-.423));
   float pier=1.-.66*smoothstep(.438,.479,max(shape.x,shape.y));
   float seed=noise21(floor(ds)+floor(wpos.z*.793));
   float lamp=smoothstep(.716,.812,seed);
   a=a*mix(.697,.069,recess)*pier;
   e+=mix(vec3(.018,.041,.096),vec3(.931,.378,.12),lamp)*glass*frame*(.396+.26*cos(cell.x*24.+seed*7.928));
   mt=mix(mt,.46,glass);
   r=mix(r,.163,glass);
  }
 if(dep>0.){
  NORMAL=normalize(NORMAL+dep*(vecnm.x*axis_u-vecnm.y*axis_v));
 }
 if(wpos.x>10.548 && wpos.x<26.8 && abs(wpos.z)<6.86 && wpos.y<4.7){e*=vec3(.683,.533,.416);}
 if(wpos.x>7.82 && wpos.x<26.35 && wpos.y<4.43 && abs(wpos.z)<6.92){
  vec3 gi=bounce(wpos,wn);
  e+=gi*(a+vec3(.019,.026,.032))*mix(1.763,.623,mt);
  if(wpos.y<.183 && wn.y>.68 && (kind==5 || kind==1)){
   float w=footprint(wpos);
   float g=texture(wood,p*1.718).r;
   a*=w*(.741+2.33*g);
   e*=w;
   mask*=w;
  }
 }
 if(parked>.5)e*=.061;
 ALBEDO=clamp(a+sheen,vec3(0.),vec3(1.));
 if(length(VERTEX)>45. && wpos.y>5.){
  float dist=smoothstep(42.,186.,length(VERTEX));
  e*=mix(1.,.567,dist);
  e+=vec3(.013,.017,.063)*dist;
 }
 EMISSION=clamp(e,vec3(.0),vec3(8.));
 ROUGHNESS=clamp(r,.036,.984);
 METALLIC=mt;
 CLEARCOAT=ct;
 CLEARCOAT_ROUGHNESS=r*.53;
 AO=mask;
 AO_LIGHT_AFFECT=.41;
}