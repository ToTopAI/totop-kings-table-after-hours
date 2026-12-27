"""Preflight the No. 06 practical insert, in the model's world coordinates.
Measures decorated stock against the case, receipt, printer, counter, tumbler.
"""
import numpy as np
from scipy.spatial.transform import Rotation
def check(shift=.061,skew=.693,start=-.09,finish=.091,dx=.041,x2=.051,y=-.018,printer=-1.016):
 a=np.linspace(0,1,451)
 phase=np.clip(a+.068*np.sin(2*np.pi*a),0,1)
 u=a;v=np.sin(np.pi*phase)
 R=Rotation.from_euler('xyz',np.array([-np.pi+np.pi*phase,.297*np.sin(phase*(2*np.pi))+.13*v,start+(finish-start)*u+skew*v]).T).as_matrix()
 x=np.array([dx+shift*v+(x2-dx)*u,y-.089*v,.008+1.189*v]).T
 grid=np.array(np.meshgrid(np.linspace(-.2525,.2525,17),np.linspace(-.365,.365,33),[-.0051,.0051])).reshape(3,-1).T
 pts=x[:,None,:]+(R@grid.T).transpose(0,2,1)
 def box(anchor,half,rot=0):
  delta=(pts-np.array(anchor))@Rotation.from_euler('z',rot).as_matrix()
  return np.min(np.max(np.abs(delta)-np.array(half),2),1)
 body=box((printer,.117+.157+.35,.212),(.704,.576,.213),-.028)
 lid=box((printer,.117+.157+.277,.391),(.666,.43,.11),-.028)
 phone=box((.093,-1.218,.065),(.37,.723,.065),-.137)
 paper=box((printer,.117-.2,.023),(.554,1.049,.004),-.028)
 cup=np.min(np.linalg.norm(pts[:,:,:2]-np.array([.861,.286]),axis=-1),1)-.414
 print('Min object units x 1000 & time',[ (k,round(float(np.min(q)*1000),1),round(float(2.201+np.argmin(q)*4.48/450),2)) for k,q in [('printer',body),('lid',lid),('phone',phone),('paper',paper),('glass',cup),('cloth',pts[:,:,2].min(axis=1))]])
if __name__=='__main__':check()