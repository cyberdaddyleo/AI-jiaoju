"""Classroom opening order. IDs stay stable for deep links and saved scenes."""
front={
'zh':'peach riverSnow whaleWind tower loomSong peachStone mountain oilSkill typeCase moonCourt redBluff lotus umbrella paperBoat argument',
'en':'library dragonCrew airport teaOrder fairWheel shadowPlay artStudio aquarium robotLab cableCar dumpling direction birdHide pottery weatherClub',
'math':'projectionBox cubeNets galtonBoard mobiusWalk quadratic squareProof cylinderRoute fractionDial dihedralDial rollingWheel hanoiBench countingFrame vectorParallelogram ellipse fibonacciTrace',
'phy':'gearTrain lever fourStroke acDynamo waveTank periscopeRay newtonCradle vernierGauge bellVacuum pressureJar speakerMotion damSection screwGauge prism relayCut',
'chem':'distillation daniellCell diamondWeb waterBridge acidCurve cylinderEye buckminster steelDrop micelleCut crystalSeed buretteScale graphiteStack hydrationShell ion bondGallery',
'bio':'cellMap heartRooms leafSection butterflyBody brainLayers handBones mitosis innerEar bloodLoop neuronTree stemBundle medusaBell independent alveoli reefPartners',
'geo':'volcanoCut waterBalance globe karstCave riceSteps glacierValley seaBreeze atoll population mountainRail localTime plates deepEarth datelineFlight loessCourt'
}
merges={
 'math':{'平面几何':'几何','对数与函数':'函数','概率与统计':'统计概率','曲线与运动':'函数','逻辑与推理':'逻辑应用'},
 'bio':{'稳态调节':'神经与调节','微生物':'多样性'},
}
by_topic={
 'math':{
    '数列':'sequence geoSum',
    '立体几何':'cubeSlice sphereSection cylinderNet pyramidDivide archimedesSet platonicDual mobiusWalk',
    '解析几何':'ellipse conicBench trammel parabolaMirror',
    '向量':'footVector vectorParallelogram normalCompass',
    '逻辑应用':'hanoiBench'
 },
 'chem':{
    '晶体':'saltCell diamondWeb graphiteStack iceHex cubicCell silicaCorner alloyCell crystalSeed',
    '实验':'paperBands sandFilter phaseTap lightPath distillation'
 },
 'bio':{
    '神经与调节':'reflex retinalFocus synapticGap innerEar eyeGlobe neuronTree brainLayers visualRelay hearingCells waterSignal',
    '骨骼与运动':'sarcomereSlide longBone kneeHinge pelvicSection chestCage handBones elbowPair spineColumn',
    '多样性':'ciliateBody',
    '探究实践':'seedRate speciesCurve'
 },
 'phy':{
   '波动':'elasticWave emTravel waveTank',
   '测量':'vernierGauge screwGauge liftDynamometer scaleReader stopwatchBench riderScale',
 }
}
def arrangement(k):
 change={key:topic for topic,ids in by_topic.get(k,{}).items()for key in ids.split()}
 return dict(feature=front[k].split(),merges=merges.get(k,{}),labels=change)

