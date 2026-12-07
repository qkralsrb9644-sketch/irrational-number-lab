from PIL import Image, ImageDraw, ImageFont
import subprocess, pathlib, math
P=pathlib.Path(__file__).resolve().parent
OUT=P.parent.parent
W,H=1280,720
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'; BOLD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def font(n,b=False): return ImageFont.truetype(BOLD if b else FONT,n,index=1)
process=[(0,'무리수 탐정단 2.0','중학교 3학년 · 수학 탐구 웹앱','공식을 암기하는 수학에서 직접 발견하는 수학으로','intro'),(23,'01  첫 화면 개선','595px → 460px','첫 화면의 높이를 줄이고 제목의 줄바꿈을 개선','hero'),(48,'02  학습 진행 상황','5px → 9px','진행 막대를 확대하고 완료 체크 표시를 추가','progress'),(72,'03  정밀 수사 기능','√2 · √3 · √5 · √9','소수 자릿수를 선택하며 근삿값의 범위를 탐구','axis'),(96,'AI와 함께 개선하기','실제 요청: 기존 프로젝트를 바탕으로 과제물을 만들어줘','코드 변경 기록과 CHECKLIST.md에 개선 이유 정리','prompt'),(115,'수학 수업에 활용하기','분류 미션 · 출구 티켓 · PDF','학생용 활동지와 교사용 지도 자료 제공','quiz'),(139,'무리수 탐정단','작은 질문에서 시작하는 수학','qkralsrb9644-sketch.github.io/irrational-number-lab/','end')]
trailer=[(0,'분수로 나타낼 수 없는 수?','한 변이 1인 정사각형','대각선의 길이에서 시작되는 수학의 비밀','intro'),(10,'직접 움직이며 발견하다','대각선 길이 탐구','슬라이더로 제곱해서 2가 되는 수에 접근','square'),(20,'정밀 수사','√2 · √3 · √5 · √9','수직선에서 근삿값의 범위를 좁혀 보세요','axis'),(29,'수의 정체를 밝혀라','유리수와 무리수 분류','분류 미션과 학습 확인 문제','quiz'),(37,'교실에서도 바로 활용','학습자료 + 활동지','웹 탐구와 종이 활동을 함께','pdf'),(45,'무리수 탐정단','지금 시작해 보세요','qkralsrb9644-sketch.github.io/irrational-number-lab/','end')]
def draw(scene,i,total):
 t,title,sub,cap,kind=scene; im=Image.new('RGB',(W,H),'#f5f2f9'); d=ImageDraw.Draw(im)
 def txt(x,y,s,n=30,b=False,c='#252139',anchor=None): d.text((x,y),s,font=font(n,b),fill=c,anchor=anchor)
 def rr(box,fill,outline=None,r=18):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=2)
 d.rectangle((0,0,W,82),fill='#252139');txt(54,24,'√2   MATH DETECTIVE LAB',27,True,'#e5d5ff');txt(1224,27,f'{i+1:02d} / {total:02d}',24,False,'#c4e69a','ra')
 txt(56,112,title,48,True);txt(58,185,sub,29,False,'#6840af')
 rr((55,245,1225,584),'#ffffff','#ddd3ea')
 if kind in ('intro','square','end'):
  d.rectangle((825,284,1075,534),fill='#e9def8',outline='#6840af',width=3);d.line((825,534,1075,284),fill='#6840af',width=7);txt(958,386,'√2',63,True,'#6840af');txt(950,550,'1',24,False,'#6840af','mm');txt(800,410,'1',24,False,'#6840af','mm')
  txt(105,326,'1² + 1² = (√2)²',49,True);txt(105,420,'정확한 값과 근삿값',34);txt(105,477,'√2 ≈ 1.41421356…',33,True,'#6840af')
 elif kind=='hero':
  for j,x in enumerate([95,670]):
   txt(x,269,['BEFORE','AFTER'][j],25,True,'#6840af'); rr((x,315,x+500,550),'#f5f2f9','#d9cce9');hh=[172,130][j];rr((x+20,333,x+480,333+hh),'#e9def8');txt(x+38,347,'수상한 수, √2',30,True);txt(x+38,391,['최소 높이 595px','최소 높이 460px'][j],25);d.rectangle((x+20,348+hh,x+480,362+hh),fill='#c4e69a')
 elif kind=='progress':
  for j,y in enumerate([286,431]):
   txt(100,y,['BEFORE  5px','AFTER  9px'][j],25,True,'#6840af');rr((100,y+53,1170,y+53+[10,18][j]),'#e9def8',r=5);rr((100,y+53,530,y+53+[10,18][j]),'#6840af',r=5);txt(100,y+82,['사건 접수 완료','✓  사건 접수 완료'][j],25,True,'#48732e')
 elif kind=='axis':
  txt(110,278,'BEFORE  √2 중심     →     AFTER  여러 제곱근 비교',27,True,'#6840af');txt(110,340,'1.732 < √3 < 1.733',44,True);d.line((145,470,1135,470),fill='#6840af',width=4);x=195;d.line((145,450,145,492),fill='#6840af',width=3);d.line((1135,450,1135,492),fill='#6840af',width=3);d.ellipse((x-10,460,x+10,480),fill='#698b27');txt(x+15,425,'√3',30,True,'#48732e');txt(145,515,'1.732',28,False,anchor='mm');txt(1135,515,'1.733',28,False,anchor='mm')
 elif kind=='prompt':
  txt(100,285,'PROMPTS.md',29,True,'#6840af');txt(100,355,'“기존 프로젝트를 바탕으로 과제물을 만들어줘”',37,True);txt(100,440,'75dc13e  →  7bf77e1  →  9fd3658',31,False);txt(100,505,'실제 코드 변경 기록 · 2026.12.07',25,False,'#48732e')
 else:
  for j,(a,b) in enumerate([('√4 = 2','유리수'),('√3','무리수'),('0.333…','유리수') ] if kind=='quiz' else [('01','개념 학습자료'),('02','학생 활동지'),('03','교사용 지도 자료')]):
   x=90+j*380;rr((x,302,x+350,540),'#f5f2f9','#ddd3ea');txt(x+175,380,a,42,True,'#6840af','mm');txt(x+175,470,b,28,True,'#48732e','mm')
 d.rectangle((0,610,W,H),fill='#252139');txt(640,650,cap,26 if len(cap)<47 else 22,False,'#ffffff','mm');txt(1220,695,'설명용 그래픽 · 실제 화면 캡처 아님',16,False,'#c5b9d8','ra');return im
for name,scenes,duration in [('process',process,152),('trailer',trailer,54)]:
 folder=P/'frames'/name;folder.mkdir(parents=True,exist_ok=True); lines=[]
 for i,s in enumerate(scenes):
  f=folder/f'{i:02}.png';draw(s,i,len(scenes)).save(f);lines.extend([f"file '{f}'",f'duration {(scenes[i+1][0] if i+1<len(scenes) else duration)-s[0]}'])
 lines.append(f"file '{f}'"); concat=folder/'concat.txt';concat.write_text('\n'.join(lines));audio=P/'public'/'voice'/f'{name}.m4a';subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',str(concat),'-i',str(audio),'-vf','fps=30,format=yuv420p','-af','highpass=f=70,apad','-t',str(duration),'-c:v','libx264','-preset','ultrafast','-crf','24','-threads','4','-c:a','aac','-b:a','128k','-movflags','+faststart',str(OUT/f'{name}.mp4')],check=True)
