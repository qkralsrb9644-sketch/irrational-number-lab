import {bundle} from '@remotion/bundler';
import {renderMedia,selectComposition} from '@remotion/renderer';
import {chromium} from 'playwright';
import {mkdir} from 'node:fs/promises';
import path from 'node:path';
const out=process.argv[2];if(!out)throw Error('Pass output folder');
await mkdir(out,{recursive:true});
const serveUrl=await bundle({entryPoint:path.resolve('index.jsx')});
for(const name of ['process','trailer']){const browserExecutable=chromium.executablePath();const composition=await selectComposition({serveUrl,id:name,browserExecutable});await renderMedia({serveUrl,composition,codec:'h264',outputLocation:path.resolve(out,`${name}-draft.mp4`),browserExecutable,concurrency:4});console.log(`Rendered ${name}`);}
