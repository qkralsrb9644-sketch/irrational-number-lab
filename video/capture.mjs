import {chromium} from 'playwright';
import http from 'node:http';
import {readFile,mkdir,writeFile} from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
const roots=process.argv.slice(2);
if(roots.length!==2) throw Error('Pass original and current checkout paths');
await mkdir('public/captures',{recursive:true});
const browser=await chromium.launch({headless:true});
const results={};
try {for(const [i,root] of roots.entries()) {
 const version=i?'after':'before';
 const server=http.createServer(async(req,res)=>{try{const name=new URL(req.url,'http://localhost').pathname;const file=path.resolve(root,'.'+(name==='/'?'/index.html':name));if(!file.startsWith(path.resolve(root)+path.sep))throw Error();res.setHeader('Content-Type',({'.js':'text/javascript','.css':'text/css','.html':'text/html','.svg':'image/svg+xml'})[path.extname(file)]||'application/octet-stream');res.end(await readFile(file));}catch{res.statusCode=404;res.end();}});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const context=await browser.newContext({viewport:{width:1280,height:720}});const page=await context.newPage();
 try {await page.goto(`http://127.0.0.1:${server.address().port}`);await page.evaluate(()=>document.fonts.ready);
 const shot=async(name,selector)=>{if(selector)await page.locator(selector).scrollIntoViewIfNeeded();await page.screenshot({path:`public/captures/${version}-${name}.png`});};
 await shot('hero');results[version]={hero:await page.locator('.hero').boundingBox(),title:await page.locator('h1').innerText()};
 await page.locator('[data-complete="case"]').click();await shot('progress','.progress-row');
 await shot('lab','#lab');
 if(await page.locator('#root-select').count()){await page.locator('#root-select').selectOption('3');await shot('precision','.precision-lab');}
 else await shot('precision','#lab');
 await shot('mission','#mission');await shot('resources','#resources');
 if(i){await page.locator('#cards-form button[type=submit]').click();assert.match(await page.locator('#cards-summary').innerText(),/8문항/);results.unanswered=true;
 await page.setViewportSize({width:390,height:844});await page.goto(`http://127.0.0.1:${server.address().port}`);assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await shot('mobile');results.mobileNoOverflow=true;
 await page.addInitScript(()=>{Storage.prototype.setItem=()=>{throw new Error('blocked')};});await page.reload();await page.locator('[data-complete="case"]').click();assert(await page.locator('#storage-notice').isVisible());results.storageNotice=true;}
 }finally{await context.close();await new Promise(r=>server.close(r));}
}await writeFile('capture-results.json',JSON.stringify(results,null,2));}finally{await browser.close();}
