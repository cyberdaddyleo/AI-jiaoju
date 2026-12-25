// Bake short-range occlusion into atlas vertices, never needed by the browser.
// Rasterizing hemispherical samples avoids one ray per texel and large light maps.
#include <cmath>
#include <vector>
#include <algorithm>
struct V3 {float x,y,z;};
static float dot(V3 a,V3 b) {return a.x*b.x+a.y*b.y+a.z*b.z;}
extern "C" void sky(int n, const V3* p,const V3* norm,int count,const int* iv,float* result,int samples){
  const int w=1200;
  std::vector<float> depth(w*w),total(n);
  std::vector<V3> s(n);
  for(int k=0;k<samples;k++){
    float z=(k+.5f)*2.f/samples-1, phi=2.39996323f*k, r=sqrt(1-z*z);
    float c=cos(phi),b=sin(phi);
    V3 d={r*c,r*b,z},u={-b,c,0},v={-c*z,-b*z,r};
    std::fill(depth.begin(),depth.end(),-99.f);
    for(int j=0;j<n;j++)s[j]={dot(p[j],u)*190+w/2,dot(p[j],v)*190+w/2,dot(p[j],d)};
    for(int i=0;i<count*3;i+=3){
      auto a=s[iv[i]],b=s[iv[i+1]],c=s[iv[i+2]];
      float X=b.x-a.x,Y=b.y-a.y,U=c.x-a.x,V=c.y-a.y;
      float det=X*V-Y*U;
      if(fabs(det)<.005f) continue;
      int x0=std::max(0,(int)std::min(a.x,std::min(b.x,c.x))),x1=std::min(w-1,(int)std::max(a.x,std::max(b.x,c.x)));
      int y0=std::max(0,(int)std::min(a.y,std::min(b.y,c.y))),y1=std::min(w-1,(int)std::max(a.y,std::max(b.y,c.y)));
      for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
        float dx=x+.5f-a.x,dy=y+.5f-a.y;
        float l=(dx*V-dy*U)/det,m=(X*dy-Y*dx)/det;
        if(l<0||m<0||l+m>1)continue;
        float &f=depth[y*w+x];f=std::max(f,a.z+(b.z-a.z)*l+(c.z-a.z)*m);
      }
    }
    for(int j=0;j<n;j++){
      float co=dot(d,norm[j]);if(co<.09)continue;
      int x=(int)s[j].x,y=(int)s[j].y;
      if(x<0||x>=w||y<0||y>=w)continue;
      float dz=depth[y*w+x]-s[j].z;
      total[j]+=co;
      if(dz>.0045f+.0022f/co)result[j]+=co*(.53f+.47f*exp(-dz*3.f));
    }
  }
  for(int i=0;i<n;i++)result[i]=std::max(.21f,1.0f-.98f*result[i]/std::max(total[i],.0001f));
}
