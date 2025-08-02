#!/usr/bin/env python3
"""
간단한 테스트 스크립트
"""

import os
from lightning_whisper_mlx import LightningWhisperMLX

def test_whisper():
    """Whisper 모델 테스트"""
    print("🔍 Lightning Whisper MLX 테스트")
    print("=" * 40)
    
    try:
        # 모델 로딩 테스트
        print("📥 모델 로딩 중...")
        whisper = LightningWhisperMLX(
            model="medium",  # medium 모델 사용
            batch_size=12,
            quant=None
        )
        print("✅ 모델 로딩 성공!")
        
        # 폴더 구조 확인
        print("\n📁 폴더 구조 확인:")
        if os.path.exists("audio"):
            print("✅ audio/ 폴더 존재")
            files = [f for f in os.listdir("audio") if f.lower().endswith(('.mp3', '.wav', '.m4a', '.flac', '.aac', '.ogg'))]
            if files:
                print(f"✅ audio/ 폴더에 {len(files)}개의 오디오 파일 발견")
                for file in files:
                    print(f"   - {file}")
            else:
                print("⚠️  audio/ 폴더에 오디오 파일이 없습니다")
        else:
            print("❌ audio/ 폴더가 없습니다")
        
        if os.path.exists("transcripts"):
            print("✅ transcripts/ 폴더 존재")
        else:
            print("❌ transcripts/ 폴더가 없습니다")
        
        print("\n🎉 테스트 완료! 사용 준비가 되었습니다.")
        print("\n사용법:")
        print("1. 오디오 파일을 audio/ 폴더에 넣으세요")
        print("2. python transcribe.py 실행")
        print("3. transcripts/ 폴더에서 결과 확인")
        
    except Exception as e:
        print(f"❌ 테스트 실패: {e}")

if __name__ == "__main__":
    test_whisper() 