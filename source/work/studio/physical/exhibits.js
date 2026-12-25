import {graphCases,chemgraphs} from './chemgraphs.js'
import {cellCases,redox} from './redox.js'
import {ions,ionCases} from './ions.js'
import {changesCases,changes} from './changes.js'
import {solutionCases,solutions} from './solutions.js'
import {wareCases,ware} from './ware.js'
import {materialsCases,materials} from './materials.js'
import {crystals,crystalCases} from './crystals.js'
import {organicSet} from './spatial.js'
import {organic} from './organic.js'
import {nuclei} from './nuclei.js'
import {induction} from './induction.js'
import {current} from './current.js'
import {heat} from './heat.js'
import {optics} from './optical.js'
import {links} from './links.js'
import {waves} from './waves.js'
import {fluids} from './fluids.js'
import {compare} from '../src/comparison.js'
import {create} from './scenes.js'
import {motion} from './motion.js'
import {scales} from './scales.js'
import physics from './phy-examples.json'
import chemistry from './chem-examples.json'
export async function exhibit(c){
 const k=(c.subject==='phy'?physics:chemistry)[c.id]
 if(k===undefined)return null
 if(c.subject==='phy'){
   if(links[k])return compare(c,create,...links[k])
   if([8,9,10,12,13,14,15,16,85,95,24,25,26,28,29,74,75,76,77,78,79,80,81,82,83,84,86,88,89,91,92,93,94,96,97,98,99].includes(k))return motion(c,k)
   if(k>=17&&k<=23||[87,100,143].includes(k))return fluids(c,k)
   if([30,31,32,33,34,127,129,130,131,132,133,150,152].includes(k))return waves(c,k)
   if([35,38,41,42,43,137,138].includes(k))return optics(c,k)
   if(k>=44&&k<=55||k>=139&&k<=149)return heat(c,k)
   if([56,57,58,59,60,61,63,64,65,67,69,71,72,73,102,103,104,106,107,108,110,111,112,118,121,126].includes(k))return current(c,k)
   if([113,115,116,117,119,120,124,125].includes(k))return induction(c,k)
   if(k>=151)return nuclei(c,k)
   if(k<8||k===11||k===128)return scales(c,k)
 }
 if(organicSet.includes(k))return organic(c,k)
 if(crystalCases.includes(k))return crystals(c,k)
 if(materialsCases.includes(k))return materials(c,k)
 if(wareCases.includes(k))return ware(c,k)
 if(solutionCases.includes(k))return solutions(c,k)
 if(changesCases.includes(k))return changes(c,k)
 if(ionCases.includes(k))return ions(c,k)
 if(cellCases.includes(k))return redox(c,k)
 if(graphCases.includes(k))return chemgraphs(c,k)
 return null
}
