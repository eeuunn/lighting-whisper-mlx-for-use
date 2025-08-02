# 🎤 Whisper MLX - 개인용 한국어 음성-텍스트 변환 도구

Apple Silicon Mac에서 최적화된 Whisper 모델을 사용한 개인용 한국어 음성-텍스트 변환 도구입니다. MLX 프레임워크를 기반으로 하여 빠르고 효율적인 음성 인식을 제공합니다.

## ✨ 주요 기능

- 🚀 **Apple Silicon 최적화**: MLX 프레임워크로 M1/M2/M3 Mac에서 최고 성능
- 🇰🇷 **한국어 지원**: 한국어와 영어를 동시에 지원하는 다국어 인식
- 📁 **자동 처리**: `audio/new` 폴더의 파일을 자동으로 처리하고 `audio/done`으로 이동
- 🎯 **다양한 모델**: tiny부터 large-v3까지 5가지 모델 선택 가능
- 📝 **텍스트 저장**: 변환 결과를 UTF-8 인코딩으로 텍스트 파일 저장
- 🎵 **다양한 형식**: MP3, WAV, M4A, FLAC, AAC, OGG 등 지원

## 🛠️ 설치 방법

### 1. Python 환경 설정
```bash
# Python 3.8 이상 필요
python3 --version

# 가상환경 생성 (권장)
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate     # Windows
```

### 2. 의존성 설치
```bash
pip install -r requirements.txt
```

## 📖 사용법

### 기본 사용법 (가장 간단)

1. **오디오 파일 준비**: 변환할 오디오 파일을 `audio/new/` 폴더에 넣습니다.

2. **실행**: 
```bash
python transcribe.py
```

3. **결과 확인**: 
   - 변환된 텍스트는 `transcripts/` 폴더에 저장됩니다
   - 처리된 오디오 파일은 `audio/done/` 폴더로 이동됩니다

### 고급 사용법

#### 모델 선택
```bash
# 기본 모델 (medium)
python transcribe.py

# 다른 모델 사용
python transcribe.py tiny      # 가장 빠름
python transcribe.py base      # 빠름
python transcribe.py small     # 중간
python transcribe.py medium    # 기본값
python transcribe.py large-v3  # 가장 정확
```

#### 단일 파일 변환
```bash
python transcribe.py file audio.mp3
python transcribe.py file audio.mp3 large-v3
```

#### 폴더 내 모든 파일 변환
```bash
python transcribe.py folder my_audio/
python transcribe.py folder my_audio/ small
```

#### 도움말 보기
```bash
python transcribe.py help
```

## 📁 폴더 구조

```
whisper/
├── audio/
│   ├── new/          # 변환할 오디오 파일들
│   └── done/         # 변환 완료된 파일들
├── transcripts/      # 변환 결과 텍스트 파일들
├── mlx_models/       # MLX 모델 파일들
├── transcribe.py     # 메인 스크립트
├── requirements.txt  # Python 의존성
└── README.md        # 이 파일
```

## 🎯 모델 비교

| 모델 | 크기 | 속도 | 정확도 | 용도 |
|------|------|------|--------|------|
| tiny | 39MB | ⚡⚡⚡ | ⭐⭐ | 빠른 테스트 |
| base | 74MB | ⚡⚡ | ⭐⭐⭐ | 일반적인 용도 |
| small | 244MB | ⚡ | ⭐⭐⭐⭐ | 좋은 품질 |
| medium | 769MB | 🐌 | ⭐⭐⭐⭐⭐ | **추천** |
| large-v3 | 1550MB | 🐌🐌 | ⭐⭐⭐⭐⭐ | 최고 품질 |

## 💡 사용 예시

### 1. 회의 녹음 변환
```bash
# 회의 녹음 파일을 audio/new/에 넣고
python transcribe.py large-v3
# transcripts/에서 결과 확인
```

### 2. 강의 녹음 변환
```bash
# 강의 파일들을 audio/new/에 넣고
python transcribe.py medium
# 자동으로 모든 파일 처리
```

### 3. 빠른 테스트
```bash
# 짧은 오디오 파일로 빠른 테스트
python transcribe.py tiny
```

## 🔧 고급 설정

### 배치 크기 조정
`transcribe.py` 파일에서 `batch_size` 값을 조정하여 메모리 사용량과 속도를 조절할 수 있습니다:

```python
whisper = LightningWhisperMLX(
    model=model,
    batch_size=12,  # 이 값을 조정
    quant=None
)
```

### 출력 폴더 변경
기본 출력 폴더를 변경하려면 함수 호출 시 `output_dir` 매개변수를 수정하세요.

## 🐛 문제 해결

### 일반적인 문제들

1. **모델 로딩 오류**
   ```bash
   # 모델 파일이 손상된 경우 재다운로드
   rm -rf mlx_models/
   python transcribe.py  # 자동으로 모델 다운로드
   ```

2. **메모리 부족**
   ```bash
   # 더 작은 모델 사용
   python transcribe.py tiny
   # 또는 배치 크기 줄이기
   ```

3. **한국어 인식이 안 좋은 경우**
   ```bash
   # 더 큰 모델 사용
   python transcribe.py large-v3
   ```

### 지원되는 오디오 형식
- MP3 (.mp3)
- WAV (.wav)
- M4A (.m4a)
- FLAC (.flac)
- AAC (.aac)
- OGG (.ogg)

## 🙏 감사의 말

- [OpenAI Whisper](https://github.com/openai/whisper) - 음성 인식 모델
- [MLX](https://github.com/ml-explore/mlx) - Apple Silicon 최적화 프레임워크
- [Lightning Whisper MLX](https://mustafaaljadery.github.io/lightning-whisper-mlx/?utm_source=pytorchkr&ref=pytorchkr) - MLX 포팅

---

이 도구는 개인 사용을 위해 Lightning Whisper MLX를 기반으로 만든 것입니다.