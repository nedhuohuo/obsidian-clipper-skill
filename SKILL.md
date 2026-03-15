---
name: obsidian-clipper
description: Save (clip) web articles into an Obsidian vault as clean Markdown with source URL, date, optional tags, and an AI-written summary. Use when the user sends a URL and indicates a 收藏/收录/保存到 Obsidian intent.
---

# Obsidian Clipper（文章收藏）

## 你需要用户提供/确认的配置

- Obsidian vault 路径（本机文件夹路径）
  - 推荐用环境变量：`OBSIDIAN_VAULT=/path/to/Vault`
- 保存子目录（默认：`Clippings`）

> 如果 vault 路径不明确：先问用户要 vault 的绝对路径，避免写错位置。

## 何时触发（意图识别规则）

把“纯发一个 URL”当作**不确定**，优先追问一次。

> 默认规则（已启用）：用户说“收藏/收录/保存到 Obsidian”时，**收藏=会生成摘要**；只有当用户明确要求“只收藏不总结/不要摘要”时才跳过摘要。

当满足以下任一条件时，视为**收藏意图**（默认会生成摘要；除非用户明确说“只收藏不总结/不要摘要”）：

- 消息包含关键词：`收藏` / `收录` / `保存` / `剪藏` / `存到Obsidian` / `保存到Obsidian`
- 或消息以这些命令开头：
  - `收藏 <url>`
  - `收录 <url>`
  - `保存到ob <url>`

## 你要怎么让你知道是收藏意图（给用户的话术）

让用户用下面任一格式发你即可：

- `收藏 https://...`
- `收藏 https://... #tag1 #tag2`（井号标签可选）
- `收藏 https://... 标题: xxx 备注: xxx`

如果用户只发了 URL：回复问一句——“要不要我把它收藏到 Obsidian？如果要，回我：`收藏 <url>`”。

## 工作流（你要做的事）

1) 解析用户消息，提取：URL、可选标签（`#tag`）、可选标题/备注。
2) 抓取文章正文（带回退策略）：
   - 优先使用内置抓取（如 web_fetch / requests）获取正文；
   - **若抓取被拦/失败（例如域名解析到内网/特殊用途 IP 导致 web_fetch 被阻止）**，则回退到本机命令行抓取：
     - `curl -L -sS --max-time 30 <url> -o /tmp/clip.html`
     - 再从 HTML 中提取可读正文（去 script/style、抽取主内容，必要时只做“可读文本”抽取）
   - 仍抓不到（反爬/登录/动态加载）再提示用户，并可改用 agent-browser（若已安装且用户允许）或让用户粘贴正文。
3) 生成 Markdown：
   - 顶部 YAML frontmatter：title、date、source、tags
   - 正文：AI 总结（要点/行动项/金句可选）+ 原文摘录（精简）
4) 调用脚本落盘到 Obsidian vault。

## 落盘脚本

优先用：`scripts/clip_url.py`

- 该脚本负责：生成安全文件名、创建目录、写入 markdown。
- 文章“总结内容”由你生成后传给脚本（或先写原文，后续再补总结）。

用法示例：

```bash
export OBSIDIAN_VAULT="/ABS/PATH/TO/YourVault"
python3 skills/obsidian-clipper/scripts/clip_url.py \
  --url "https://example.com" \
  --tags "tag1,tag2" \
  --summary-file "/tmp/summary.md"
```

如需更强的正文抽取/排障，读：`references/extraction-notes.md`。
