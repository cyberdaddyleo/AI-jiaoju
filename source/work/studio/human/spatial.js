import mathTable from './examples.json'
// Geometry draws are the only practice mode in which an orbit helps reasoning.
export const spatialCases=[58,59,60,61,114,115,167,168,169,170,171,172,173,174,175]
export const spatialProblem=(id,k)=>k==='math'&&spatialCases.includes(mathTable[id])
