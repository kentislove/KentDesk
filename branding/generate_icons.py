# -*- coding: utf-8 -*-
"""
KentDesk 專屬品牌圖示產生器
產生高解析度向量圖示（icon.svg）、多尺寸 png 與微軟視窗多層解析度圖示檔（icon.ico）。
"""

from pathlib import Path
from PIL import Image, ImageDraw

OUT_DIR = Path(__file__).resolve().parent / "icons"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="55%" stop-color="#0369A1"/>
      <stop offset="100%" stop-color="#0EA5E9"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#E0F2FE"/>
    </linearGradient>
  </defs>
  <rect x="24" y="24" width="464" height="464" rx="104" fill="url(#bgGrad)"/>
  <rect x="36" y="36" width="440" height="440" rx="94" fill="none" stroke="#38BDF8" stroke-opacity="0.35" stroke-width="8"/>
  <!-- Geometric K -->
  <rect x="136" y="124" width="56" height="264" rx="20" fill="#FFFFFF"/>
  <polygon points="196,252 324,124 388,124 256,256 392,388 324,388 196,260" fill="url(#accentGrad)"/>
  <!-- Remote Link Signal Dot -->
  <circle cx="386" cy="146" r="24" fill="#34D399"/>
  <circle cx="386" cy="146" r="10" fill="#FFFFFF"/>
</svg>
"""


def 繪製高解析主圖(尺寸: int = 1024) -> Image.Image:
    圖 = Image.new("RGBA", (尺寸, 尺寸), (0, 0, 0, 0))
    畫筆 = ImageDraw.Draw(圖)

    # 1. 漸層底圖（套用圓角遮罩）
    漸層 = Image.new("RGBA", (尺寸, 尺寸), (0, 0, 0, 0))
    像素 = 漸層.load()
    for y in range(尺寸):
        for x in range(尺寸):
            t = (x + y) / (2.0 * 尺寸)
            r = int(15 * (1 - t) + 14 * t)
            g = int(23 * (1 - t) + 165 * t)
            b = int(42 * (1 - t) + 233 * t)
            像素[x, y] = (r, g, b, 255)

    遮罩 = Image.new("L", (尺寸, 尺寸), 0)
    遮罩筆 = ImageDraw.Draw(遮罩)
    邊距 = int(尺寸 * 0.05)
    圓角 = int(尺寸 * 0.21)
    遮罩筆.rounded_rectangle([邊距, 邊距, 尺寸 - 邊距, 尺寸 - 邊距], radius=圓角, fill=255)
    圖.paste(漸層, (0, 0), 遮罩)

    # 2. 外框微光
    內距 = int(尺寸 * 0.075)
    畫筆.rounded_rectangle(
        [內距, 內距, 尺寸 - 內距, 尺寸 - 內距],
        radius=int(尺寸 * 0.185),
        outline=(56, 189, 248, 120),
        width=max(4, 尺寸 // 64),
    )

    # 3. 幾何白色 K 主柱
    s = 尺寸 / 512.0
    畫筆.rounded_rectangle(
        [int(134 * s), int(124 * s), int(194 * s), int(388 * s)],
        radius=int(20 * s),
        fill=(255, 255, 255, 255),
    )

    # 4. 幾何亮藍白 K 雙翼
    上翼 = [
        (int(196 * s), int(252 * s)),
        (int(322 * s), int(124 * s)),
        (int(388 * s), int(124 * s)),
        (int(258 * s), int(256 * s)),
    ]
    下翼 = [
        (int(254 * s), int(248 * s)),
        (int(390 * s), int(388 * s)),
        (int(322 * s), int(388 * s)),
        (int(196 * s), int(260 * s)),
    ]
    畫筆.polygon(上翼, fill=(224, 242, 254, 255))
    畫筆.polygon(下翼, fill=(125, 211, 252, 255))

    # 5. 右上角翡翠綠遠端連線狀態燈點
    cx, cy = int(384 * s), int(146 * s)
    r1, r2 = int(26 * s), int(11 * s)
    畫筆.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=(52, 211, 153, 255))
    畫筆.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(255, 255, 255, 255))

    return 圖


def 主程式():
    (OUT_DIR / "icon.svg").write_text(SVG_CONTENT, encoding="utf-8")
    主圖 = 繪製高解析主圖(1024)

    主圖.resize((512, 512), Image.Resampling.LANCZOS).save(OUT_DIR / "icon.png")
    主圖.resize((256, 256), Image.Resampling.LANCZOS).save(OUT_DIR / "128x128@2x.png")
    主圖.resize((128, 128), Image.Resampling.LANCZOS).save(OUT_DIR / "128x128.png")
    主圖.resize((64, 64), Image.Resampling.LANCZOS).save(OUT_DIR / "64x64.png")
    主圖.resize((32, 32), Image.Resampling.LANCZOS).save(OUT_DIR / "32x32.png")

    主圖.save(
        OUT_DIR / "icon.ico",
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print("KentDesk 專屬圖示組已全部生成完畢：", OUT_DIR)


if __name__ == "__main__":
    主程式()
