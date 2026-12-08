# 测试项目（全片 6 秒 电影写实）

> **规格总览**：9:16 竖屏 | 成片 6s | Seedance 2.5

## 镜头 1 首帧｜柜台定场（9:16 · 新生成）

**推荐连接的节点**
- 第 1 槽：角色设定图（锁定面容与西装质感）
- **禁连项**：严禁连入旧穿模参考图或带字幕视频。

**首帧静态prompt**
```text
Vertical 9:16 photorealistic cinema still shot on ARRI Alexa Mini LF with 24mm lens, wide establishing frame keeping natural human body proportions inside the optical safe zone (x 20%-80%), two patrons standing firmly on dry satin-matte grey terrazzo tiles, boss behind counter holding compact coin bucket, clean neutral daylight fill, strictly zero subtitles, zero on-screen text, and zero watermarks.
```

---

# 第一段｜硬核接单（画布设 **6 秒** · 2 镜头）

**推荐连接的节点**
- 第 1 槽（Shot 1 首帧锁死）：镜头 1 首帧
- 第 2 槽（Shot 2 参考图）：柜台特写参考图
- **禁连项**：严禁连入无关角色三件套或旧音轨视频。

**视频prompt**
```text
GLOBAL STYLE
One 6.00-second photorealistic vertical 9:16 live-action cinema reel, 24 fps, shot on ARRI Alexa Mini LF with 28mm prime lens, crisp dry satin-matte surfaces, zero subtitles or watermarks.

SCENE
Boss slides a heavy brass coin bucket across the counter and delivers the offer line cleanly before a hard cut to a silent reaction beat.

CHARACTERS
Boss (Shot 1-2): Exact match to Image 1, calm deadpan expression, dark wool suit, hands remaining strictly on his side of the glass partition.

LOCATION
Arcade redemption counter, dry grey terrazzo floor, glass divider separating customer aisle and counter interior.

LOCKS
- EXACT IMAGE-TO-SHOT ASSIGNMENT LOCK: Assign Image 1 strictly to Shot 1 (0.0-5.35s) and Image 2 strictly to Shot 2 (5.35-6.0s) with one clean hard cut at 5.35s.
- T4.0 SUBJECT FOCUS LOCK: Keep crisp focus locked on the Boss's eyes and lips at T4.0, strictly zero rack focus.
- ZERO EARLY-SPEECH & EXACT 2.00S-5.35S FULL-LINE LIP-SYNC LOCK: From 0.00s through 1.95s, enforce strictly ZERO voice, ZERO speech, and ZERO dialogue while Boss's lips remain cleanly sealed shut during the coin push. ONLY starting at 2.00s does speech audio begin in frame-accurate lip synchronization: "还怪手气差？" (2.00-2.75s), "59.9元，1100个游戏币——" (2.75-4.35s), "有本事全抓空。" (4.35-5.35s). From 5.35s through 6.00s, silent reaction hold.

FIRST FRAME AND BLOCKING
Opens identically on Image 1 with the Boss's hand resting behind the brass coin bucket.

Shot 1 (0.0-5.35s): 0.00s to 1.95s Boss slides the brass bucket smoothly toward the glass window (lips tightly sealed, zero speech). 2.00s to 5.35s Boss looks straight into lens and articulates "还怪手气差？" (2.00-2.75s), "59.9元，1100个游戏币——" (2.75-4.35s), "有本事全抓空。" (4.35-5.35s).
Shot 2 (5.35-6.0s): Cut to tight reaction hold with lips cleanly closed through 6.00s.

OPTICS / CAMERA
28mm prime at T4.0, chest-height tripod mount, subtle push-in from 0.00s to 1.95s, locked still through speech.

LIGHTING
Clean overhead diffused daylight mixed with warm counter tungsten fill, natural skin texture without specular glare.

AUDIO
0.00s-1.95s crisp metallic bucket slide across stone counter—with strictly ZERO speech or voice before 2.00s—then Boss's dry voice starting precisely at 2.00s ("还怪手气差？" 2.00-2.75s, "59.9元，1100个游戏币——" 2.75-4.35s, "有本事全抓空。" 4.35-5.35s), followed by quiet room tone from 5.35s to 6.00s. Strictly dry natural ambient foley only.
```
