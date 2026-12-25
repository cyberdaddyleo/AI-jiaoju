// Region masks for the two existing illustration plates. Coordinates are
// normalized in the illustration's aspect ratio, never in window pixels.
const leaf='M84 14 C130 28 178 20 227 17 Q304 28 339 19 L392 17 L435 7 Q453 9 456 25 L488 89 Q489 173 519 225 L447 336 Q389 328 280 339 Q175 335 68 334 L10 226 L24 117Z'
const inner='M91 38 Q161 39 217 32 L347 41 L427 29 L469 99 Q472 161 491 222 L437 304 Q361 305 290 309 L78 308 L33 221 L50 119Z'
const cytoplasm='M96 44 Q162 44 218 38 L346 48 L422 35 L462 103 L483 221 L431 297 L84 299 L41 219 L58 121Z'
const shapes={
 bio:[
  [4,leaf+inner],[6,inner+cytoplasm],[7,cytoplasm],
  [5,'M49 181 Q46 74 115 54 Q166 33 220 105 L153 207 Q108 226 80 203Z'],
  [2,'M127 232 Q122 208 180 145 Q225 86 299 82 Q354 53 436 90 Q477 122 480 205 Q476 264 388 284 Q344 301 305 277 Q277 247 207 265 Q137 285 127 232Z'],
  [0,119,120,55,53,-25],
  [1,231,63,55,28,-9],[1,403,57,49,21,16],[1,104,261,59,28,32],[1,232,282,59,22,0],
  [3,316,64,25,13,-18],[3,68,205,25,13,29],[3,419,285,25,13,-22]
 ],
 geo:[
  [0,'M41 120 L125 121 L72 216 L22 260 L0 259Z'],
  [3,'M266 57 L322 82 L399 160 L462 221 L375 228 L245 208 L280 148Z'],
  [4,'M350 97 L483 106 L526 245 L439 241 L374 158Z'],
  [1,'M24 253 L109 124 L219 80 L262 57 L278 152 L232 215 L139 250Z'],
  [2,'M10 49 Q46 -6 88 0 Q171 -1 217 53 L213 96 L169 120 L113 163 L63 169 L75 113 L14 95Z']
 ]
}
export function zones(k,art,buttons){
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg')
 svg.setAttribute('class','plateZones');svg.setAttribute('aria-hidden','true')
 svg.setAttribute('viewBox','0 0 530 354');svg.setAttribute('preserveAspectRatio','none')
 const elements=[]
 for(const [i,x,y,rx,ry,rotation] of shapes[k]){
  const path=typeof x==='string'
  const item=document.createElementNS(svg.namespaceURI,path?'path':'ellipse')
  if(path)item.setAttribute('d',x)
  else{
   item.setAttribute('transform','translate('+x+' '+y+') rotate('+rotation+')')
   item.setAttribute('rx',rx);item.setAttribute('ry',ry)
  }
  item.setAttribute('fill-rule','evenodd');item.dataset.zone=String(i)
  item.onclick=()=>buttons[i].click()
  svg.append(item);elements.push(item)
 }
 art.querySelector('img').after(svg)
 return i=>{
  for(const item of elements)item.classList.toggle('current',+item.dataset.zone===i)
 }
}
