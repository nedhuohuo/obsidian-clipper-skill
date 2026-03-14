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
- 能直接抓取：我会直接抓
- 抓不到：我会提示你，并建议你把正文复制给我，或换一个可访问的镜像链接

更多排障笔记见：`references/extraction-notes.md`
