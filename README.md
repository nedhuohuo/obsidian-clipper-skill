# Obsidian Clipper（中文说明）

把网页文章“收藏/收录”进 Obsidian：自动生成干净的 Markdown，并附带来源 URL、日期、标签，以及**默认生成摘要**。

## 使用方式（对话触发）

对我说：
- `收藏 https://...`
- `收藏 https://... #tag1 #tag2`
- `收藏 https://... 标题: xxx 备注: xxx`

默认行为：只要你说“收藏/收录/保存到 Obsidian”，我会在写入 Obsidian 前**先生成内容摘要**（除非你明确说“只收藏不总结”）。

## 需要的配置

- `OBSIDIAN_VAULT`：Obsidian Vault 的绝对路径
- 保存目录默认：`Clippings`

示例：

```bash
export OBSIDIAN_VAULT="/ABS/PATH/TO/YourVault"
```

## 落盘脚本

脚本：`scripts/clip_url.py`

它负责：
- 生成安全文件名
- 创建目录
- 把你提供的摘要内容写成 markdown 文件

示例：

```bash
python3 skills/obsidian-clipper/scripts/clip_url.py \
  --url "https://example.com" \
  --tags "tag1,tag2" \
  --summary-file "/tmp/summary.md"
```

## 抓取失败怎么办

有些站点会反爬/要求登录/动态渲染。

默认抓取策略：
- 优先：OpenClaw 内置抓取（如 web_fetch）
- 回退：`curl` 抓 HTML → 提取可读正文
- 仍失败：提示你复制正文/发截图/提供镜像链接

### X（x.com / twitter.com）特殊说明
X 的正文通常是动态加载的，单纯抓 HTML 经常拿不到推文文本。

obsidian-clipper 已加入一个可选的 **Playwright（有头/无头）抓取助手**：
- 脚本：`scripts/fetch_x_playwright.py`
- 依赖（你自行安装）：
  - `pip install playwright`
  - `playwright install chromium`

更多排障笔记见：`references/extraction-notes.md`
