// Draws each made-up case of cases.json as a phone screenshot: node evals/screenshot-read/pictures.mjs <folder>
import {readFile} from 'node:fs/promises';
import {chromium} from '../../tests/browser.mjs';
const folder=process.argv[2],cases=JSON.parse(await readFile(new URL('cases.json',import.meta.url)));
const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',headless:true,args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:420,height:640},deviceScaleFactor:2});
for(const c of cases){await page.setContent(`<body style="font:18px/1.45 sans-serif;margin:28px;color:#222">${c.html}</body>`);await page.screenshot({path:`${folder}/${c.name}.png`})}
await browser.close();
