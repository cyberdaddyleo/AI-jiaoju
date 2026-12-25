"""Derive a one-byte relief grid for the gallery globe from ETOPO1.
Use the ice-surface grid-registered binary; see ../life/geodata.md for provenance.
Positive: 41-255, expressed on a square-root scale. Oceans: 0-40.
"""
from pathlib import Path
import sys
from zipfile import ZipFile
import numpy as np
def makegrid(path):
 f="etopo1_ice_g_i2.bin"
 if path.suffix=='.zip':
  with ZipFile(path)as archive:
   data=np.frombuffer(archive.read(f),dtype='<i2').reshape(10801,21601)
 else:data=np.memmap(path,dtype='<i2',mode='r',shape=(10801,21601))
 assert data[0,0]==-4228 and data[3600,16260]>2500
 # Each cell in the globe is a half-degree patch. Preserve relief without
 # misclassifying coastal shallows or tiny inland depressions as mountains.
 a=data[:-1,:-1].reshape(360,30,720,30)
 z=a.mean(axis=(1,3));land=(a>0).mean(axis=(1,3))>.42
 above=41+np.sqrt(np.maximum(z,0))*2.51
 below=40-np.sqrt(np.maximum(-z,0))*.456
 result=np.clip(np.where(land,above,below),0,255).astype('u1')
 return result.tobytes()
if __name__=='__main__':
 Path(__file__).with_name('relief.dat').write_bytes(makegrid(Path(sys.argv[1])))
