---
name: vidframe
description: >-
  Use for 摄影脚本、分镜设计、品牌 TVC、Fashion Film、AI 剧情短剧、连载、产品展示、企业与校园宣传、角色一致性、分镜局改 or when mining viral "梗百科"/"梗指南"/"迷因百科" memes into AI short-film
  storyboards, writing or fixing cringe Chinese dialogue ("台词尴尬"/"对白重写"),
  authoring or debugging Seedance 2.5 / I2V cinema prompts, designing video
  covers (16:9, 4:3, 3:4), preparing Midjourney (MJ) stills, references or
  first frames for these workflows, creating 9:16 Semir (森马) porcelain-mannequin
  apparel showcases, producing Joyous Camp ("娃娃集合营" / "Bingo哥") 9:16
  commercial shorts, or fixing NPC warping, clipping, weak motion, lip-sync
  desync, 9:16 black bars, or AI text garbling. Also trigger on "Vidframe",
  "热梗盘点", "白瓷人模", "娃娃集合营", "Bingo哥", "首帧静态prompt",
  "封面静态prompt", "视频prompt", "台词定稿", or "补镜".
---

# Vidframe

面向专业团队，默认中文沟通，生成指令用自然英文，台词保留原语言。直接交付当前需要的结果。把本文件所在绝对目录记作 SKILL_DIR，命令不依赖工作目录，Windows 可用 py -3。

## 先判断交付边界

从本轮动词、已有资产与上下文同时判断范围、内容类型、阶段、模型、品牌和交付物。可叠加，例如连载 IP 喜剧只补一镜。无需用户选模式。沿用最新确认文件的相关段落，不重读未变资料、不扫历史目录。只有缺口实质影响结果且无法推断才问。以下内部自检按任务复杂度启用：简单任务跳过重流程，不向用户展示冗长检查表，不增加无必要确认。

- Explore 构思、拆解、讨论可行性或套路。针对问题指出具体段落、观众预期及可改变的选择。停在分析或选题，不自动写分镜。
- Quick 一图、一镜、运镜、单句。直接给一版，可用下文完成就不打开其他文件。跳过锁定表、发散和生产流程；仅做必要的时间态与空间方向速核。
- Production 完整项目先在内部核对时长画幅、客户必留信息及载体、关键节拍、角色场地和目标模型。按需从创意、剧本、对白、分镜、静帧、视频到质检，已有定稿直接接续，只做指定阶段。复杂多镜内部启用：镜头五段时间状态（首帧严格锁 `t=0.00s`）、三维空间与重力朝向核验、三层时长预算（`AI Generation / Usable Action / Final Editorial`）、视觉信息优先级（`P0–P4`）与跨镜末态追踪。
- Revision 以确认稿为底，只输出变化处。任何镜头修改先做双向影响扫描：向前核对铺垫与事件起因，向后追踪受影响状态（位置、朝向、服装、道具持有/消耗、对手存续、环境、速度、情绪、光影、尾帧构图）直到被下一事件覆盖。按镜号同步脚本、分镜表、资产引用、首尾帧、视频与生成节点依赖；严禁无理由重写未受影响镜头。支持遮罩时保护未改区域、解剖、光位和空间。
- Diagnosis 先比对成片、参考图、真实首帧、原指令和参数。必要时运行 `python "${SKILL_DIR}/scripts/inspect_video.py" clip.mp4 --out scratch --preset lips`，按 --help 调 crop、fps 或 noise-db。看总览与局部连续帧，听 audio.mp3，对照 audio_timeline.txt。记录可见口型起点与实际语音起点，非静音可能是环境声。区分观察和假设，无素材不声称看过。每次只修一个具体失败因素，按同一时间点复核。

## 冲突处理

1. 硬约束优先。遵守最新明确修改、有效客户要求、商业事实、定稿台词及说话人、身份、商品结构、约定空间、规格和已核实的技术限制。冲突无法同时满足时指出具体取舍。不可为塞进时长删必说信息或机械压缩全部动作。价格、活动先核本期适用范围，历史值不能补作现价。
2. 情境默认值与分层风格可换。按项目类型与叙事目的选写实电影、广告、纪实、时装、静态情绪、喜剧、动画或 CGI 混合风格，分别控制环境写实度、角色造型、比例、材质、光影融合与运动物理。写实环境不得覆盖风格化角色特征。ARRI、胶片颗粒、T4、高速运镜、环绕、广角畸变或荷兰角均非默认审美。
3. 导演手法自由选用。以下资料中旧阶段编号、创作模板和示例仅在选用该方案时作参考。三案、五锚点、三细节、节奏梯度、色彩脚本、三层调度、沉默和反转均无配额。允许空镜、独处、固定长停顿、静背景、负空间、克制或刻意僵硬、主观视角、移焦、非对称、暂时遮脸、局部特写、跳剪、有动机的重复构图/母题和越轴。尊重人数，不因时长添加群众、动物或道具。

## 从创意稿到摄影脚本

设计或重构分镜时，保留创意、必要事件和已确认约束。确认故事不等于锁定分镜。草稿的景别、镜数、切点和顺序可重新设计。已批分镜、指定逐镜补参数、局改和单纯精简原稿按授权范围执行。

先决定观众从哪里看、何时看懂什么，再安排人物走位、画内外信息和切点，最后选镜头参数。对照原稿，若去掉参数只剩逐句复述，重新检查哪些动作可合拍、略去或留给声音。保留有意重复和长镜头，勿为求变化轮换景别。简化摄影脚本只精简交付，保留可执行的画面与时间。

## 按需读取 references/ 下对应段落

- 硬广优先商品证据、利益点和行动。剧情软广让商品影响人物选择。产品展示看真实结构、尺度和接触。企业与校园片用真实人物行动贯穿空间。品牌 TVC、时装片、剧情、连载、悬疑、喜剧、跨镜状态追踪、三层时长预算及视觉开发用 [creative-direction](references/creative-direction.md)（构思阶段先看 [摄影构思](references/creative-direction.md#摄影构思)）。
- 热梗溯源或移植用 [viral-meme-pipeline](references/viral-meme-pipeline.md)，止于所需阶段。封面用 [thumbnail-director](references/thumbnail-director.md) 检查移动端识别。仅明确白瓷人模展示需求时用 [apparel-mannequin-showcase](references/apparel-mannequin-showcase.md) 的男女装分轨及专用交付（品牌名本身不触发白瓷人模流程）。娃娃集合营或 Bingo 哥只取 [joyous-camp-preset](references/joyous-camp-preset.md) 相关资产与适用条款。
- 新写时先看对方刚说了什么、两人什么关系，让人物自然接话，保留有用的重复和长句。勿套用示例台词或统一冷幽默。新写或审稿按需取 [dialogue-director](references/dialogue-director.md)。定稿直接逐字执行，用 [lipsync-and-timing](references/lipsync-and-timing.md) 处理发声、表演和后期。单句改写只改该句。
- 按观众需要看见什么选择景别、高度、透视、焦点、光线和调度。全片镜头差异化判断与复杂运镜的术语→可执行视觉参数转换查 [camera-language](references/camera-language.md)（严禁仅凭设备/导演/影视 MV 名称传达复杂运镜）。
- 镜头五段时间状态管理、三维空间与重力/朝向核验、混合风格与非标准角色比例保护、视觉信息优先级（`P0–P4`）与道具/遮挡查 [still-vs-video-rules](references/still-vs-video-rules.md)。
- 静帧严格只写 `t=0.00s` 初始状态（禁将未发生动作、碰撞、破坏、道具触发、换装或完整故事板直接写入首帧）。人物图在可复制段前写是否需参考、文件或建议视角、锁定项和禁带项；按镜头选最匹配参考视角，勿整张硬塞不匹配多视图拼图。首尾帧分别控制起止，仅接必要素材并核输出画幅。MJ 专用语法查 [midjourney-stills](references/midjourney-stills.md)，参数不进视频。

## 交付与验证

Compact 用一段或少量分段交付单图、简单镜头或局改。已有首帧的 I2V 先写变化、动作顺序、接触面、停止位置和必要身份保护。Standard 常规分镜按需选区块，无空栏。Extended 复杂画布、多角色、严格交付按 [prompt-spec](references/prompt-spec.md) 九段式。保留旧稿格式。避免同义否定堆叠，仅针对观察到的故障追加保护。精确图文可交后期。

文件交付运行 `python "${SKILL_DIR}/scripts/lint_prompt_doc.py" doc.md --mode standard`，按交付换 compact、extended、cover、apparel 或 legacy。修 ERROR，审核 WARN，FORMAT 仅排版，严格验收用 --strict。另核对创意、真实附件与连续性。聊天短答无需建文件或展示检查表。

## Maintainer Sync

When modifying this skill inside its maintainer repository (`origin` pointing to `gravityodyssey/Vidframe.git`), always run `python -m unittest discover -s "${SKILL_DIR}/tests" -v`, commit the changes cleanly, and run `git push origin main` to sync to GitHub.
