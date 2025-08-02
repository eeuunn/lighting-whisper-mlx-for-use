#!/usr/bin/env python3
"""
간단한 음성-텍스트 변환 도구
한국어와 영어를 동시에 지원하며 결과를 텍스트 파일로 저장합니다.
"""

import os
import sys
from lightning_whisper_mlx import LightningWhisperMLX

def transcribe_audio(audio_path, output_dir="transcripts", model="medium"):
    """
    오디오 파일을 텍스트로 변환하고 파일로 저장
    
    Args:
        audio_path (str): 오디오 파일 경로
        output_dir (str): 결과 저장 폴더
        model (str): 사용할 모델 (tiny, base, small, medium, large-v3)
    """
    
    import time
    
    # 출력 폴더 생성
    os.makedirs(output_dir, exist_ok=True)
    
    # 파일명에서 확장자 제거
    base_name = os.path.splitext(os.path.basename(audio_path))[0]
    
    print(f"🎤 변환 시작: {audio_path}")
    print(f"📝 모델: {model}")
    
    try:
        # 모델 로딩 시간 측정
        print("📥 모델 로딩 중...")
        start_time = time.time()
        whisper = LightningWhisperMLX(
            model=model,
            batch_size=12,
            quant=None
        )
        load_time = time.time() - start_time
        print(f"✅ 모델 로딩 완료 ({load_time:.1f}초)")
        
        # 오디오 변환 시간 측정
        print("🎵 오디오 변환 중...")
        start_time = time.time()
        result = whisper.transcribe(audio_path=audio_path)
        transcribe_time = time.time() - start_time
        
        # 결과 텍스트
        text = result['text'].strip()
        
        # 텍스트 파일로 저장
        output_file = os.path.join(output_dir, f"{base_name}.txt")
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        
        print(f"✅ 변환 완료!")
        print(f"⏱️  총 소요시간: {load_time + transcribe_time:.1f}초 (로딩: {load_time:.1f}초, 변환: {transcribe_time:.1f}초)")
        print(f"📄 저장 위치: {output_file}")
        print(f"📊 텍스트 길이: {len(text)} 문자")
        print(f"📝 내용 미리보기: {text[:100]}...")
        
        return text
        
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return None

def transcribe_folder(input_dir="audio", output_dir="transcripts", model="medium"):
    """
    폴더 내의 모든 오디오 파일을 변환
    
    Args:
        input_dir (str): 오디오 파일들이 있는 폴더
        output_dir (str): 결과 저장 폴더
        model (str): 사용할 모델
    """
    
    # 지원하는 오디오 확장자
    audio_extensions = ['.mp3', '.wav', '.m4a', '.flac', '.aac', '.ogg']
    
    if not os.path.exists(input_dir):
        print(f"❌ 입력 폴더를 찾을 수 없습니다: {input_dir}")
        return
    
    # 오디오 파일 찾기
    audio_files = []
    for file in os.listdir(input_dir):
        if any(file.lower().endswith(ext) for ext in audio_extensions):
            audio_files.append(os.path.join(input_dir, file))
    
    if not audio_files:
        print(f"❌ {input_dir} 폴더에 오디오 파일이 없습니다.")
        print(f"지원 형식: {', '.join(audio_extensions)}")
        return
    
    print(f"🎵 {len(audio_files)}개의 오디오 파일을 찾았습니다.")
    
    # 각 파일 변환
    for i, audio_file in enumerate(audio_files, 1):
        print(f"\n📁 파일 {i}/{len(audio_files)}: {os.path.basename(audio_file)}")
        transcribe_audio(audio_file, output_dir, model)
    
    print(f"\n🎉 모든 파일 변환 완료! 결과는 '{output_dir}' 폴더에 저장되었습니다.")

def auto_process_new_files(model="medium"):
    """
    audio/new 폴더의 파일들을 자동으로 처리하고 완료된 파일을 done 폴더로 이동
    """
    import shutil
    
    new_dir = "audio/new"
    done_dir = "audio/done"
    output_dir = "transcripts"
    
    # 폴더들이 없으면 생성
    os.makedirs(new_dir, exist_ok=True)
    os.makedirs(done_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    # 지원하는 오디오 확장자
    audio_extensions = ['.mp3', '.wav', '.m4a', '.flac', '.aac', '.ogg']
    
    # new 폴더에서 오디오 파일 찾기
    audio_files = []
    for file in os.listdir(new_dir):
        if any(file.lower().endswith(ext) for ext in audio_extensions):
            audio_files.append(os.path.join(new_dir, file))
    
    if not audio_files:
        print("📭 audio/new 폴더에 처리할 오디오 파일이 없습니다.")
        return
    
    print(f"🔄 auto/new 폴더에서 {len(audio_files)}개의 파일을 발견했습니다.")
    print("=" * 60)
    
    # Whisper 모델 초기화 (한 번만)
    print("📥 모델 로딩 중...")
    start_time = time.time()
    whisper = LightningWhisperMLX(
        model=model,
        batch_size=12,
        quant=None
    )
    load_time = time.time() - start_time
    print(f"✅ 모델 로딩 완료 ({load_time:.1f}초)")
    
    # 각 파일 처리
    for i, audio_file in enumerate(audio_files, 1):
        filename = os.path.basename(audio_file)
        print(f"\n📁 파일 {i}/{len(audio_files)}: {filename}")
        print("-" * 40)
        
        try:
            # 변환 시간 측정
            print("🎵 오디오 변환 중...")
            start_time = time.time()
            result = whisper.transcribe(audio_path=audio_file)
            transcribe_time = time.time() - start_time
            
            # 결과 텍스트
            text = result['text'].strip()
            
            # 텍스트 파일로 저장
            base_name = os.path.splitext(filename)[0]
            output_file = os.path.join(output_dir, f"{base_name}.txt")
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(text)
            
            print(f"✅ 변환 완료! ({transcribe_time:.1f}초)")
            print(f"📄 저장 위치: {output_file}")
            print(f"📊 텍스트 길이: {len(text)} 문자")
            print(f"📝 내용 미리보기: {text[:100]}...")
            
            # 완료된 파일을 done 폴더로 이동
            done_file = os.path.join(done_dir, filename)
            shutil.move(audio_file, done_file)
            print(f"📦 파일 이동: {filename} → audio/done/")
            
        except Exception as e:
            print(f"❌ 오류 발생: {e}")
            continue
    
    print(f"\n🎉 자동 처리 완료!")
    print(f"📊 처리된 파일: {len(audio_files)}개")
    print(f"📁 결과 위치: transcripts/ 폴더")
    print(f"📦 완료된 파일: audio/done/ 폴더")

def main():
    """메인 함수"""
    
    # 명령줄 인수 처리
    if len(sys.argv) > 1:
        # 특별한 명령어 처리
        if sys.argv[1] == "help":
            print_usage()
            return
        elif sys.argv[1] == "file":
            # 단일 파일 변환 모드
            if len(sys.argv) < 3:
                print("❌ 파일 경로를 지정해주세요.")
                print("사용법: python transcribe.py file <파일경로> [모델]")
                return
            path = sys.argv[2]
            model = sys.argv[3] if len(sys.argv) > 3 else "medium"
            
            if os.path.isfile(path):
                transcribe_audio(path, "transcripts", model)
            else:
                print(f"❌ 파일을 찾을 수 없습니다: {path}")
            return
        elif sys.argv[1] == "folder":
            # 폴더 변환 모드
            if len(sys.argv) < 3:
                print("❌ 폴더 경로를 지정해주세요.")
                print("사용법: python transcribe.py folder <폴더경로> [모델]")
                return
            path = sys.argv[2]
            model = sys.argv[3] if len(sys.argv) > 3 else "medium"
            
            if os.path.isdir(path):
                transcribe_folder(path, "transcripts", model)
            else:
                print(f"❌ 폴더를 찾을 수 없습니다: {path}")
            return
        else:
            # 모델만 지정된 경우 (기본 자동 처리)
            model = sys.argv[1]
            print(f"🚀 자동 처리 모드를 시작합니다... (모델: {model})")
            auto_process_new_files(model)
            return
    else:
        # 기본 실행: 자동 처리 모드
        print("🚀 자동 처리 모드를 시작합니다...")
        auto_process_new_files("medium")

def print_usage():
    """사용법 출력"""
    print("🎤 음성-텍스트 변환 도구")
    print("=" * 50)
    print()
    print("📖 사용법:")
    print("  python transcribe.py                    # 기본 자동 처리 (medium 모델)")
    print("  python transcribe.py [모델]             # 자동 처리 (모델 지정)")
    print("  python transcribe.py file <파일경로>     # 단일 파일 변환")
    print("  python transcribe.py folder <폴더경로>   # 폴더 내 모든 파일 변환")
    print("  python transcribe.py help               # 도움말 표시")
    print()
    print("📋 모델 옵션:")
    print("  tiny      - 가장 빠름, 정확도 낮음")
    print("  base      - 빠름, 정확도 보통")
    print("  small     - 중간, 정확도 좋음")
    print("  medium    - 느림, 정확도 높음 (기본값)")
    print("  large-v3  - 가장 느림, 정확도 최고")
    print()
    print("📁 폴더 구조:")
    print("  audio/new/     - 변환할 오디오 파일들")
    print("  audio/done/    - 변환 완료된 파일들")
    print("  transcripts/   - 변환 결과 텍스트 파일들")
    print()
    print("💡 예시:")
    print("  python transcribe.py                    # 기본 자동 처리")
    print("  python transcribe.py large-v3           # large-v3 모델로 자동 처리")
    print("  python transcribe.py file audio.mp3     # 단일 파일 변환")
    print("  python transcribe.py folder my_audio/   # 폴더 내 모든 파일 변환")

if __name__ == "__main__":
    main() 