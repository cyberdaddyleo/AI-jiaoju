// The default shelf shows the whole subject, with demonstration thumbnails
// first. Selecting a chapter returns to the chapter/grade grouping.
let shelfAll=true
function album(){
 const rows=library().filter(allowed).sort(byTopic)
 let prior='',html=''
 for(const x of rows){
  const name=x.reason?x.module:x.unit?'专题专练':''
  if(name&&name!==prior)html+='<h3 class="rsHeading">'+esc(name)+'</h3>'
  prior=name
  html+=btn('model',x.id,x.name,(x.id===m.id?'chosen ':'')+(x.reason?'rsTopic':x.unit?'special':''),'',x.id)
 }
 return '<div class="group atlasLibrary">'+html+'</div>'
}
