import {bundle} from '@remotion/bundler';
import {renderStill,selectComposition} from '@remotion/renderer';
import {chromium} from 'playwright';
import {mkdir,readFile,writeFile} from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
import ffmpeg from 'ffmpeg-static';
import probe from 'ffprobe-static';
import path from 'node:path';
const out=path.resolve(process.argv[2]||'output');await mkdir(out,{recursive:true});
const captions=JSON.parse(await readFile('captions.json','utf8'));
const serveUrl=await bundle({entryPoint:path.resolve('index.jsx')});
const browserExecutable=chromium.executablePath();
for(const [name,duration] of [['process',152],['trailer',54]]){
 const composition=await selectComposition({serveUrl,id:name,browserExecutable});
 const folder=path.resolve('frames',name);await mkdir(folder,{recursive:true});
 const points=[...new Set([0,duration,...captions[name].flatMap(c=>c.slice(0,2))])].sort((a,b)=>a-b);const lines=[];
 for(let i=0;i<points.length-1;i++){const file=path.join(folder,`${i}.png`);await renderStill({serveUrl,composition,browserExecutable,frame:Math.ceil(points[i]*30),output:file});lines.push(`file '${file.replaceAll('\\','/')}'`,`duration ${points[i+1]-points[i]}`);console.log(name,i+1,'/',points.length-1);}
 lines.push(lines.at(-2));const list=path.join(folder,'concat.txt');await writeFile(list,lines.join('\n'));
 const target=path.join(out,`${name}.mp4`);execFileSync(ffmpeg,['-y','-v','error','-f','concat','-safe','0','-i',list,'-i',`public/voice/${name}.m4a`,'-vf','fps=30,format=yuv420p','-t',String(duration),'-c:v','libx264','-preset','fast','-crf','20','-c:a','aac','-movflags','+faststart',target],{stdio:'inherit'});
 const report=execFileSync(probe.path,['-v','error','-show_entries','format=duration:stream=codec_type,codec_name,width,height','-of','json',target],{encoding:'utf8'});await writeFile(path.join(out,`${name}-probe.json`),report);console.log(report);
}
