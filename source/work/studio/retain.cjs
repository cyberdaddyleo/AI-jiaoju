const {chromium}=require('playwright'),fs=require('fs'),url=require('url'),path=require('path'),assert=require('assert/strict');
const file=k=>url.pathToFileURL(path.resolve('qa/'+k+'.html')).href;
(async()=>{const b=await chromium.launch({channel:'chrome',args:['--mute-audio','--enable-unsafe-swiftshader']});try{
for(const k of process.argv.slice(2)){
const p=await b.newPage({offline:false,viewport:{width:1440,height:900},acceptDownloads:true}),errors=[];
p.on('pageerror',e=>errors.push(e.stack.slice(0,240)));p.on('console',m=>{if(['warning','error'].includes(m.type()))errors.push(m.text().slice(0,175))});
p.setDefaultTimeout(4300)
try{
await p.goto(file(k));const pic=x=>p.screenshot({path:'qa/'+k+'-'+x+'.png'});
const qx=a=>p.locator('[data-qx="'+a+'"]:visible').first().click(),st=a=>p.locator('[data-st="'+a+'"]:visible').first().click();
const learn=async()=>p.locator('[data-ui=tool2]').click()

const subject={phy:'物理',geo:'地理',chem:'化学',bio:'生物',math:'数学',zh:'语文',en:'英语'}[k],case1=require('./quiz-cases.json')[subject],key='only-local-credential-quiz-984817263',host1='quiz-test.invalid',api='https://'+host1+'/v1/chat/completions',model='practice-mock-v1';
let payload=[],mode='good',requests=[],bad=[],finished=0;
const one={question:case1.question,choices:[case1.a,case1.b,case1.c],answer:'ABC'.indexOf(case1.key),why:case1.explain}
let proposed=[one,{question:case1.follow,choices:['正确','错误'],answer:1,why:case1.answer},{...one,question:'多余的候选题，请教师删除。'}]
await p.route(/^https?:/,async route=>{
const r=route.request(),headers={'access-control-allow-origin':'*','access-control-allow-methods':'POST,OPTIONS','access-control-allow-headers':'authorization, content-type'};
if(r.method()==='OPTIONS')return route.fulfill({status:204,headers})
if(r.url()!==api||r.method()!=='POST'||r.headers().authorization!=='Bearer '+key||r.postData().includes(key)){bad.push(r.url());return route.abort()}
requests.push(r.postDataJSON())
let msg=mode==='mal'?'not json':JSON.stringify({questions:mode==='dup'?[one,one,one]:mode==='leak'?[{...one,question:key}]:proposed})
if(mode==='abort')await new Promise(r=>setTimeout(r,700))
await route.fulfill({status:mode==='fail'?401:200,headers,json:{choices:[{message:{role:'assistant',content:msg}}]}}).catch(()=>{});finished++
})
await p.evaluate(name=>go(library().find(z=>z.name===name).id),case1.lesson)
await learn()
await qx('create')
assert(await p.locator('[data-qx=generate]').isDisabled())
await p.selectOption('#qxDiff','综合应用')
await p.selectOption('#qxType','混合题型')
await p.fill('#qxBrief',case1.prompt)
await qx('setup')
assert.equal(await p.inputValue('#qxKey'),'')
await p.fill('#qxUrl','http://example.invalid/v1');await p.fill('#qxModel',model);await p.fill('#qxKey',key);await qx('saveAPI')
assert((await p.innerText('#qxStatus')).includes('HTTPS'))
await p.fill('#qxUrl','https://'+host1+'/v1');assert.equal(await p.inputValue('#qxKey'),'')
await qx('saveAPI');assert((await p.innerText('#qxStatus')).includes('API Key'))
assert(!requests.length)
await p.fill('#qxKey',key);await qx('saveAPI');assert.equal(await p.inputValue('#qxBrief'),case1.prompt)
const gen=()=>qx('generate')
if(k==='phy'){
for(let [cause,phrase] of [['fail','认证失败'],['mal','格式有误'],['dup','重复'],['leak','内容异常'],['abort','停止生成']]){
mode=cause;await gen();if(mode==='abort'){await p.waitForTimeout(100);await qx('abort')}
await p.locator('#qxStatus').filter({hasText:phrase}).waitFor()
assert(!(await p.evaluate(()=>base.practice)))
}
}
mode='good';await gen();await p.waitForSelector('.qxReview')
const req=requests.at(-1);assert(req.model===model)
for(let v of [subject,case1.lesson,case1.prompt,'综合应用','混合题型','当前参数'])assert(req.messages[0].content.includes(v),v)
assert.equal((await p.locator('.qxReview').count()),3)
assert(!await p.evaluate(()=>base.practice));await qx('del2')
const t=p.locator('.qxQuestion').first()
await t.fill('');await qx('apply')
assert((await p.innerText('#qxStatus')).includes('题干'))
await t.fill(one.question);await p.locator('.qxReasonText').first().fill('课堂讲评　'+one.why)
await p.locator('.qxValue').first().fill('① '+one.choices[0])
await p.locator('.qxRight select').nth(1).selectOption('0')
await qx('apply')
assert.equal(await p.evaluate(()=>base.practice[1].answer),0)
assert.equal(await p.evaluate(()=>base.practice[0].choices[0]),'① '+one.choices[0])
await st('next');await st('choose0');await st('incomplete');await st('choose'+((one.answer+1)%3))
assert(await p.locator('.qxWhy').count()===0)
await st('submit');assert((await p.innerText('.qxProgress strong')).includes('1 / 2'))
await st('mistakes');await st('choose'+one.answer);await st('submit');assert((await p.innerText('.qxProgress strong')).includes('1 / 1'))
await qx('preset');await qx('generated');await qx('modify');assert.equal(await p.locator('.qxReview').count(),2);await qx('close')
await qx('paper');assert(!(await p.innerText('.qxPaper')).includes('课堂讲评'));await qx('key');assert((await p.innerText('.qxPaper')).includes('课堂讲评'))
await p.evaluate(()=>window.print=()=>{})
await qx('print');await p.emulateMedia({media:'print'});assert(await p.locator('body>.qxPrint').isVisible());await p.evaluate(()=>dispatchEvent(new Event('afterprint')));await p.emulateMedia({media:'screen'});await qx('close')
const download=async f=>{const job=p.waitForEvent('download');await f();return fs.readFileSync(await(await job).path(),'utf8')}
const data=await download(()=>qx('share'))
assert(!data.includes(key)&&!data.includes(host1)&&!data.includes(model)&&!data.includes(case1.prompt))
const testpage=async (html,kind)=>{
const q=await b.newPage({offline:true,viewport:{width:375,height:812}})
q.setDefaultTimeout(3800)
q.on('pageerror',e=>errors.push(e.stack.slice(0,193)));q.on('request',r=>{if(/^http/.test(r.url()))bad.push(r.url())})
let loc=path.resolve('qa/'+k+'-'+kind+'.html');fs.writeFileSync(loc,html)
try{
await q.goto(url.pathToFileURL(loc).href)
if(kind!=='student')await q.locator(kind==='teacher'?'[data-ui=tool2]':'[data-act=tab][data-val="2"]').click()
await q.waitForSelector('.qxPrompt')
assert((await q.innerText('.qxPrompt')).includes(one.question.slice(0,15)))
if(kind==='student'){assert(await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));for(const a of ['choose'+one.answer,'next','choose0','submit'])await q.click('[data-st='+a+']');assert((await q.innerText('.qxProgress strong')).includes('2 / 2'));await q.screenshot({path:'qa/'+k+'-student.png'})}
else {assert.equal(await q.locator('[data-qx=create]:visible').count(),kind==='teacher'?1:0)}
}finally{await q.close()}
}
await testpage(data,'student')
for(const kind of ['teacher','embed']){
const code=await p.evaluate(t=>t==='teacher'?standalone({title:'课内练习',scenes:[capture()]}):standalone(capture(),true),kind)
assert(!code.includes(key)&&!code.includes(host1))
await testpage(code,kind)
}
assert(!await p.evaluate(secret=>JSON.stringify([localStorage,sessionStorage]).includes(secret),key))
await p.click('[data-act=aiCreate]')
assert.equal(await p.inputValue('#aiKey'),key);assert.equal(await p.inputValue('#aiEndpoint'),api)
await p.keyboard.press('Escape')
await qx('settings');await qx('forget');await qx('create')
assert(await p.locator('[data-qx=generate]').isDisabled());await qx('close')
await p.reload();await learn();await qx('settings');assert.equal(await p.inputValue('#qxKey'),'')
assert(!bad.length);assert.deepEqual(errors.filter(x=>!x.includes('401')),[])
console.log(k,'PASS',requests.length,'mock requests, review, assignment, scoring, print, share, teacher, embed, studio, privacy')
}catch(e){console.log(k,e.stack.slice(0,525),errors.slice(0,2));process.exitCode=1}await p.close()}}finally{await b.close()}})()

