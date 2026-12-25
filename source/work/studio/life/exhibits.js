import {conservation} from './conservation.js'
import {commerce} from './commerce.js'
import {communities} from './communities.js'
import {fieldCases} from './fieldCases.js'
import {vignettes} from './vignettes.js'
import {atlasStudy} from './atlasStudy.js'
import {waters} from './waters.js'
import {atmosphere} from './atmosphere.js'
import {stratigraphy} from './stratigraphy.js'
import {mapping} from './mapping.js'
import {astronomy} from './astronomy.js'
import {statistics} from './statistics.js'
import {natureStudy} from './natureStudy.js'
import {inheritance} from './inheritance.js'
import {genome} from './genome.js'
import {defense} from './defense.js'
import {measurement} from './measurement.js'
import {reflexes} from './reflexes.js'
import {body} from './body.js'
import {plants} from './plants.js'
import {bioLinks,geoLinks} from './links.js'
import {metabolism} from './metabolism.js'
import {slide} from './slide.js'
import bio from './bio-examples.json'
import geo from './geo-examples.json'
import {animalIds} from './spatial.js'
import {zoology} from './zoology.js'
import {create} from './scenes.js'
import {compare} from '../src/comparison.js'
const slideCases=[2,76,86,87,132,1,74,75,131,7,9,72,139,140,6,138,141]
const metabolismCases=[3,4,5,8,133,134,135,136,137,143,144,145,146,147,65,90]
const plantsCases=[10,11,12,13,14,15,16,17,45,46,79,80,91,93,94,95,96,97,98,100,148,149,150,151,152,190,191,192,194,210]
const bodyCases=[0,18,19,20,21,25,52,55,104,105,107,108,110,111,112,117,177,186]
const reflexesCases=[22,23,24,53,54,56,57,58,113,115,179,180,181,182,184,185]
const measurementCases=[101,103,106,116,120,178]
const defenseCases=[59,60,118,119,187,188,189,212]
const genomeCases=[26,28,29,30,31,155,167,168,169,170,171,172,211,213]
const inheritanceCases=[27,32,73,121,122,123,124,153,154,156,157,158,161,162,163,164,165,166,173,174]
const natureStudyCases=[33,34,35,36,37,38,40,41,44,61,62,64,69,71,125,126,127,130,198,199,200,201,205,207,208,214]
const statisticsCases=[39,42,63,66,67,68,70,195,196,197,202,203,204,206,209]
const astronomyCases=[0,1,2,3,4,58,59,60,61,63,67,103,105,106,107,108,131]
const mappingCases=[5,6,7,11,64,65,66,155,156,157]
const stratigraphyCases=[8,9,10,68,69,109,110,111,112,113,114,115]
const atmosphereCases=[12,13,14,15,16,70,71,73,74,75,116,117,118,119,121,122,123,124]
const watersCases=[17,18,19,20,125,126,127,128,129,130,132,133,134]
const atlasStudyCases=[27,28,30,31,36,39,40,48,76,79,83,85,87,88,89,90,94,95,96]
const vignettesCases=[41,42,43,44,45,46,47,77,78,80,81,82,86]
const fieldCasesCases=[32,33,34,35,37,38,91,92,93,97,98,99,100]
const communitiesCases=[23,24,25,26,51,136,137,138,139,140,141,142]
const commerceCases=[49,50,52,53,54,101,143,144,145,146,147,148,154]
const conservationCases=[21,22,55,56,57,102,149,150,151,152,153,158]
export async function exhibit(c){
 const k=(c.subject==='bio'?bio:geo)[c.id]
 if(k===undefined)return null
 const link=(c.subject==='bio'?bioLinks:geoLinks)[k]
 if(link)return compare(c,create,...link)
 if(c.subject==='bio'){
   if(animalIds.includes(k))return zoology(c,k)
   if(slideCases.includes(k))return slide(c,k)
   if(metabolismCases.includes(k))return metabolism(c,k)
   if(plantsCases.includes(k))return plants(c,k)
   if(bodyCases.includes(k))return body(c,k)
   if(reflexesCases.includes(k))return reflexes(c,k)
   if(measurementCases.includes(k))return measurement(c,k)
   if(defenseCases.includes(k))return defense(c,k)
   if(genomeCases.includes(k))return genome(c,k)
   if(inheritanceCases.includes(k))return inheritance(c,k)
   if(natureStudyCases.includes(k))return natureStudy(c,k)
   if(statisticsCases.includes(k))return statistics(c,k)
   return null
 }
   if(astronomyCases.includes(k))return astronomy(c,k)
   if(mappingCases.includes(k))return mapping(c,k)
   if(stratigraphyCases.includes(k))return stratigraphy(c,k)
   if(atmosphereCases.includes(k))return atmosphere(c,k)
   if(watersCases.includes(k))return waters(c,k)
   if(atlasStudyCases.includes(k))return atlasStudy(c,k)
   if(vignettesCases.includes(k))return vignettes(c,k)
   if(fieldCasesCases.includes(k))return fieldCases(c,k)
   if(communitiesCases.includes(k))return communities(c,k)
   if(commerceCases.includes(k))return commerce(c,k)
   if(conservationCases.includes(k))return conservation(c,k)
 return null
}
