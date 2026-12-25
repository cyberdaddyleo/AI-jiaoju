// The same cue names, role indicator and focus behavior are used on the
// projected model and when a classroom computer cannot create a GL context.
export function scenePin(el,lesson,i){
 el.dataset.direct='true'
 if(lesson.dialog){
  const role=i?'B':'A'
  el.classList.add('speakerTag')
  el.dataset.who=role
  el.innerHTML=role+'<i><b></b><b></b><b></b></i>'
  el.setAttribute('aria-label','听 '+role+' 角 · '+lesson.dialog.roles[i])
 }else{
  const name=lesson.readingSet.pins[i][0]
  el.classList.add('inkPin')
  el.dataset.part=i
  el.innerHTML='<b>'+(i+1)+'</b><span></span>'
  el.lastElementChild.textContent=name
  el.setAttribute('aria-label','第 '+(i+1)+(lesson.artTasks?' 题':' 句')+' · '+name)
 }
}
export function turnFor(role,line,n){
 return line%2===role?(line+2)%n:Math.floor(line/2)*2+role
}
