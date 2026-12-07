import fs from 'node:fs';
import path from 'node:path';
const out=process.argv[2];if(!out)throw Error('Pass output folder');fs.mkdirSync(out,{recursive:true});
const data=JSON.parse(fs.readFileSync('captions.json','utf8'));
const stamp=t=>new Date(Math.round(t*1000)).toISOString().slice(11,23).replace('.',',');
for(const [name,cues] of Object.entries(data)){const s=cues.map(([a,b,t],i)=>`${i+1}\n${stamp(a)} --> ${stamp(b)}\n${t}\n`).join('\n');fs.writeFileSync(path.join(out,`${name}.srt`),s);}
