# 多段口播分镜（画布设 **8 秒** · 2 镜头）

## 第 1 段视频生成（画布设 **8 秒** · 2 镜头）

**推荐连接的节点**
- 第 1 槽：首帧 1
- **禁连项**：严禁连入旧音轨。

**视频prompt**
```text
GLOBAL STYLE
One 8.00-second photorealistic vertical 9:16 cinema reel, zero subtitles or watermarks.

SCENE
Two separate dialogue beats across two shots: a calm handover followed by an overly rushed impatient burst.

CHARACTERS
Lead (Shot 1-2): Matches Image 1 cleanly, shifting from casual handover to flustered impatience.

LOCATION
Street corner outside arcade.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Shot 1 runs 0.0-3.8s, Shot 2 runs 3.8-8.0s.
- ZERO EARLY-SPEECH & MULTI-WINDOW LOCK: Shot 1 stays silent 0.00-0.55s (lips sealed), speaks "先拿走这一桶吧" (0.60-2.00s). Shot 2 stays silent 3.80-4.45s, speaks "行行行今天翻倍，这一整桶先拿去玩，别催了。" (4.50-6.00s).

FIRST FRAME AND BLOCKING
Opens identically on Image 1.

Shot 1 (0.0-3.8s): 0.00s to 0.55s Lead lifts bucket (lips tightly sealed, zero speech). 0.60s to 2.00s Lead glances toward friend and says "先拿走这一桶吧" cleanly, holds until 3.80s.
Shot 2 (3.8-8.0s): 3.80s to 4.45s Lead steps forward silently. 4.50s to 6.00s Lead rushes "行行行今天翻倍，这一整桶先拿去玩，别催了。", holds through 8.00s.

OPTICS / CAMERA
28mm prime at T4.0, steady dolly track.

LIGHTING
Natural dusk street fill.

AUDIO
0.00s-0.55s bucket handle clink; 0.60s-2.00s Lead's casual everyday voice in natural outdoor acoustics ("先拿走这一桶吧" 0.60-2.00s); 3.80s-4.45s footsteps; 4.50s-6.00s Lead's flustered uneven cadence with zero commercial-announcer polish ("行行行今天翻倍，这一整桶先拿去玩，别催了。" 4.50-6.00s). Strictly dry natural ambient foley only.
```
