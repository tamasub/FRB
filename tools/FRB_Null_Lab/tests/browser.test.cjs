const test=require('node:test');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs/promises');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
test('ローカルHTMLの実行・反証実験・証拠保存・狭い画面', async()=>{
  const browser=await chromium.launch({headless:true,...(process.env.CHROMIUM_PATH?{executablePath:process.env.CHROMIUM_PATH}:{}),args:['--no-sandbox']});
  try {
    const page=await browser.newPage({viewport:{width:1280,height:900},acceptDownloads:true});
    const errors=[],external=[];
    page.on('pageerror',e=>errors.push(e.message));
    page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url());});
    await page.goto(pathToFileURL(path.join(__dirname,'..','index.html')).href);
    assert.equal(await page.locator('#status').textContent(),'未実行');
    await page.selectOption('#repeat','1000');await page.click('#run');
    assert.equal(await page.locator('#status').textContent(),'PASS');
    assert.equal(await page.locator('#m-commands').textContent(),'0');
    assert.equal(await page.locator('tbody tr').count(),8);
    const [download]=await Promise.all([page.waitForEvent('download'),page.click('#export')]);
    const evidence=JSON.parse(await fs.readFile(await download.path(),'utf8'));
    assert.equal(evidence.actual.completed,1000);assert.equal(evidence.status,'PASS');
    await page.selectOption('#repeat','1');await page.selectOption('#preset','blocked');await page.click('#run');
    assert.equal(await page.locator('#status').textContent(),'FAIL');
    assert.equal(await page.locator('#m-blocked').textContent(),'1');
    assert.equal(await page.locator('#snap-result').textContent(),'差分なし');
    await page.selectOption('#preset','restore');await page.click('#run');
    assert.equal(await page.locator('#m-commands').textContent(),'2');
    assert.equal(await page.locator('#snap-result').textContent(),'差分なし');
    assert.equal(await page.locator('#status').textContent(),'FAIL');
    await page.selectOption('#preset','read');await page.click('#run');
    assert.equal(await page.locator('#status').textContent(),'FAIL');
    await page.selectOption('#preset','output');await page.click('#run');
    assert.equal(await page.locator('#snap-result').textContent(),'差分あり');
    await page.fill('#source','{"actions":[{"op":"invalid"}]}');await page.click('#run');
    assert.equal(await page.locator('#status').textContent(),'FAIL');
    assert.equal(await page.locator('#error').isVisible(),true);
    await page.selectOption('#preset','nothing');await page.click('#run');
    assert.equal(await page.locator('#status').textContent(),'PASS');
    for(const width of [1280,390]){
      await page.setViewportSize({width,height:900});
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    }
    assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
    if(process.env.SCREENSHOT){
      await page.setViewportSize({width:1280,height:900});
      await page.screenshot({path:process.env.SCREENSHOT,fullPage:true});
    }
  } finally {await browser.close();}
});
