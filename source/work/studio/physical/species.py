"""Generate compact atom coordinates for offline classroom models.

Optional authoring dependency: RDKit 2026.09 + NumPy. The exported app only
reads species.json, so building, editing the UI and teaching are fully offline.
Coordinates are representative conformations, not spectroscopic measurements.
"""
from pathlib import Path
import json
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem,rdMolDescriptors

compounds="""
water O
ammonia N
oxygen O=O
nitrogen N#N
carbon O=C=O
monoxide [C-]#[O+]
hcl Cl
hydrogen [H][H]
chlorine ClCl
dioxide O=S=O
sulfide S
peroxide OO
ozone [O-][O+]=O
bromine BrBr
fluoride F
methane C
ethane CC
ethene C=C
ethyne C#C
propane CCC
butane CCCC
isobutane CC(C)C
butanol CC(C)CO
methylbutane CCC(C)C
propene CC=C
butene C=CCC
ring C1CCC1
cis C/C=C\\C
trans C/C=C/C
methanol CO
ethanol CCO
ether COC
ethanoic CC(=O)O
acetaldehyde CC=O
acetate CC(=O)OCC
chloro CCl
addition BrCCBr
benzene c1ccccc1
toluene Cc1ccccc1
phenol Oc1ccccc1
benzoic O=C(O)c1ccccc1
benzyl OCc1ccccc1
lactic C[C@H](O)C(=O)O
propanone CC(=O)C
propanal CCC=O
glycine NCC(=O)O
glycinium [NH3+]CC(=O)O
glycinate NCC(=O)[O-]
glycyl NCC(=O)NCC(=O)O
urea NC(=O)N
glycol OCCO
glycerol OCC(O)CO
lipid CC(=O)OCC(COC(C)=O)OC(C)=O
glucose OCC1OC(O)C(O)C(O)C1O
hexane CCCCCC
octane CCCCCCCC
polymer CC(C)CC(C)CC(C)
acid O=C(O)CC(=O)O
polyester OCCOC(=O)CC(=O)OCCO
ethanamide CC(=O)N
fluoromethane CF
tetrachloride ClC(Cl)(Cl)Cl
tetrafluoride FC(F)(F)F
c2h4o2p COC=O
cooh C(=O)O
cyclohexane C1CCCCC1
sulfate O=S(=O)([O-])[O-]
carbonate O=C([O-])[O-]
nitrate [O-][N+](=O)[O-]
hydronium [OH3+]
ammonium [NH4+]
hydroxide [OH-]
"""
def camera(xyz,el):
    # Present most of the molecular skeleton on a first view and keep
    # hydrogens visible. Search proper rotations only, never mirror isomers.
    xyz=xyz-xyz.mean(axis=0)
    r=np.asarray([.283 if s=='H' else .443 for s in el])
    ij=np.triu_indices(len(el),1)
    radii=r[ij[0]]+r[ij[1]]
    weights=np.where(radii>.79,5,np.where(radii>.61,1,.55))
    rng=np.random.default_rng(321)
    A=rng.normal(0,1,(480,3,3))
    Q=np.linalg.qr(A)[0];Q[:,:,2]*=np.linalg.det(Q)[:,None]
    cloud=xyz@Q
    width=np.ptp(cloud[:,:,0],axis=1)+1
    height=np.ptp(cloud[:,:,1],axis=1)+1
    xy=cloud[:,:,:2]
    dd=np.linalg.norm(xy[:,ij[0]]-xy[:,ij[1]],axis=2)
    score=(weights*np.clip((radii+.052-dd)/radii,0,1)**2).sum(axis=1)
    p=np.argmin(score+.064*np.abs(np.log(width/height)-.38)+.029*np.ptp(cloud[:,:,2],axis=1)/(width+height))
    a=cloud[p]
    # Orient the first heavy atom on the left for chain numbering.
    if a[0,0]>0:a[:,[0,2]]*=-1
    return a-(a.min(axis=0)+a.max(axis=0))/2

def generate():
    table={}
    for row in compounds.strip().splitlines():
        key,smi=row.split()
        m=Chem.AddHs(Chem.MolFromSmiles(smi))
        el=[a.GetSymbol() for a in m.GetAtoms()]
        assert AllChem.EmbedMolecule(m,randomSeed=4243)==0,key
        if AllChem.MMFFHasAllMoleculeParams(m):
            AllChem.MMFFOptimizeMolecule(m,maxIters=900)
        else:AllChem.UFFOptimizeMolecule(m,maxIters=700)
        points=camera(m.GetConformer().GetPositions(),el)
        bonds=[[b.GetBeginAtomIdx(),b.GetEndAtomIdx(),b.GetBondTypeAsDouble()]for b in m.GetBonds()]
        table[key]={'formula':rdMolDescriptors.CalcMolFormula(m),'atoms':[[e,*np.round(p,4)] for e,p in zip(el,points)],'bonds':bonds}
    Path(__file__).with_suffix('.json').write_text('{\n'+',\n'.join(' '+json.dumps(a)+':'+json.dumps(b,separators=(',',':')) for a,b in table.items())+'\n}\n')
    print('Molecular models',len(table))
if __name__=='__main__':generate()
