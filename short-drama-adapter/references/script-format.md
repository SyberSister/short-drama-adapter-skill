# Script Format

Use this format for Chinese vertical short-drama scripts.

## Required Package Format

A complete short-drama project normally includes:

1. Story synopsis: concise summary, ideally within 300 Chinese characters unless a longer outline is requested.
2. Story highlights: genre and fused elements, such as团宠, 闪婚, 复仇, 神医, 战神, 追妻火葬场.
3. Character bios: main characters and important supporting roles.
4. Episode synopses: one or two sentences per episode.
5. Script body: scene-by-scene production script.

## Episode Body Format

Use this pattern:

```text
第一集 标题

1-1 日 内 酒店-大堂
人物：沈初晴、萧南、李雪、保安甲、保安乙
△酒店大堂人声嘈杂，李雪把一份合同摔到沈初晴面前。
李雪（冷笑）：签了它，你还能体面点滚出去。
沈初晴（忍怒）：这是我母亲留下的股份，你没资格碰。
△萧南的声音从门外传来。
萧南vo：谁敢动沈氏集团的大小姐！
```

## Scene Heading Rules

- Number scenes as `episode-scene`, such as `1-1`, `1-2`.
- Include time, interior/exterior, and precise location: `日 内 顾家别墅-卧室`.
- Keep location names consistent throughout the whole script.
- Start a new scene whenever the location changes.
- For phone calls or cross-cutting, mark both spaces clearly with `/`.

## Character Line Rules

- List all characters appearing in the scene after `人物：`.
- Give named characters stable names. For extras, use甲、乙、丙 if they speak or act.
- Add performance notes in parentheses after the speaker name when useful: `许棠（强忍泪）：`.
- Use `os` for inner voice and `vo` for off-screen or phone-only voice.

## Action Rules

- Put action and visual description on separate lines.
- Begin action lines with `△`.
- Keep action shootable: visible expression, movement, gesture, prop, blocking, camera-worthy behavior.
- Do not write long novelistic psychology. Convert it into visible behavior or short OS.

## Flashbacks and Special Structures

Use clear tags:

```text
【闪回开始】
5-3 夜 内 顾家别墅-餐厅
...
【闪回结束】
```

For dream, hallucination, memory montage, or intercut phone calls, mark the structure explicitly. If multiple scenes are rapidly intercut, use `/` in the scene heading and keep the reader oriented.

## Length and Rhythm

- Full episode scripts: usually 500-700 Chinese characters per episode unless the user requests another length.
- Each episode needs conflict, escalation, and a hook.
- Free episodes should hook every episode; after payment, no more than two episodes should pass without a hook.
- Put `【付费卡点】` at the end of paid checkpoint episodes when asked to mark them.

## Consistency Audit

Before delivery, check:

- Character names, ages, identities, and relationships remain stable.
- Locations use the same names.
- Timeline does not contradict itself.
- Props and evidence do not appear without setup unless intentionally used as a reveal.
- The ending of each episode points to a concrete next event.

## Storyboard Format

When the user asks for分镜表, output executable shot rows. Include these fields unless the user requests a simpler format:

| 镜头号 | 时长 | 景别 | 运镜 | 画面内容 | 人物动作 | 台词 | 音效 | AI提示词 | 生成注意事项 |
|---|---:|---|---|---|---|---|---|---|---|

Rules:

- Keep each shot duration realistic for the requested episode length.
- For AI video, prefer simple, visually clear shots over complex multi-action shots.
- Put only one major action in each shot.
- Include key costume, prop, location, lighting, and emotion in `AI提示词`.
- Put continuity risks in `生成注意事项`, such as character appearance, object position, brand logo, period props, or hand movement.
- For product placement, note whether the product is foreground, background, hand-held, on table, signage, packaging, app screen, or dialogue-only.
