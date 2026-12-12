"""마스코트 원본 8장에서 코 두 개를 지우고, 본체처럼 분홍 코 하나를 입 위에 그린다. src/mascot → src/mascot_fix"""
import numpy as np, cv2, os
BASE = ((472, 397, 509, 421), (468, 430, 509, 454))
BOX = {k: BASE for k in ('대기', '화남', '슬픔', '졸림', '놀람')}
BOX['기쁨'] = ((482, 405, 519, 429), (481, 441, 515, 462))
BOX['윙크'] = ((480, 402, 516, 427), (480, 437, 514, 458))
BOX['잠'] = ((475, 405, 510, 429), (473, 445, 515, 470))
K = 8
def nose(img, cx, cy):
    h, w = img.shape[:2]; x0, y0 = int(cx) - 40, int(cy) - 40
    t = np.linspace(0, 2 * np.pi, 240, endpoint=False)
    x = 19 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .85; y = 12.5 * np.sin(t)
    x = x * np.where(y > 0, 1 - .42 * (np.maximum(y, 0) / 12.5) ** 1.5, 1)          # 아래로 갈수록 좁은 둥근 세모
    pts = np.round(np.stack([(x + cx - x0) * K, (y + cy - y0) * K], 1)).astype(np.int32)
    def cov(draw):
        m = np.zeros((80 * K, 80 * K), np.uint8); draw(m); return cv2.resize(m, (80, 80), interpolation=cv2.INTER_AREA)[..., None] / 255.
    roi = img[y0:y0 + 80, x0:x0 + 80].astype(float)
    f = cov(lambda m: cv2.fillPoly(m, [pts], 255)); roi = roi * (1 - f) + np.array([148, 152, 246.]) * f
    o = cov(lambda m: cv2.polylines(m, [pts], True, 255, int(3.6 * K), cv2.LINE_AA)); roi = roi * (1 - o) + np.array([34, 42, 58.]) * o
    img[y0:y0 + 80, x0:x0 + 80] = np.round(roi)
os.makedirs('src/mascot_fix', exist_ok=True)
for k, boxes in BOX.items():
    im = cv2.imdecode(np.fromfile(f'src/mascot/{k}.png', np.uint8), 1); m = np.zeros(im.shape[:2], np.uint8)
    for a, b, c, d in boxes: cv2.rectangle(m, (a - 5, b - 5), (c + 5, d + 5), 255, -1)
    out = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA); soft = cv2.GaussianBlur(out, (0, 0), 4)
    out[m > 0] = soft[m > 0]
    a, b, c, d = boxes[1]; nose(out, (a + c) / 2, (b + d) / 2)
    cv2.imencode('.png', out)[1].tofile(f'src/mascot_fix/{k}.png')
