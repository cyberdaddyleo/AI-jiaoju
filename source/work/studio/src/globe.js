// Natural Earth elevation tint, daylight terminator and antialiased grid.
// Shared by the local geography globe and the orbital mechanics instrument.
export function globeSurface(T,image,solar,id){
 return new T.ShaderMaterial({
 uniforms:{surface:{value:image},solar:{value:solar},shade:{value:id==='coord'||id==='datelineFlight'||id==='gravity'?0:1},grid:{value:id==='coord'||id==='localTime'?1:0}},
 vertexShader:'varying vec2 st; varying vec3 N; varying vec3 V; void main(){ st=uv; N=normalize(position); V=normalMatrix*normal; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
 fragmentShader:`uniform sampler2D surface;uniform vec3 solar;uniform float shade;uniform float grid;varying vec2 st;varying vec3 N;varying vec3 V;
 void main(){
 vec3 n=normalize(N);vec3 v=normalize(V);
 vec3 c=pow(max(texture2D(surface,st).rgb,vec3(.001)),vec3(.45454));
 float ocean=smoothstep(.025,.088,min(c.b-c.r,2.4*(c.b-c.g)));
 vec3 land=clamp((c-vec3(.46,.45,.44))*vec3(1.52,1.35,1.45)+vec3(.35,.44,.32),.04,1.);
 vec3 sea=clamp(vec3(.07,.45,.73)+(c-vec3(.75,.82,.88))*vec3(.5,1.62,1.43),vec3(.025,.28,.60),vec3(.39,.86,.94));
 vec3 base=mix(land,sea,ocean);float L=dot(n,solar);
 // Retain the Natural Earth surface and the precise solar boundary. Read
 // a local luminance gradient to suggest relief, without adding map features.
 vec2 texel=1./vec2(textureSize(surface,0));
 vec3 nearA=texture2D(surface,st+texel*vec2(1.,-1.)).rgb;
 vec3 nearB=texture2D(surface,st+texel*vec2(-1.,1.)).rgb;
 float slope=clamp(dot(nearA-nearB,vec3(.49,.676,.165)),-.18,.18);
 base+=slope*.54*(1.-ocean);
 vec3 sky=normalize(vec3(-.408,.49,.847));
 float panel=pow(max(0.,dot(v,sky)),22.);
 base+=ocean*panel*vec3(.127,.16,.182);

 float daylight=mix(1.,.224+.776*smoothstep(-.048,.058,L),shade);
 vec2 z=st*vec2(24.,12.);
 float k=min(abs(fract(z.x+.5)-.5)/max(.0001,fwidth(z.x)),abs(fract(z.y+.5)-.5)/max(.0001,fwidth(z.y)));
 base=mix(base,vec3(.95,.99,1.),(.39-.39*smoothstep(.3,1.05,k))*grid);
 base=base*daylight*(.78+.22*max(0.,dot(v,normalize(vec3(-.45,.58,1.)))))+vec3(.018,.052,.136)*(1.-daylight);
 float edge=1.-max(0.,v.z);
 base+=vec3(.28,.56,.74)*pow(edge,2.94)*.698;
 base+=vec3(.21,.34,.43)*pow(edge,7.5);
 base+=vec3(.023,.046,.088)*exp(-63.*abs(L))*shade;
 gl_FragColor=vec4(pow(max(base,vec3(0.)),vec3(2.2)),1.);
 #include <colorspace_fragment>
 }`})
}
