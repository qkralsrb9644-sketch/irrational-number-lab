# 영상 제작 CHECKLIST

- 앱: 무리수 탐정단 2.0
- 배포: https://qkralsrb9644-sketch.github.io/irrational-number-lab/
- 제작 과정 영상: process.mp4 (152초)
- 트레일러: trailer.mp4 (54초)
- 영상 소스: [render.py](render.py)

| 항목 | 현재 구현 | 이유 |
|---|---|---|
| 음성 | 제작자 본인 녹음 활용 | 직접 제작 의도 전달 |
| 화면 | 설명용 도형과 비교 그래픽 | 수학 개념과 개선 내용 설명 |
| 과정 | 첫 화면, 진행 표시, 정밀 수사 기능 비교 | 실제 코드 변경 근거 전달 |
| 영상 출력 | Python/Pillow 및 FFmpeg, 1280×720, 30fps, MP4 | 두 영상의 길이 조건 충족 |

## 제작 상태
- ChatGPT에서 영상 초안 제작 및 렌더링, 소스 코드 커밋 완료.
- 실제 브라우저 화면 캡처 대신 설명용 그래픽 사용.
- Claude/Codex 실행 및 해당 도구를 통한 최종 렌더링은 미완료.
- 원본 음성과 MP4는 공개 저장소에 업로드하지 않음.
- 후속 작업은 [CODEX_TASK.md](CODEX_TASK.md) 참조.
