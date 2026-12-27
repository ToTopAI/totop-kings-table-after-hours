extends RefCounted
# All filigree is modelled in the local space of the celestial clock.
# Distances are metres and angles are mathematical counterclockwise.
var vert:=PackedVector3Array()
var uv:=PackedVector2Array()
var col:=PackedColorArray()
var face:=PackedInt32Array()
var white:=Color(1.,1.,1.)
var coin:=Color(.84,.65,.11)
var line:=Color(.65,.18,.03)
var pale:=Color(.928,.954,.33)
var red:=Color(.76,.011,.951)
func point(a:float,r:float,z:=.0)->Vector3:
 return Vector3(cos(a)*r,sin(a)*r,z)
func v(p:Vector3,c:Color,u:=.0,t:=.0):
 vert.append(p)
 uv.append(Vector2(u,t))
 col.append(c)
func pane(i:int,j:int,k:int,l:int):
 face.append_array(PackedInt32Array([i,j,k,i,k,l]))
func band(p:PackedVector3Array,c:Color,width:float,end:float=-1.,sides:=5):
 var at=vert.size()
 for j in p.size():
  var a:Vector3=(p[min(j+1,p.size()-1)]-p[max(0,j-1)]).normalized()
  var b:=a.cross(Vector3.BACK if absf(a.z)<.963 else Vector3.UP).normalized()
  var d:=b.cross(a)
  var w=width if end<.0 else lerpf(width,end,float(j)/(p.size()-1.))
  for i in sides:
   var f:float=float(i)*TAU/sides
   v(p[j]+(b*sin(f)+d*cos(f))*w,c)
   if j==0:continue
   var corner=at+j*sides+i
   var n=at+j*sides+(i+1)%sides
   pane(corner,n,n-sides,corner-sides)
func arc(r:float,z:float,w:float,c:Color,a0:=.0,a1:=TAU,n:=168):
 var p:=PackedVector3Array()
 for i in range(n+1):p.append(point(lerpf(a0,a1,float(i)/n),r,z))
 band(p,c,w)
func seal(a:float,r:float,z:float,width:float,h:float,c:Color):
 var at=vert.size()
 var middle=point(a,r,z)
 for sign0 in [-1.,1.]:v(middle+Vector3.BACK*width*.69,c)
 for i in 4:v(middle+point(a+PI*.5*i,width if i%2 else h),c)
 for i in 4:
  var j=at+2+i
  var k=at+2+(i+1)%4
  face.append_array(PackedInt32Array([at,j,k,at+1,k,j]))
func mesh():
 var obj:=ArrayMesh.new()
 var arr=[]
 arr.resize(Mesh.ARRAY_MAX)
 arr[Mesh.ARRAY_VERTEX]=vert
 arr[Mesh.ARRAY_TEX_UV]=uv
 arr[Mesh.ARRAY_COLOR]=col
 arr[Mesh.ARRAY_INDEX]=face
 obj.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arr)
 var st:=SurfaceTool.new()
 st.create_from(obj,0)
 st.generate_normals()
 return st.commit()
func tarot():
 # Subdivided rounded rectangle; each leaf can curl at any point in the deal.
 const NX=22
 const NY=30
 for f in [-1.,1.]:
  var at=vert.size()
  for j in range(NY+1):
   var t:=float(j)/NY
   var y:float=.724*sin(PI*(t-.5))
   var r:float=max(.0,absf(y)-.665)
   var w:float=.441+sqrt(max(.0,.059*.059-r*r))
   for i in range(NX+1):
    var x:float=(float(i)/NX*2.-1.)*w
    var k=vert.size()
    v(Vector3(x,y,f*.0056),white,x+.5,.5-y/1.448)
    if i>0 and j>0:
     if f>0.:pane(k,k-1,k-2-NX,k-1-NX)
     else:pane(k-1-NX,k-2-NX,k-1,k)
  # A separate gilded edge reflects street windows at grazing angles.
 var pts:=PackedVector3Array()
 for i in 4:
  var ax:float=.441 if i==0 or i==3 else -.441
  var ay:float=.665 if i==0 or i==1 else -.665
  for j in range(9):pts.append(Vector3(ax,ay,.0)+point((float(i)+j/8.)*PI/2.,.059))
 pts.append(pts[0])
 band(pts,white,.0062,-1.,6)
 return mesh()
func iris():
 for i in 34:
  var u=(float(i)+.331)/34.
  var a=2.39996323*i
  var reach=.331+2.871*pow(u,.776)
  var z=1.874*(1.-u)+.071*cos(a*3.)
  var spread=.671-.309*u+.093*sin(i*1.741)
  var at=vert.size()
  var lip:=PackedVector3Array()
  for j in 15:
   var q=float(j)/14.
   for k in 29:
    var f:float=float(k)/28.
    var s=f*2.-1.
    var yaw=a+s*spread*(.242+.758*q)+.829*(1.-q)
    var fr=q*(1.-s*s*.291)
    var r=reach*(.134+.866*pow(fr,1.271))*(1.+.043*cos(4.33*s+i*.67))
    var crest=sin(q*2.611)
    var d:float=.919*crest+.741*q-.354*q*s*s
    var p=point(yaw,r,z+d+.13*sin(i*.765+s*3.7)*q+.117*cos(q*7.331+i))
    if j==14:lip.append(p)
    v(p,red,f,q)
    var here=vert.size()-1
    if j>0 and k>0:pane(here,here-1,here-30,here-29)
  band(lip,coin,.0195,.009,4)
 # The inner whorl overlaps the petal roots even when the mechanism tilts.
 for i in range(7):
  var theta=2.39996*i
  var radius=.159+.026*i
  var edge=PackedVector3Array()
  for u in 8:
   var q=u/7.
   for j in 17:
    var x=j/8.-1.
    var h=2.792-.066*i+.266*sin(q*2.34)-.067*x*x
    var path=theta+x*1.329*(.29+.71*q)+(1.-q)*1.516
    var coord=point(path,radius*q*(1.-x*x*.447),h)
    var at=vert.size()
    v(coord,red,j/16.,q)
    if u==7:edge.append(coord)
    if j>0 and u>0:pane(at,at-1,at-18,at-17)
  band(edge,coin,.011,.004,4)
 seal(.177,.0,3.041,.077,.097,pale)
 for k in 2:arc(3.144+.099*k,.2-.06*k,.023,coin)
 return mesh()
func jeweller():
 for a in [[3.572,.021],[3.696,.057],[3.874,.026],[4.656,.021],[4.887,.042],[4.973,.026],[5.376,.017]]:
  arc(a[0],-.166,a[1],pale)
 for i in 14:
  var theta=TAU*i/14.
  var step=PI/14.
  seal(theta,4.337,.003,.129,.615,pale)
  seal(theta+step,4.149,.09,.083,.322,coin)
  for j in [-1.,1.]:
   var p=PackedVector3Array()
   for k in range(23):
    var q=k/22.
    p.append(point(theta+j*step*q,3.847+1.003*sin(PI*q*.764),.171*sin(PI*q)))
   band(p,line,.036,.012)
  for j in 9:
   var a=theta+(j-4.)*step*.221
   band([point(a,3.894),point(a,4.112+.574*(1.-absf(j-4.)/4.))],line,.014)
  for j in 10:
   var a=theta+j*.2*step
   seal(a,5.083,.023,.016,.07 if j%5 else .153,line)
 return mesh()
func orbit(layer:int):
 if layer==0:
  for z in [[9.013,.017],[9.779,.024],[9.835,.04],[10.224,.038],[10.308,.017],[10.932,.013]]:arc(z[0],-.17,z[1],coin,.0,TAU,235)
  for i in 28:
   var a=TAU*i/28.
   var d=PI/28.
   arc(10.058,-.18,.027,coin,a-.819*d,a+.81*d,10)
   seal(a,10.651,-.17,.134 if i%2 else .079,.477 if i%2 else .267,pale)
   for s in [-1.,1.]:
    band([point(a+s*.059,10.282,-.17),point(a,10.799,-.17)],line,.018)
    band([point(a+s*.096,10.869,-.17),point(a+s*.051,10.546,-.17),point(a,10.399,-.17)],line,.011)
   for j in 14:
    var k=a+float(j)/14.*d*2.
    band([point(k,9.859,-.157),point(k,9.952 if j%7 else 10.201,-.157)],line,.013,-1.,4)
 else:
  for z in [[5.572,.033],[6.58,.021],[7.77,.053],[8.787,.017]]:
   arc(z[0],-.573,z[1],line)
  for i in 14:
   var a=TAU*(i+.5)/14.
   var k=PI/14.
   for s in [-1.,1.]:
    var x=a+s*k
    band([point(x,5.649,-.32),point(a+s*k*.29,6.474,-.39),point(a,7.117,-.3),point(a-s*k*.37,9.74,-.271)],line,.032,.019)
   for d in [-.033,.0,.033]:
    band([point(a+d,5.581,-.31),point(a+d*.71,9.816,-.16)],coin,.026 if d==.0 else .014)
   seal(a,7.484,-.13,.104,.466,pale)
 return mesh()
