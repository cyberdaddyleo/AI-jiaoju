"""Derive small classroom relief meshes from offline public physical geography data.

Optional authoring tool only. Run once with a directory holding etopo1_ice_g_i2.bin
and extracted Natural Earth 50m land, lakes, rivers_lake_centerlines. See
geodata.md. The classroom never contacts an elevation or tile server.
"""
import sys,base64,json
from pathlib import Path
import numpy as np
import shapefile,shapely as S
from shapely.geometry import shape
# Centre lon/lat and horizontal extent in degrees. Local equirectangular
# projection with a central standard parallel. Coasts, no political borders.
areas={
 'china':(105,35,86),'asia':(93,33,141),'indus':(82,17,58),'siberia':(102,60,132),
 'bohai':(120.1,38.8,14),'strait':(120.29,24,12.3),'sanya':(110.5,18,10.2),
 'west':(103,29.97,27.91),'north':(111,38,32.16),'south':(112,26,32.28),
 'suez':(32.5,30,11.79),'panama':(-79.69,9.13,7.58),'bering':(191.4,65.46,35.73),
 'gulf':(54.9,26.22,26.89),'nile':(31.5,25.4,27),'japan':(138,37,39.4),
 'malacca':(102.16,3.8,23.22),'asean':(108,6.96,46.98),'australia':(136,-25.1,64.6),
 'usa':(-94.37,38.25,73.36),'brazil':(-53.17,-10.82,72.17),'africa':(19,-4.3,93.18),
 'britain':(-3.12,53.32,32.71),'yangtze':(120.77,31.1,10.68),'pearl':(113.9,22.784,5.29)
}
def build(data):
 dem=np.memmap(data/'etopo1_ice_g_i2.bin',dtype='<i2',mode='r',shape=(10801,21601))
 assert dem[0,0]==-4228 and dem[3600,16260]>2500
 def layers(kind):
  reader=shapefile.Reader(str(data/('ne_50m_'+kind+'.shp')))
  features=[shape(a.__geo_interface__) for a in reader.shapes() if a.shapeType]
  if kind=='rivers_lake_centerlines':return S.STRtree(features)
  m=S.union_all(S.make_valid(features));S.prepare(m)
  return m
 land=layers('land');lakes=layers('lakes');rivers=layers('rivers_lake_centerlines')
 result={}
 for key,(lon,lat,span) in areas.items():
  u=184;v=112
  h=span*np.cos(np.radians(lat))*v/u
  a,x=lon-span*.5,lon+span*.5;t,b=lat+h*.5,lat-h*.5
  lons,lats=np.meshgrid(np.linspace(a,x,u+1),np.linspace(t,b,v+1))
  def alt(L,B):
   f=(90-B)*60;g=((L+180)%360)*60
   j=f.astype(int);i=g.astype(int)
   R=lambda r,s:dem[np.minimum(10800,j+s),(i+r)%21600]
   def F(s):return R(0,s)*(1-g+i)+R(1,s)*(g-i)
   return F(0)*(1-f+j)+F(1)*(f-j)
  m=(lons+180)%360-180
  continent=S.contains_xy(land,m,lats)
  lake=S.contains_xy(lakes,m,lats)
  # Limit aliasing in large areas without rounding off narrow island chains.
  offsets=[(-.41,0),(.41,0),(0,-.41),(0,.41),(-.347,-.347),(.347,.347),(-.347,.347),(.347,-.347)]
  z=(alt(lons,lats)*4+sum(alt(lons+i*span/u,lats+j*h/v) for i,j in offsets))/12
  z=np.where(continent,42+np.minimum(212,np.sqrt(np.maximum(0,z))*2.44),39-np.minimum(38,np.sqrt(np.maximum(0,-z))*.49))
  z=np.where(lake,40,z).astype('u1')
  # Heights are sampled in the (unrotated) atlas, not a screen capture.
  raw=z.ravel();delta=np.diff(raw,prepend=np.uint8(0)).astype('u1')
  segments=[]
  for d in ([0,360]if x>180 else [-360,0]if a< -180 else [0]):
   frame=S.box(a-d,b,x-d,t)
   for j in sorted(rivers.query(frame)):
    q=rivers.geometries[j].intersection(frame).simplify(span*.0017)
    for arc in S.get_parts(q):
     if arc.geom_type!='LineString' or arc.length<span*.017:continue
     segments.append([[round((px+d-a)*u/span,1),round((t-py)*v/h,1)] for px,py in arc.coords])
  result[key]=[lon,lat,span,round(h,6),u,v,base64.b64encode(delta).decode(),segments]
  print(key,len(segments),round(np.mean(continent),3))
 return result
if __name__=='__main__':
 out=Path(__file__).with_name('reliefs.json')
 out.write_text(json.dumps(build(Path(sys.argv[1])),separators=(',',':'))+'\n')
