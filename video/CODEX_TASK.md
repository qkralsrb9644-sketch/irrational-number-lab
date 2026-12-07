# 최종 영상 제작 작업 — Codex
기존 커밋 기록을 유지한다. 날짜를 조작하지 않는다.

## 입력
- 제작자 녹음: 로컬 video/public/voice/process.m4a, trailer.m4a (공개 저장소에 원본 음성 업로드하지 않음).
- 원본 커밋: 3a8fcb8c33b0d7c1a587d3e094f33a099152ab2b
- 개선 버전: 현재 main
- 배포: https://qkralsrb9644-sketch.github.io/irrational-number-lab/

## 작업
1. 원본과 현재 버전을 별도 git worktree로 열고 로컬 서버를 실행한다. Playwright로 동일 뷰포트의 실제 화면을 캡처한다.
2. 첫 화면 높이 및 줄바꿈, 진행 막대 및 완료 표시, 정밀 수사 기능의 실제 전후 비교를 확보한다.
3. Remotion 프로젝트를 video/에 구성한다. 실제 녹음에 맞춰 과정 영상 152초, 트레일러 54초로 제작하고 한국어 자막을 동기화한다. 발화와 일치하지 않는 자막을 수정한다.
4. 실제 화면 캡처, 수직선 시연, 분류 미션, PDF 자료실을 활용한다. 실제 프롬프트는 루트 PROMPTS.md에서 확인한다.
5. npm test와 npm run verify를 실행하고 모바일, 미응답 문항, 저장 불가 상태를 확인한다. 결과를 기록한다.
6. process.mp4 및 trailer.mp4를 렌더링하고 ffprobe로 영상 길이와 오디오 스트림을 확인한다.
7. 영상 소스 및 비개인정보 캡처를 일반 커밋으로 반영한다. 실제로 수행한 작업만 video/CHECKLIST.md에 기록한다.
8. 원본 음성 및 영상 공개 여부는 제작자 확인을 받는다. MP4는 Padlet 본문 및 댓글에 직접 첨부한다.

현재 문서는 작업 지시서이며 Codex 실행이나 영상 렌더링 완료를 의미하지 않는다.
