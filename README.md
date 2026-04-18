# VoiceForge 🎙️

VoiceForge는 **F5-TTS 모델**의 Zero-Shot 보이스 클로닝 기능을 웹 브라우저에서 쉽고 직관적으로 사용할 수 있도록 만든 로컬 전용 웹 UI 애플리케이션입니다.

본인의 음성(레퍼런스) 파일 1개와 대본만 업로드하면, 해당 목소리 톤과 말투를 복제하여 새로운 텍스트를 읽어주는 음성 생성이 가능합니다. 영어·한국어 모두 지원합니다.

## ✨ 기능 특징
- **로컬 구동**: 외부 서버로 데이터를 전송하지 않고 사용자의 PC(Mac MPS, CUDA, 또는 CPU) 환경에서 100% 로컬로 구동됩니다.
- **자동 웨이트 다운로드**: 처음 실행 시 F5-TTS 가중치(~1.3GB)와 Vocos 보코더가 HuggingFace에서 자동으로 내려받아집니다. 별도 다운로드 명령 불필요.
- **자동 전사(STT)**: 레퍼런스 음성을 업로드하면 Whisper가 내용을 자동으로 전사해 입력 시간을 줄여줍니다.
- **직관적인 UI**: 파일 업로드 → 대본 확인 → 텍스트 입력 → 생성하기의 단순한 흐름.
- **긴 내레이션 대응**: F5-TTS가 긴 텍스트도 자연스럽게 생성할 수 있도록 설계되었습니다 (Phase 2에서 청크 분할 추가 예정).

## 🚀 설치 및 초기 세팅

초기 세팅은 딱 한 번만 수행하면 됩니다. Mac / Linux 환경 기준입니다.

### 1단계: 가상 환경 생성 및 패키지 설치
프로젝트 폴더 안에서 터미널을 열고 아래 명령어를 순서대로 실행하세요.

```bash
# 1. 가상 환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate

# 2. 필수 라이브러리 전체 설치
pip install -r requirements.txt
```

> **참고**: 오디오 변환을 위해 `ffmpeg`가 OS에 설치되어 있어야 합니다. macOS에서는 Homebrew로 설치하세요. (`brew install ffmpeg`)

### 2단계: 모델 가중치 준비 (자동)
별도로 다운로드 명령을 실행할 필요가 없습니다. 처음 서버를 실행하면 F5-TTS 가중치와 Whisper-tiny, Vocos 보코더가 HuggingFace에서 자동으로 내려받아 `~/.cache/huggingface/` 아래에 캐시됩니다.

초고속 다운로드를 원하면 아래 환경변수를 활성화한 뒤 실행하세요.

```bash
export HF_HUB_ENABLE_HF_TRANSFER=1
```

---

## 🏃‍♂️ 사용 및 실행 방법

### 웹 서버 실행
```bash
python app.py
```

- 터미널에 `[*] All models ready on mps!` 라는 문구가 뜨면 성공입니다. (첫 실행은 모델 다운로드 때문에 수 분 걸릴 수 있습니다)
- 브라우저를 열고 `http://localhost:8000` 에 접속하여 서비스를 이용해 보세요 🎉.

---

### (선택) CLI 모드로 실행하기
터미널에서 반복적으로 음성을 생성하고 싶다면 CLI 모드를 사용하세요.

```bash
python cli.py --ref-audio path/to/your_voice.wav --ref-text "레퍼런스 음성의 실제 대본"
```

프롬프트가 뜨면 생성할 텍스트를 입력하고 Enter — 결과는 현재 디렉터리에 `output_1.wav`, `output_2.wav`… 순으로 저장됩니다.

---

## 🔧 동작 환경
- **권장**: Apple Silicon Mac (M1/M2/M3) + 16GB 이상 메모리 — MPS 가속 사용
- **대안**: CUDA GPU 또는 CPU (CPU는 느리지만 동작)
- **Python**: 3.10 이상
