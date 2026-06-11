# Short Drama Adapter Skill

一个面向中文短剧创作的 Codex Skill，支持三种模式：

- 小说/长文本改编：从原著到短剧
- 商业植入改编：从产品到剧情
- 原创短剧生成：从想法到剧本

## 能做什么

- 原文信息提取
- 人物关系表
- 主线冲突提炼
- 短剧化评分
- 改编策略
- 分集大纲
- 单集剧本
- 分镜表
- 商业植入方案
- 剧本质量评估
- AI 视频提示词

## 仓库结构

```text
short-drama-adapter-open-source/
  README.md
  LICENSE
  .gitignore
  short-drama-adapter/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/
```

## 安装方式

把 `short-drama-adapter/` 目录复制到你的 Codex skills 目录中。

通常可以放到：

```text
~/.codex/skills/short-drama-adapter
```

Windows 示例：

```powershell
Copy-Item -Recurse .\short-drama-adapter $env:USERPROFILE\.codex\skills\short-drama-adapter
```

## 使用示例

```text
调用 short-drama-adapter，把这段小说改成80集短剧规划，并写第1集剧本。
```

```text
调用 short-drama-adapter，把这个品牌资料丝滑植入一个10集短剧。
```

```text
调用 short-drama-adapter，按短剧评分标准检查下面这个剧本。
```

## 开源版说明

这个开源版只包含：

- Skill 工作流
- 方法论
- 评分标准
- 剧本/分镜格式
- 商业植入规则
- episode beat 辅助脚本

这个开源版不包含：

- 任何小说全文
- 任何书籍全文
- 本地抽取文本
- 私有客户资料
- 未授权课程资料

## 版权与合规提醒

本 Skill 是创作流程工具，不鼓励复制、复述或分发第三方受版权保护文本。使用小说、影视作品、品牌资料或课程资料时，请确保你拥有相应改编、引用或商业使用权限。
