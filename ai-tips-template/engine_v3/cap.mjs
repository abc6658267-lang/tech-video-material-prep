import puppeteer from 'puppeteer-core';
import fs from 'fs';
const [,, mode, a, b, out] = process.argv; // mode: stills "t1,t2,.." outdir | frames start end outdir
const browser = await puppeteer.launch({executablePath:'/usr/bin/google-chrome', headless:'new', args:['--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1']});
const page = await browser.newPage();
await page.setViewport({width:1920,height:1080});
page.on('pageerror', e=>{ console.error('PAGEERROR', e.message); process.exitCode=2; });
await page.goto('http://127.0.0.1:8768/index.html', {waitUntil:'load'});
await page.waitForFunction('window.READY===true', {timeout:60000});
if (mode==='stills'){
  fs.mkdirSync(b,{recursive:true});
  for (const t of a.split(',').map(Number)){ await page.evaluate(t=>{ render(t); return Promise.all(window.PEND||[]); }, t); await page.screenshot({path:`${b}/s_${t.toFixed(2).padStart(7,'0')}.jpg`, type:'jpeg', quality:80}); }
} else if (mode==='frames'){
  fs.mkdirSync(out,{recursive:true});
  const fps=30; const s=+a, e=+b; const t0=Date.now();
  for (let i=s;i<e;i++){ await page.evaluate(t=>{ render(t); return Promise.all(window.PEND||[]); }, i/fps); if(process.env.SETTLE) await page.evaluate(ms=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,ms)))), +process.env.SETTLE); await page.screenshot({path:`${out}/f_${String(i).padStart(6,'0')}.jpg`, type:'jpeg', quality:92}); if(i%300===0) console.log('frame',i,((Date.now()-t0)/1000).toFixed(0)+'s'); }
} else if (mode==='ev'){
  const ev = await page.evaluate(()=>({DUR:window.DUR, EV:window.EV}));
  fs.writeFileSync(a, JSON.stringify(ev));
}
await browser.close();
