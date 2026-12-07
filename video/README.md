# 실제 화면 기반 Remotion 영상

CODEX_TASK.md의 길이 기준(과정 152초 / 트레일러 54초)을 사용합니다.
현재 결과는 자막 검수 전 초안입니다. CHECKLIST.md에 완료/미완료 항목을 구분합니다.

```sh
cd video
npm ci
npx playwright install chromium
node capture.mjs <원본-worktree> <개선-worktree>
node render.mjs <로컬-출력-폴더>
```

public/voice/process.m4a 및 trailer.m4a가 필요합니다. 음성과 MP4는 커밋하지 않습니다.
public/captures는 실제 로컬 앱 화면입니다. capture-results.json에는 실측과 브라우저 검증 결과가 있습니다.
기존 render.py는 설명용 그래픽을 생성하는 이전 구현으로 보존하며 새 제작에는 render.mjs를 사용합니다.
한국어 글꼴이 설치된 환경에서 렌더링하세요.

대본은 captions.json에서 편집합니다. 자막 타이밍은 무음 구간을 참고한 문장 단위 추정이며, 청취 검수가 필요합니다.
render.mjs는 정적인 장면을 Remotion renderStill로 만들고 FFmpeg concat으로 결합하여 중복 프레임 렌더링을 줄입니다.
결과는 process.mp4(152초), trailer.mp4(54초) 및 ffprobe JSON입니다.
node export-captions.mjs는 현재 작업공간 outputs에 SRT를 내보냅니다.
