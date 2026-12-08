---
marp: true
theme: gaia
paginate: true
size: 16:9
---

# PPT 项目示例

## 用 Markdown 写，用 GitHub 管理

---

## 这个仓库怎么工作

- `slides.md` 是幻灯片源文件
- 每次改动都用 `git commit` 记录一版
- 用 Marp 导出 PDF、PPTX 或 HTML

---

## 导出命令

```bash
npx @marp-team/marp-cli@latest slides.md --pdf -o slides.pdf
npx @marp-team/marp-cli@latest slides.md --pptx -o slides.pptx
```

---

## 下一步

1. 把这三页改成你自己的内容
2. 本地预览，确认排版没问题
3. 提交并推送到 GitHub
