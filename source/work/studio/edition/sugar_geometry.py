"""Offline numerical input for the carbohydrate displays.
Structure records: ChEBI from EMBL-EBI, CC BY 4.0. Original identifiers below.
Coordinates are computed for this collection using RDKit, not crystal data.
Regenerating this editable intermediate is optional. Blender uses sugars.json.
"""
from pathlib import Path
import json
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem,rdMolDescriptors
rows=[
('麦芽糖',18147,'OC[C@H]1O[C@H](O[C@H]2[C@H](O)[C@@H](O)[C@H](O)O[C@@H]2CO)[C@H](O)[C@@H](O)[C@@H]1O'),
('蔗糖',17992,'OC[C@H]1O[C@@](CO)(O[C@H]2O[C@H](CO)[C@@H](O)[C@H](O)[C@H]2O)[C@@H](O)[C@@H]1O'),
('乳糖',36219,'OC[C@H]1O[C@@H](O[C@H]2[C@H](O)[C@@H](O)[C@@H](O)O[C@@H]2CO)[C@H](O)[C@@H](O)[C@H]1O'),
('α-D-吡喃葡萄糖',17925,'OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O'),
('β-D-呋喃果糖',28645,'OC[C@H]1O[C@](O)(CO)[C@@H](O)[C@@H]1O')]
def layout(mol,n):
    name,uid,src=rows[n]
    elems=[a.GetSymbol() for a in mol.GetAtoms()]
    rings=[list(a) for a in mol.GetRingInfo().AtomRings()]
    if uid==17992:rings=rings[::-1]
    order=[i for i,e in enumerate(elems) if e!='H']
    region=set(i for ring in rings for i in ring)
    def adjacent(j):return [x.GetIdx()for x in mol.GetAtomWithIdx(j).GetNeighbors()]
    link=[i for i,e in enumerate(elems) if e=='O'and i not in region and all(j in region for j in adjacent(i))]
    assert len(link)==len(rings)-1
    # Keep handedness. For disaccharides balance both projected ring areas.
    best=None
    for p in mol.GetConformers():
        q=p.GetPositions()
        u=[np.mean(q[ring],axis=0) for ring in rings]
        for theta in range(0,360,5):
            t=np.deg2rad(theta)
            if len(rings)==2:
                axis=u[1]-u[0]
                axis/=np.linalg.norm(axis)
                a=np.cross(axis,[0,0,1]);a/=np.linalg.norm(a)
                normal=a*np.cos(t)+np.cross(axis,a)*np.sin(t)
                up=np.cross(axis,normal)
                xyz=q@np.array([axis,normal,up]).T
            else:
                u,s,vt=np.linalg.svd(q[rings[0]]-q[rings[0]].mean(axis=0))
                axis=vt[0]*np.cos(t)+vt[1]*np.sin(t)
                normal=vt[2]
                xyz=q@np.array([axis,normal,np.cross(axis,normal)]).T
            pts=xyz[order][:,[0,2]]
            l,h=np.ptp(pts,axis=0)
            r=[]
            for ring in rings:
                xy=xyz[ring][:,[0,2]];v=np.roll(xy,1,axis=0)
                r.append(abs((xy[:,0]*v[:,1]-xy[:,1]*v[:,0]).sum())/len(ring))
            i,j=np.triu_indices(len(pts),1)
            d=np.linalg.norm(pts[i]-pts[j],axis=1)
            score=.63*min(r)+.24*sum(r)-np.maximum(.834-d,0).sum()*.218-.561*abs(np.log(l/h/(1.66 if len(rings)==2 else 1.21)))
            if link:
                score+=.211*min(np.linalg.norm(pts[link[0]]-pts[z]) for z in range(len(pts))if z!=link[0])
            if best is None or score>best[0]:best=score,xyz
    q=best[1];xyz=q-(q.max(axis=0)+q.min(axis=0))*.5
    return dict(name=name,chebi=uid,formula=rdMolDescriptors.CalcMolFormula(mol),points=xyz.round(5).tolist(),el=elems,rings=rings,bridge=link,
      bonds=[list((b.GetBeginAtomIdx(),b.GetEndAtomIdx()))for b in mol.GetBonds()])
def generate():
    out=[]
    for n,(name,uid,smi) in enumerate(rows):
        m=Chem.AddHs(Chem.MolFromSmiles(smi))
        prm=AllChem.ETKDGv3()
        prm.randomSeed=1275+n;prm.numThreads=2
        AllChem.EmbedMultipleConfs(m,10,prm)
        AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=2,maxIters=730)
        q=layout(m,n)
        print(name,q['formula'],q['rings'],q['bridge'])
        out.append(q)
    Path(__file__).with_name('sugars.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
if __name__=='__main__':generate()

