# Design Fidelity

`design-fidelity-skill` 是一个面向前端设计稿还原的 Codex Skill。它将“看图写页面”变成可验证的工作流：读取设计信息、保持项目原有技术栈、按相同视口截图、生成视觉差异并持续修正。

## 适用场景

- 根据 Figma Frame 或 Node 实现页面和组件
- 根据 UI 截图还原 React、Vue、Taro、原生 HTML 等界面
- 修正“功能正确但视觉偏差明显”的已有页面
- 对桌面端和移动端设计稿分别进行视觉验收
- 使用截图 Diff 定位布局、字体、间距、颜色和图片裁切问题

## 项目结构

```text
design-fidelity-skill/
|-- SKILL.md
|-- README.md
|-- agents/
|   `-- openai.yaml
|-- references/
|   `-- visual-qa.md
`-- scripts/
    `-- compare_images.py
```

- `SKILL.md`：Codex 加载的核心工作流和完成条件。
- `agents/openai.yaml`：Skill 在 Codex 中显示的名称、简介和默认提示词。
- `references/visual-qa.md`：截图条件、差异排查顺序和常见问题诊断。
- `scripts/compare_images.py`：比较两张同尺寸图片并输出差异图和指标。

## 安装到 Codex

先在 PowerShell 中进入本项目根目录，再执行：

```powershell
$source = (Resolve-Path '.').Path.TrimEnd('\')
$target = (Join-Path $HOME '.codex\skills\design-fidelity-skill').TrimEnd('\')

if ($source -ieq $target) {
  Write-Output 'Skill 已位于个人 Skill 目录，无需重复复制。'
} else {
  New-Item -ItemType Directory -Force -Path $target | Out-Null
  Get-ChildItem -LiteralPath $source -Force |
    Copy-Item -Destination $target -Recurse -Force
}
```

复制后重新打开 Codex 会话，使 Skill 列表刷新。源码项目后续发生修改时，需要重新执行复制命令；源码目录与个人 Skill 目录不会自动同步。

## 调用示例

在提示词中明确调用 Skill：

```text
使用 $design-fidelity，根据这张 375x812 的设计图实现当前页面。
保持项目现有组件库，完成后启动开发服务器，在相同视口截图并至少进行一轮视觉差异修正。
```

Figma 场景：

```text
使用 $design-fidelity，实现这个 Figma Frame。
优先读取 Auto Layout、设计变量和原始素材，不要根据截图自行改版。
分别验证 1440x900 和 375x812。
```

已有页面修正：

```text
使用 $design-fidelity，对比设计图和当前页面，定位视觉偏差并直接修正。
先解决整体几何、字体和换行，再调整颜色、边框和阴影。
```

## 推荐输入

输入越完整，还原结果越稳定。建议提供：

1. Figma 链接和具体 Frame/Node，或原始分辨率 PNG。
2. 目标路由、页面或组件路径。
3. 每张设计图对应的视口尺寸。
4. 字体文件、图标、切图及可用的设计变量。
5. 需要覆盖的状态，例如默认、弹窗、加载、空状态和错误状态。
6. 明确哪些行为必须保留，哪些区域不在修改范围内。

只有单张截图时，Skill 可以还原该固定视口，但无法从图片中准确获知所有响应式规则。最好同时提供桌面端和移动端参考。

## 图片差异工具

### 依赖

差异脚本需要 Python 3 和 Pillow。先确认当前 Python 环境是否已有 Pillow：

```powershell
python -c "from PIL import Image; print('Pillow available')"
```

若缺少依赖，再安装到当前项目使用的 Python 环境：

```powershell
python -m pip install Pillow
```

### 使用

参考图和实现截图必须具有相同像素尺寸：

```powershell
python .\scripts\compare_images.py `
  .\reference.png `
  .\actual.png `
  --output .\diff.png `
  --json .\metrics.json
```

调整忽略阈值：

```powershell
python .\scripts\compare_images.py reference.png actual.png --threshold 24
```

输出内容：

- `diff.png`：使用红色标记超过阈值的差异像素。
- `changed_ratio`：发生明显变化的像素比例。
- `mean_absolute_rgb_error`：整体平均 RGB 差异。
- `rms_rgb_error`：对较大颜色差异更敏感的 RMS 指标。

像素指标只用于定位和观察收敛趋势。不同系统的字体抗锯齿可能产生细小光晕，不能只依靠“零像素差”判断结果。

## 推荐工作流

1. 确认设计来源、目标视口和页面状态。
2. 检查项目现有组件、样式、Token 和素材规则。
3. 先实现整体布局，再处理字体、素材和装饰细节。
4. 启动项目，在目标视口等待字体和图片加载完成后截图。
5. 对比参考图，优先修正整体偏移、尺寸和文字换行。
6. 重新截图并继续迭代，直到没有明显视觉偏差。
7. 最后验证响应式、交互状态、溢出及任务范围内的 lint/build。

## 工具建议

- Figma 输入：优先使用 Figma MCP 或连接器读取精确属性和素材。
- 页面验证：优先使用 Codex 浏览器、Playwright 或现有 E2E 工具。
- 图片输入：使用原图，不要先经过聊天软件压缩或二次缩放。
- 动态页面：固定测试数据，并关闭动画、时间和随机内容后再截图。

## 限制

- 截图无法完整表达 Auto Layout、组件约束和断点规则。
- 缺失字体或原始素材时，只能得到近似结果。
- 不同浏览器、操作系统和 DPR 会产生字体渲染差异。
- Skill 不会为了视觉还原擅自替换项目框架或引入新的 UI 组件库。
