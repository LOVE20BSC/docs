#!/usr/bin/env python3
"""生成协议文档站的分享卡 og.png（1200x630）。

文字只有两行：LOVE20 / 去中心化社群铸币协议。改文案或字号后重跑本脚本即可：

    python3 _tools/og-image.py

依赖 Pillow 与 numpy（`pip install pillow numpy`）。字体取自 macOS 系统目录；
在别的平台跑请改 FONT_LATIN / FONT_CJK。

本目录以 `_` 开头，Jekyll 不会把它发布到站点，只有产物 og.png 在仓库根目录。
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 3  # 超采样倍数，最后缩回目标尺寸以获得干净的抗锯齿

TITLE = "LOVE20"
SUBTITLE = "去中心化社群铸币协议"

FONT_LATIN = "/System/Library/Fonts/HelveticaNeue.ttc"  # index 1 = Bold
FONT_CJK = "/System/Library/Fonts/Hiragino Sans GB.ttc"  # index 2 = W6

BG = (11, 14, 17)  # #0b0e11，与文档站 --paper 一致
INK = (234, 236, 239)  # #eaecef
MUTED = (167, 176, 188)  # #a7b0bc

TITLE_SIZE = 152
SUBTITLE_SIZE = 52
TITLE_TRACKING = -3
SUBTITLE_TRACKING = 8
GAP = 40

OUT = Path(__file__).resolve().parent.parent / "og.png"


def background() -> Image.Image:
    """近黑底 + 顶部极淡冷光，加细颗粒避免社媒二次压缩出现色带。"""
    w, h = W * S, H * S
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    glow = np.exp(
        -(((xx - w * 0.5) / (w * 0.55)) ** 2 + ((yy - h * 0.12) / (h * 0.85)) ** 2)
    )
    top = np.array([19, 25, 34], dtype=np.float32)
    base = np.array(BG, dtype=np.float32)
    img = base[None, None, :] + (top - base)[None, None, :] * glow[:, :, None]
    rng = np.random.default_rng(20)
    img += rng.normal(0.0, 0.55, (h, w, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def tracked_width(text: str, font: ImageFont.FreeTypeFont, tracking: int) -> float:
    return sum(font.getlength(ch) for ch in text) + tracking * (len(text) - 1)


def draw_tracked(draw: ImageDraw.ImageDraw, xy, text, font, tracking, fill) -> None:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking


def main() -> None:
    img = background()
    draw = ImageDraw.Draw(img)

    title = ImageFont.truetype(FONT_LATIN, TITLE_SIZE * S, index=1)
    subtitle = ImageFont.truetype(FONT_CJK, SUBTITLE_SIZE * S, index=2)
    t_track, s_track = TITLE_TRACKING * S, SUBTITLE_TRACKING * S

    t_box = title.getbbox(TITLE)
    s_box = subtitle.getbbox(SUBTITLE)
    t_h, s_h = t_box[3] - t_box[1], s_box[3] - s_box[1]

    block_h = t_h + GAP * S + s_h
    top = (H * S - block_h) / 2

    draw_tracked(
        draw,
        ((W * S - tracked_width(TITLE, title, t_track)) / 2, top - t_box[1]),
        TITLE,
        title,
        t_track,
        INK,
    )
    draw_tracked(
        draw,
        (
            (W * S - tracked_width(SUBTITLE, subtitle, s_track)) / 2,
            top + t_h + GAP * S - s_box[1],
        ),
        SUBTITLE,
        subtitle,
        s_track,
        MUTED,
    )

    img.resize((W, H), Image.LANCZOS).save(OUT, "PNG", optimize=True)
    print(OUT)


if __name__ == "__main__":
    main()
