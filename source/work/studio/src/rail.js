// The default shelf shows the whole subject, with demonstration thumbnails
// first. Selecting a chapter returns to the chapter/grade grouping.
let shelfAll=true
function album(){
 const rows=library().filter(allowed).sort(byTopic)
 let html=''
 for(const x of rows)html+=btn('model',x.id,x.name,x.id===m.id?'chosen':'','',x.id)
 return '<div class="group atlasLibrary">'+html+'</div>'
}

// Measure after the thumbnails and two-line titles have set the real row heights.
// Only adjust the shelf itself. Scrolling the page would hide the projection.
function revealSelected(list){
 if(!list||!list.isConnected||!list.clientHeight)return
 const row=list.querySelector('.chosen')
 if(!row||list.querySelector('[data-act=model]:not([data-album])'))return
 const a=list.getBoundingClientRect(),b=row.getBoundingClientRect()
 if(b.top>=a.top-1&&b.bottom<=a.bottom+1)return
 list.scrollTop+=b.top-a.top-Math.max(0,(a.height-b.height)*.34)
}

