// Readouts are independent targets. A tap should never trigger the glass,
// switch, counter or wheel behind a moving number. Entries follow the same
// order as tag() in each instrument. A result may depend on several inputs.
const physics={
 pulley:['G','G g n'],efficiency:['h','load basket'],buoy:['fluid vol rho','rho vol'],density:['w','V w','m V'],
 pressure:['f','f a'],hydro:['h','h rho'],spring:['force k','force'],resultant:['l','r','l r'],
 uniform:['a','b'],pendulum:['amp','len g'],incline:['mu angle','angle'],fall:['h v g','h'],projectile:['v','h'],
 gravity:['m','r'],collision:['v a e','b e v a'],sound:['freq','freq'],medium:['mat','f mat'],echo:['d','d v'],
 noise:['d ref','d'],waveSpeed:['v f','f'],standing:['L v k','k'],doppler:['f','v f'],shadow:['h','u h'],
 pinhole:['h','u v h'],reflection:['a','a'],mirror:['u','u'],refraction:['angle','angle above below'],lens:['u','u f'],
 vision:['eye','eye','lens'],thermometer:['temp','div'],melting:['temp power','mass power','power'],boiling:['temp power','mass power','power'],
 thermalMix:['t1 m1','t2 m2'],heat:['water q','oil q'],conduction:[null,'hot'],molecule:['temp mass'],fuel:['q kg','eta q kg','eta'],
 gasLaw:['T vol','vol'],firstLaw:['q','w','q w'],ohm:['r','u r on'],circuit:['r1','r2','mode u r1 r2 on'],
 rheostat:['pos max'],voltammetry:['u r','u r','inside real r'],joule:['r1 i','r2 i','i'],compass:['angle flip'],
 solenoid:['rev','rev','n i core rev'],internal:['r','load','e r load'],coulomb:['q1','q2','r q1 q2'],capacitor:['er d','u free'],
 transformer:['a','b','u a b'],resistance:['a k','a'],beatsAir:['a'],fiberLimit:['a','k','a k'],malusLaw:['a','a','a k'],
 gasIso:[null,'a'],powerLines:['a'],emTravel:['a','a k'],quantum:['a'],decayRate:['a k','a k'],atomicLines:['a']
}
const chemistry={
 balance:['a','b','c'],conserve:['m','open','progress m'],ppt:['a','b','a b'],valence:['i','x i'],
 saltFraction:['salt'],dilution:['mass w','mass added','added'],crystals:['water'],phColor:['value which'],
 acidCurve:['v','ca v'],molarity:['i amount','amount V','V'],purityBar:['mass rate','mass rate'],
 reactionHeat:['Ea','Ea dH','dH'],catalysis:['K','mult','K mult'],carbonRail:['n b','b'],
 solutionDrop:['a'],yieldLimit:['a','k'],weakPh:['k',null,'a'],rateCurve:['a k','a'],freeEnergy:[null,'a k']
}
export function controlReading(isPhysics,m,tag,i){
 const keys=(isPhysics?physics:chemistry)[m.id]?.[i]
 tag.userData.adjust=keys?keys.split(' '):[]
 tag.userData.tip='点击读数调节相关参数'
 tag.userData.lessonNote=[()=>tag.element.textContent,m.formula||m.question||'']
}
