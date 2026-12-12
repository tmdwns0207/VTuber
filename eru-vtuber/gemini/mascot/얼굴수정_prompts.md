> **참고:** 이 방법(주둥이 타원 추가)은 큰 입과 수염처럼 보여서 쓰지 않았어요. 최종 그림은 `tools/fix_mascot_nose.py`로 원본에서 코만 하나로 고친 것입니다. 주둥이 버전은 `src/mascot_muzzle`에 보관했어요.

# 마스코트 얼굴 수정 (코 두 개 → 시트처럼 코 하나 + 주둥이)

만든 마스코트 8장 대부분에 **코가 두 개**(위 분홍 타원 + 아래 분홍/갈색 하트 모양)로 그려졌어요.
시트의 SD 그림은 **눈 사이에 작은 분홍 코 하나**, 그 아래에 **연한 분홍 타원 주둥이**가 있고 입은 그 주둥이 안에 있어요.

## 사용 방법
- 그림마다 제미나이 **새 대화**를 여세요.
- 그림 **두 장**을 이 순서로 첨부하세요.
  1. 고칠 마스코트 그림(예: `src/mascot/대기.png`)
  2. `SD_참고.png`(시트의 앉은 그림을 잘라 키운 것)
- 아래 프롬프트를 통째로 붙여 넣으세요. 8장 모두 같은 프롬프트를 써요.
- 결과는 원래와 같은 파일 이름(`대기.png`, `기쁨.png` …)으로 `src/mascot_fix` 폴더에 넣어 주세요. 원본은 그대로 두세요.
- 확인할 것: 코가 하나인지, 표정(눈·입 모양)이 그대로인지, 몸·자세·크기·위치가 바뀌지 않았는지.

## 프롬프트

```
Edit the FIRST attached image only. The SECOND image is the character design reference.
In the first image the puppy's face is drawn wrong: it has TWO noses (a small pink nose between the eyes, plus a second pink or brown heart-shaped nose just below it). Fix the face to match the reference:
- Keep only ONE nose: the small pink oval nose between the eyes, exactly where it is now. Completely remove the second nose shape below it and fill that area with the same cream skin.
- Add the light pink oval muzzle from the reference around the mouth area, below the nose, with a thin dark outline like the reference. The mouth sits inside this muzzle.
- Keep the current facial expression exactly as it is: the same eye shape (open, closed, winking, teary, etc.), the same eyebrows, and the same mouth shape, just placed inside the muzzle.
Do NOT change anything else: same pose, same body, same outfit, same ears and sprout leaves, same beauty mark, same blush, same size and exact same position in the frame, same canvas size, same line style and colors, same plain white background and floor shadow. No text, no extra effects.
```
