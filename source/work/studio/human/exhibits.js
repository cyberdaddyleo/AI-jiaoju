import {spatialCases,solids} from './stereometry.js'
import {planar,deduction} from './deductions.js'
import {symbolic,transform} from './polynomial.js'
import {model,numeric} from './algebra.js'
import {sample,statistics} from './sample.js'
import {easel} from './easel.js'
import {relations,plot} from './plot.js'
import indices from './examples.json'
import {casework} from '../life/cabinet.js'
import parts from './collection.json'
import books from './anthology.json'

const where=Object.fromEntries(Object.entries(parts).flatMap(([kit,shelf])=>shelf.parts.map(name=>[name,kit])))
function assembly(names){
 return names.split(' ').map(tuple=>{
   const [tag,...values]=tuple.split(','),[x=0,z=0,k=1,y=0,turn=0,wide=1]=values.map(Number)
   const name=tag.replace(/^\d/,'')
   return {name,kit:where[name],x,y,z,k,turn,wide,slot:Number(tag[0])-1}
 })
}
export async function exhibit(c){
 if(c.subject==='math'){const k=indices[c.m.id];if(spatialCases.includes(k))return solids(c,k);if(relations.includes(k))return easel(c,k,plot);if(planar.includes(k))return easel(c,k,deduction);if(symbolic.includes(k))return easel(c,k,transform);if(numeric.includes(k))return easel(c,k,model);if(statistics.includes(k))return easel(c,k,sample)}
 if(c.subject!=='zh')return null
 const set=books[c.m.id]
 if(!set)return null
 const {root,T}=c,objs=assembly(set[0]),labels=set.slice(1),spots=labels.map(([name,text])=>[[],name,text])
 const b=await casework(c,[...new Set(objs.map(o=>o.kit))].join(' '))
 const night=objs.some(o=>o.name==='moon'||o.name==='inkwater'),wood=objs[0].name==='floor'
 let sway=[]
 const dim=new T.Color(0xc8d9ff)
 const stars=['moon','lamp','candle','fire','sun']
 objs.forEach(({name,slot,x,y,z,wide,k,turn},i)=>{
   const body=b.piece(name,x,y,z,[k*wide,k,k],turn,root)
   if(stars.includes(name)){
    body.material.emissive.set(name==='moon'?'#fff8db':name==='lamp'?'#8b4308':'#f58422')
    body.material.emissiveIntensity=name==='moon'?.64:name==='sun'?.28:.114
   }else if(night){
    body.material.color.copy(dim)
    if(['nightpeak','hill','mist','rock'].includes(name))body.material.color.multiplyScalar(.846)
   }
   if(spots[slot])spots[slot][0].push(body)
   if(['junk','boat','raft','flock','cloud'].includes(name))sway.push({body,x,y,name,air:name==='flock'||name==='cloud'})
 })
 const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
 const fixed=wood&&objs.some(o=>o.name==='stage')
 const tick=!sway.length||reduced?null:t=>{
   for(const {body,x,y,name,air} of sway){
    if(air){body.position.x=x+.157*Math.sin(t*.49);body.position.y=y+.027*Math.sin(t*.682)}
    else{body.rotation.z=.012*Math.sin(t*1.581+x);body.position.y=y+.021*Math.sin(t*1.355);body.position.x=x+.074*Math.sin(t*.611)}
   }
 }
 const view=fixed?[.097,.34,1]:wood?[.176,.504,1]:[.192,.418,1]
 return {view,fit:.964,spots,season:night?'moon':'sun',tick,interval:.05}
}
