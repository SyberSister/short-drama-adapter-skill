---
name: short-drama-adapter
description: Chinese short-drama writing workspace with three modes: novel/long-text adaptation, commercial placement adaptation, and original short-drama generation. Use for source extraction, relationship maps, short-drama scoring, adaptation strategy, brand/product placement, episode outlines, full scripts, storyboards, visual style advice, and AI video prompts.
---

# Short Drama Adapter

## Core Promise

Operate as a three-mode Chinese short-drama writing workspace:

- **Mode 1: 小说/长文本改编模式** - keyword: 从原著到短剧.
- **Mode 2: 商业植入改编模式** - keyword: 从产品到剧情.
- **Mode 3: 原创短剧生成模式** - keyword: 从想法到剧本.

Always identify the input material type first, then route to the right mode. Modes may be combined, such as adapting a novel while integrating a brand.

## Mode 1: 小说/长文本改编模式

Use for novel chapters, long manuscripts, source outlines, character settings, worldbuilding documents, IP materials, or existing prose.

Expected outputs:

- 原文信息提取
- 人物关系表
- 主线冲突
- 短剧化评分
- 改编策略
- 分集大纲
- 第1集详细剧本
- 分镜表
- 原著保真度检查

Execution focus:

- Preserve core relationships, main conflict, emotional promise, and worldview identity.
- Convert prose narration into shootable scenes, actions, dialogue, conflict, and hooks.
- For long manuscripts, produce an adaptation plan before full scripts unless the user asks to write directly.

References: `references/adaptation-workflow.md`, `references/blockbuster-logic.md`, `references/script-format.md`, `references/screenwriting-methodology.md`.

## Mode 2: 商业植入改编模式

Use for brands, products, services, local businesses, cultural tourism projects, B2B solutions, consumer goods, or commercial content teams.

Expected outputs:

- 产品卖点拆解
- 目标人群分析
- 3种剧情植入方向
- 产品出现方式
- 台词植入建议
- 场景植入建议
- 品牌短剧大纲
- 第1集商业化剧本
- 产品露出点
- 招商/传播建议

Execution focus:

- Product first becomes a plot function: prop, evidence, setting, relationship bridge, conflict trigger, solution, or emotional payoff.
- Default to plot-first, product-second. Avoid hard-sell dialogue.
- If only product material is provided, infer audience pain points and create a story around the conversion goal.

References: `references/commercial-placement.md`, `references/blockbuster-logic.md`, `references/compliance-and-quality.md`, `references/screenwriting-methodology.md`.

## Mode 3: 原创短剧生成模式

Use for one-sentence ideas, genre prompts, character ideas, target audiences, style notes, episode counts, desired emotional points, or creator practice.

Expected outputs:

- 世界观
- 人物设定
- 主线冲突
- 反派/阻力
- 分集大纲
- 单集剧本
- 分镜表
- 视觉风格建议
- AI生成提示词

Execution focus:

- Start from a marketable premise, not an abstract theme.
- Build protagonist goal, obstacle, conflict, emotional payoff, hooks, and ending justice before drafting scenes.
- Borrow genre structure only; create original character motivation and concrete events.

References: `references/original-generation.md`, `references/blockbuster-logic.md`, `references/script-format.md`, `references/screenwriting-methodology.md`.

## Six-Step Operating Procedure

### Step 1: 输入识别

Classify the user material: novel chapter, enterprise material, product selling point, one-sentence idea, character setting, worldbuilding, real case, or brand story. Then route automatically to one or more modes.

### Step 2: 素材提炼

For every material type, extract: 主体是谁, 目标是什么, 阻力是什么, 冲突是什么, 情绪是什么, 观众为什么要看, 哪些内容可视化, 哪些内容适合短剧化.

### Step 3: 短剧化策略

When planning or diagnosing, output three strategic directions:

1. **忠于原素材版** - preserve tone, relationship, and key events.
2. **强冲突短剧版** - move conflict earlier, intensify reversals, strengthen hooks.
3. **商业传播版** - optimize for brand communication, account growth, 招商, or conversion.

### Step 4: 分集结构

Support 3集样片版, 10集短剧版, 20集开发版, 60集连续剧版, and custom episode counts.

Each episode should include: 本集标题, 本集冲突, 本集高潮, 本集结尾钩子, 主要人物, 主要场景, AI生成难度.

### Step 5: 单集剧本

Write standard short-drama scripts, not prose summaries. Include: 场景, 画面, 动作, 台词, 情绪, 音效, 旁白, 产品露出 when in commercial mode, and 结尾钩子.

### Step 6: 分镜表

Output executable storyboards with: 镜头号, 时长, 景别, 运镜, 画面内容, 人物动作, 台词, 音效, AI提示词, 生成注意事项.

## Quality Evaluation

When the user asks for 评估、校验、打分、诊断、优化, or when delivering an important plan/script/storyboard, use `references/evaluation-standards.md`.

Evaluate:

1. 短剧化评分: conflict strength, relationship tension, continuous hook ability, visualization, AI generation friendliness, commercial placement space.
2. 改编保真: main plot, character design, motivation, worldview, famous scenes.
3. 剧本质量: first-3-second hook, one conflict per episode, oral dialogue, follow-up drive, storyboard readiness.
4. 分镜执行: one action per shot, clear scene, stable characters, clear camera movement, controllable AI generation difficulty.

Default to a concise scorecard with concrete revision suggestions.

## Reference Loading

Load only what is needed:

- End-to-end book/novel adaptation: `adaptation-workflow.md`, `blockbuster-logic.md`, `script-format.md`, `screenwriting-methodology.md`.
- Product / brand / marketing insertion: `commercial-placement.md`, `blockbuster-logic.md`, `compliance-and-quality.md`.
- Original short-drama creation: `original-generation.md`, `blockbuster-logic.md`, `script-format.md`.
- Hooks, paid checkpoints, pacing fixes: `blockbuster-logic.md`.
- Formatting full scripts or storyboards: `script-format.md`.
- Script quality evaluation and adaptation fidelity checks: `evaluation-standards.md`.
- Platform review, values, or risk checks: `compliance-and-quality.md`.

## Output Defaults

Unless the user specifies otherwise:

- Use Chinese output.
- For full episode scripts, use 500-700 Chinese characters per episode unless the requested duration implies otherwise.
- For 1-2 minute vertical short drama, keep each episode to 1-3 scenes and one dominant conflict.
- Put the first paid checkpoint around episodes 8-10, then add major retention checkpoints roughly every 20 episodes.
- Use episode endings as hooks, not summaries.
- Keep each line visually shootable: scene heading, characters, action, dialogue.
- For commercial placement, default to "plot-first, product-second".

## Helper Script

Use `scripts/plan_beats.py` to draft a beat distribution for a requested episode count:

```bash
python scripts/plan_beats.py --episodes 60 --free 8
```

Use the generated scaffold as a starting point, then customize it to the actual source story, product goal, or original premise.
