# PPT 项目

用 Markdown + Marp 维护幻灯片，GitHub 负责版本管理和分享。

## 文件说明

- `slides.md`：幻灯片源文件。用 `---` 分隔每一页。
- `README.md`：项目说明。
- `.gitignore`：忽略生成的导出文件。

## 本地预览与导出

先安装 Node.js 18 或更高版本，然后在本目录执行：

```bash
npx @marp-team/marp-cli@latest slides.md -o slides.html
npx @marp-team/marp-cli@latest slides.md --pdf -o slides.pdf
npx @marp-team/marp-cli@latest slides.md --pptx -o slides.pptx
```

导出 PDF、PPTX 需要本机已安装 Chrome、Edge 或 Firefox。

VS Code 用户也可以安装 “Marp for VS Code” 插件，边写边预览。

## 版本管理流程

```bash
git add .
git commit -m "描述这次改动"
git push
```

每次提交都会保存一版，需要回退时可以用 `git log --oneline` 找到对应提交。

## 注意

Marp 导出的 PPTX 每页是图片，文字在 PowerPoint 中不可编辑。如果需要可编辑的 `.pptx`，请单独生成。
