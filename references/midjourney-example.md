# 雨幕开店（全片 5 秒 电影写实）

> **规格总览**：9:16 竖屏 | 成片 5 秒 | 1 镜头 | Midjourney V9 首帧 → Seedance 2.5 单画布 5 秒 | 独立 16:9 横封面 | 无对白

## 全片 5 秒成片排布总表

| 顺序 | 成片时段 | 成片取值 | 镜头内容 | 素材来源或补镜方式 | 核心衔接与画面要点 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0–5 秒 | 0–5 秒 | 店员把热茶推给雨中的顾客 | F01 → V01 | 杯在柜台内侧，前移后停在边缘内，顾客抬眼 |

### 通用基准资产

F01 为待生成的首帧编号。以下视频接线按目标图预排，拿到成图后核对杯柄、手指、移动空间及两人视线，再将合格图接入 V01。C01 仅供横封面使用。

---

# 第一段｜柜台上的热茶（画布设 **5 秒** · 成片取 5.0s · 1 镜头）

## 镜头 1 首帧｜红杯还在店员手边（9:16 · 新生成）

**推荐连接的节点**
- 第 1 槽：纯文生图，不接图。F01 为本镜输出。
- **禁连项**：横封面、带字海报、旧视频及无关人物三视图。

**镜头内容简述**：镜头与店员胸口齐高，右侧店员手指扶着红杯，视线落向杯柄。左后方顾客看向杯子，两人之间的柜台保持空旷。

**首帧静态prompt**
```text
Vertical 9:16 live-action cinema still, ARRI Alexa Mini LF, 40mm at T4, chest-height camera looking slightly down at an oak counter. A single vermilion ceramic cup rests at x 62% y 68%, handle on the right, its base flat on dry oak, an open path of clear counter to the left. A barista in a charcoal apron at x 68% y 38% looks down at the handle, her right fingertips resting against the right wall of the cup. A customer in a navy raincoat at x 29% y 36% looks at the tea from the far side, natural proportions, distinct separate silhouettes. A loose cream receipt lies flat at the far back edge of the counter. Cool diffuse window light from frame left, warm skin fill, soft contact shadows, rain beads on the back window, zero text, zero subtitles, zero watermarks --v 9 --ar 9:16 --raw --s 75
```

## 第一段视频生成（画布设 **5 秒** · 1 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：F01 验收成图，确认杯子左侧有移动余量。
- **禁连项**：C01、上游风格图、未选候选、含字幕或旧声音的成片。

**视频prompt**
```text
GLOBAL STYLE
One 5.00-second photorealistic vertical 9:16 live-action cinema reel, 24 fps, ARRI Alexa Mini LF, zero subtitles or watermarks.

SCENE
A quiet tea handoff in a rainlit cafe, one continuous take.

CHARACTERS
Barista in a charcoal apron on the right and customer in navy on the left, matching Image 1.

LOCATION
Dry oak counter, cup at x 62% y 68%, clear wood to its left, loose receipt at the rear edge, rain on the back window.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Image 1 anchors Shot 1 from 0.00s to 5.00s.
- PHYSICAL SOLIDITY LOCK: One cup, handle right, base stays on the wood. Fingertips stay outside the ceramic.
- ZERO-GRAPHIC LOCK: Clean plate, zero overlays, subtitles or watermarks.

FIRST FRAME AND BLOCKING
Opens identically on Image 1 with the barista touching the cup and the customer watching.

Shot 1 (0.0–5.0s): 0.00s to 0.50s hold the original pose. 0.50s to 2.50s the barista slides the cup left to x 40%, keeping it well inside the counter. A small ripple crosses the tea and settles. 2.50s to 4.20s she releases the cup, the customer lifts his gaze to her and nods once as a raindrop trails down the window. 4.20s to 5.00s hold the shared look.

OPTICS / CAMERA
Static chest-height 40mm camera at T4, slight downward pitch and unchanged framing, zero rack focus.

LIGHTING
Cool window key from frame left, warm skin fill and soft contact shadows under the cup.

AUDIO
0.00s to 5.00s quiet rain against glass, 0.50s to 2.50s a soft ceramic slide across dry wood, no dialogue or music. Strictly dry natural ambient foley only.
```

> **【后期叠加：片名 · `0.80 秒`】**
> 成片 00:04.20–00:05.00 在上方留白叠加「雨幕开店」，避开视线。

---

# 附录｜独立封面 C01

## 横封面｜雨冷茶热（16:9）

**推荐连接的节点**
- 第 1 槽：不接竖版底图，纯文生图，重排左右关系。F01 仅供人工核对色彩。
- **禁连项**：直接拉伸的竖版首帧、促销角标、字幕截图、旧视频。

**封面静态prompt**
```text
Horizontal 16:9 cinematic cover, full bleed, ARRI Alexa Mini LF, 50mm at T4. One steaming vermilion cup in the foreground at x 62% y 70%, handle right, a barista's fingertips in contact with the outer wall. A rain-soaked customer in navy at x 29% y 45% looks toward the warm cup in quiet relief. Distinct separate silhouettes against a cool rain-streaked window with clear pale negative space at upper right, warm sidelight on the cup, crisp natural contrast, legible steam against dark clothing, zero text, zero watermarks, zero borders --v 9 --ar 16:9 --s 100
```
