extends RefCounted
# Camera performance. The rail stores footsteps and glances separately. It is
# evaluated in metres, then re-framed vertically when the window is portrait.
const WALK:=[
 [0.,4.352,25.713],[1.4,4.49,23.61],[3.5,4.39,20.69],[5.4,4.325,18.13],
 [8.03,4.51,14.978],[9.956,4.146,12.358],[12.3,4.26,9.078],[13.589,4.336,7.206],
 [14.883,4.552,5.528],[16.2,4.864,3.771],[17.3,5.695,2.414],[18.75,7.091,1.043],
 [20.48,9.02,.089],[21.1,9.532,-.032],[21.47,9.627,-.029],[21.851,9.708,-.03],
 [22.505,10.312,-.054],[23.45,11.326,-.009],[25.081,13.128,-.004],[26.483,14.133,-.914],
 [27.32,14.492,-1.743],[28.309,14.582,-1.991],[28.8,14.583,-1.992]]
# pivot, pitch, roll, horizontal composition via the vertical lens angle
const EYE:=[
 [0.,-13.66,-20.56,.28,60.56],[.725,-17.42,-14.181,-.671,59.714],
 [1.354,-15.4,-5.112,-.196,56.034],[2.549,-11.26,1.553,.371,55.609],
 [3.29,-10.486,4.712,.182,56.171],[4.317,-9.776,10.376,-.741,58.122],
 [5.33,-12.376,19.45,-.532,60.299],[6.82,-11.828,30.124,.447,62.318],
 [7.91,-10.604,35.672,.071,64.728],[9.883,-8.812,41.224,-.619,66.187],
 [10.91,-7.138,38.761,-.33,66.263],[11.623,-3.197,34.587,.147,65.271],
 [12.565,7.981,28.319,-.261,63.444],[13.71,26.1,24.347,-.476,62.886],
 [15.3,51.1,14.579,.786,61.083],[16.383,59.113,10.063,.455,59.626],
 [17.767,66.1,4.626,-.362,58.316],[18.954,78.613,5.287,.283,59.741],
 [19.738,85.486,1.982,.079,61.634],[20.377,89.451,-4.139,.588,62.472],
 [21.249,88.376,-13.526,-.264,61.419],[21.54,88.431,-14.165,-.424,61.611],
 [21.888,88.832,-8.189,-.711,61.774],[22.576,90.694,2.148,.115,63.631],
 [23.186,93.797,4.628,.106,65.131],[24.07,105.713,3.179,.119,63.031],
 [24.933,90.194,1.617,-.4,61.608],[25.729,59.751,-4.315,-1.16,60.883],
 [26.417,31.081,-11.364,-.948,58.941],[27.358,15.901,-21.694,.472,55.997],
 [28.31,13.984,-25.672,.179,53.641],[28.81,13.814,-25.837,.061,53.366]]
const VERTICAL:=[
 [0.,-7.038,3.981,77.626],[.677,-5.321,3.277,78.17],[1.68,-.87,2.653,77.612],
 [2.971,1.614,4.619,77.431],[5.66,.432,1.381,83.466],[7.31,1.173,.311,90.821],[9.931,1.271,.876,93.346],
 [11.931,.817,1.146,90.612],[14.281,.662,-.525,84.141],[16.824,.179,1.077,79.161],
 [19.292,.861,.411,79.736],[21.724,1.162,2.117,83.416],[22.729,-.642,.431,84.127],
 [24.081,-1.721,2.024,82.152],[25.572,-.757,1.159,77.071],[27.441,.281,-1.542,78.779],
 [28.81,-1.413,-.423,78.776]]
const PUSH:=21.461
const LATCH:=1.357
const DURATION:=28.8
var lengths:=PackedFloat32Array()
var traces:Array=[]
var total:=.0
func _init():
 for data in [WALK,EYE,VERTICAL]:
  var curves:Array=[]
  for i in data.size():
   var tangents:Array=[.0]
   for j in range(1,data[0].size()):
    var g:float=0.
    if i>0 and i<data.size()-1:
     var dl:float=data[i][0]-data[i-1][0]
     var dr:float=data[i+1][0]-data[i][0]
     var p:float=(data[i][j]-data[i-1][j])/dl
     var q:float=(data[i+1][j]-data[i][j])/dr
     if p*q>.0:g=(dl+dr)*3./((2.*dr+dl)/p+(2.*dl+dr)/q)
    elif i==0:g=(data[1][j]-data[0][j])/(data[1][0]-data[0][0])
    tangents.append(g)
   curves.append(tangents)
  traces.append([data,curves])
 var last:=track(0,0.)
 for j in (int(60.*DURATION)+4):
  var pos:=track(0,float(j)/60.)
  total+=last.distance_to(pos)
  last=pos
  lengths.append(total)
func track(k:int,t:float)->Vector4:
 var keys=traces[k][0]
 var slope=traces[k][1]
 var i:=0
 while i<keys.size()-2 and t>keys[i+1][0]:i+=1
 var dt:float=keys[i+1][0]-keys[i][0]
 var f=clampf((t-keys[i][0])/dt,.0,1.)
 var x:=Vector4.ZERO
 for j in range(1,keys[0].size()):
  x[j-1]=lerpf(keys[i][j],keys[i+1][j],f*f*(3.-2.*f))+dt*f*(1.-f)*((1.-f)*slope[i][j]-f*slope[i+1][j])
 return x
func travelled(t:float)->float:
 var f:float=clampf(t*60.,.0,float(lengths.size()-2))
 return lerpf(lengths[int(f)],lengths[int(f)+1],f-float(int(f)))
func foot(t:float)->Vector3:
 var p=track(0,t)
 return Vector3(p.x,.0,p.y)
func wobble(p:Vector3,yaw:float,t:float,metres:float,pace:float,lean:=.0)->Vector3:
 var q:float=metres*PI/.742+.717
 var lateral:float=(.0212*sin(q)+.0037*cos(3.*q)+.0058*sin(5.343*t))*pace+.0038*sin(2.041*t)
 var r:float=.113*smoothstep(5.141,5.674,p.x)+.026*smoothstep(10.261,10.721,p.x)
 var b:float=sin(q*2.-.713)+.22*cos(q*4.-1.276)
 var eye:float=1.623+r+(.0215*b+.013*sin(1.42*t))*(.31+.69*pace)+.0031*cos(t*4.541)-lean*.082
 return p+Vector3(cos(yaw),.0,sin(yaw))*lateral+Vector3.UP*eye+Vector3(sin(yaw),0.,-cos(yaw))*lean*.127
func look(ypr:Vector3,t:float,metres:float,pace:float)->Vector3:
 var q:float=metres*PI/.742+.717
 var a:float=.046*sin(1.839*t)+.034*sin(7.33*t)+pace*(.129*cos(q)+.063*sin(3.*q))
 var b:float=.119*sin(2.011*t)-.041*cos(6.628*t)+.107*pace*sin(q*2.+1.176)
 var c:float=.14*cos(1.716*t)+.23*sin(q+.761)*pace
 return Vector3(deg_to_rad(ypr.y+b),-deg_to_rad(ypr.x+a),deg_to_rad(ypr.z+c))
func sample(t:float,portrait:bool)->Array:
 var e=track(1,t)
 if portrait:
  var v:=track(2,t)
  e.x+=v.x
  e.y+=v.y
  e.w=v.z
 var p=foot(t)
 if portrait:p+=Vector3(.058,.0,.246)*smoothstep(26.318,27.794,t)
 var d=travelled(t)
 var v=clampf((travelled(t+.107)-travelled(t-.107))/.284,.0,1.01)
 var push=smoothstep(20.864,21.558,t)*(1.-smoothstep(21.597,22.211,t))
 return [wobble(p,deg_to_rad(e.x),t,d,v,push),look(Vector3(e.x,e.y,e.z),t,d,v),e.w,clampf((t-PUSH)/LATCH,0.,1.),v]
