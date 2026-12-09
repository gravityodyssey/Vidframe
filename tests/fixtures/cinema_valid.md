# 测试项目（全片 6 秒 电影写实）

> **规格总览**：9:16 竖屏 | 成片 6s | Seedance 2.5

### 角色声纹与对白定稿

| 镜头/段 | 说话人 | 声纹与 Vocal Profile | 定稿台词（Phase 2 原样引用） | 表演动机（Motivated Delivery） | 商业信息落位 |
| --- | --- | --- | --- | --- | --- |
| Shot 1 | 店员 | 日常自然（懒散随口报价，不用反问和广告腔） | `"五十九块九，够你抓到我下班。"` | 推完币桶抬眼看顾客半秒随口报价，停顿 `0.30s` 补完后半句 | 价格口播 + 后期净字 `1100币` |

## 镜头 1 首帧｜柜台定场（9:16 · 新生成）

**推荐连接的节点**
- 第 1 槽：角色设定图（锁定面容与深灰工装质感）
- **禁连项**：严禁连入旧穿模参考图或带字幕视频。

**镜头内容简述**：前台定场全景，疲惫店员单手扶在铜币桶后站位清晰，远景两名顾客站在哑光灰地砖上。

**首帧静态prompt**
```text
Vertical 9:16 photorealistic cinema still shot on ARRI Alexa Mini LF with 24mm lens, wide establishing frame keeping natural human body proportions inside the optical safe zone (x 20%-80%), two patrons standing firmly on dry satin-matte grey terrazzo tiles, tired arcade clerk behind counter resting one hand behind a heavy brass coin bucket, clean neutral daylight fill, strictly zero subtitles, zero on-screen text, and zero watermarks.
```

---

# 第一段｜随口报价（画布设 **6 秒** · 2 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- 第 2 槽（Shot 2 参考图）：柜台特写参考图
- **禁连项**：严禁连入无关角色三件套或旧音轨视频。

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic vertical 9:16 live-action cinema reel, 24 fps, shot on ARRI Alexa Mini LF with 28mm prime lens, crisp dry satin-matte surfaces, zero subtitles or watermarks.

SCENE
Arcade clerk slides a heavy brass coin bucket across the counter and casually quotes the price before a hard cut to a silent reaction beat.

CHARACTERS
Clerk (Shot 1-2): Exact match to Image 1, tired everyday expression, matte charcoal work jacket, unhurried conversational voiceprint, hands remaining strictly on his side of the glass partition.

LOCATION
Arcade redemption counter, dry grey terrazzo floor, glass divider separating customer aisle and counter interior.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0-5.20s) and Image 2 strictly to Shot 2 (5.20-6.0s) with one clean hard cut at 5.20s.
- T4.0 SUBJECT FOCUS LOCK: Keep crisp focus locked on the Clerk's eyes and lips at T4.0, strictly zero rack focus.
- ZERO EARLY-SPEECH & EXACT 2.00S-4.55S FULL-LINE LIP-SYNC LOCK: From 0.00s through 1.95s, enforce strictly ZERO voice, ZERO speech, and ZERO dialogue while Clerk's lips remain cleanly sealed shut during the coin push. ONLY starting at 2.00s does speech audio begin in natural, frame-accurate lip synchronization: "五十九块九，" (2.00-2.80s), brief 0.30s silent pause (2.80-3.10s), and "够你抓到我下班。" (3.10-4.55s). From 4.55s through 6.00s, silent hold with lips closed.

FIRST FRAME AND BLOCKING
Opens identically on Image 1 with the Clerk's hand resting behind the brass coin bucket.

Shot 1 (0.0-5.20s): 0.00s to 1.95s Clerk slides the brass bucket smoothly toward the glass window (lips tightly sealed, zero speech). 2.00s to 2.80s Clerk glances up briefly with unhurried everyday indifference and says "五十九块九，", holds a natural 0.30s gaze beat (2.80-3.10s), then drops his eyes back to the counter while delivering "够你抓到我下班。" (3.10-4.55s), holding cleanly with lips closed through 5.20s.
Shot 2 (5.20-6.0s): Cut to tight patron reaction hold staring down at the overflowing coin bucket with lips cleanly closed through 6.00s.

OPTICS / CAMERA
28mm prime at T4.0, chest-height tripod mount, subtle push-in from 0.00s to 1.95s, locked still through speech.

LIGHTING
Clean overhead diffused daylight mixed with warm counter tungsten fill, natural skin texture without specular glare.

AUDIO
0.00s-1.95s crisp metallic bucket slide across stone counter—with strictly ZERO speech or voice before 2.00s—then Clerk's unpolished everyday conversational tone in natural room acoustics starting precisely at 2.00s ("五十九块九，" 2.00-2.80s, brief 0.30s pause, "够你抓到我下班。" 3.10-4.55s), casual unhurried delivery with strictly zero commercial-announcer cadence, followed by quiet arcade ambient tone from 4.55s to 6.00s. Strictly dry natural ambient foley only.
```

> **【后期叠加：优惠角标 · `2.00–5.20 秒`】**
> 在成片 `00:02.00–00:05.20` 由剪辑软件在右上留白处无损叠加极简净字 `59.9 · 1100币`，避免角色嘴念促销海报且 100% 规避模型生出乱码文字。
