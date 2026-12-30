# 图解素材

[系列索引图](images/index-drawer.png) 由 Codex 内置 ImageGen 在 2026-12-30 生成，原图 1536 × 1024。聊天气泡进入抽屉，放大镜只看其中一张，适合说明「存下」和「调出」的区别。插图未承载数据，外部分享时保留生成标识并按平台要求声明。

## 复用提示词

在 Codex 生图工具中直接输入以下提示词。生成会有差异，替换前检查卡片上有无伪文字、抽屉标签有无商标，再以手机宽度预览。

```text
Wide landscape 3:2, wordless editorial illustration for the index of a Chinese educational series on AI memory. A single richly designed physical metaphor: a bright cornflower blue #3f7ef0 index card drawer pulled open towards the viewer, with a tidy row of cream dividers with plain tabs. One single index card with a coral tab is being lifted out, with one magnifying glass inspecting it from the right. On the left a small pair of blue speech bubbles, quiet directional dotted trail leading into the drawer. Close crop but keep all elements in frame. Precise graphic silhouettes, slightly isometric, warm ivory paper background, dark navy fine outlines, restrained editorial screenprint texture, simple shadows, sophisticated and readable at thumbnail size. The cards are BLANK. No words, letters, numbers, glyphs, logos, watermark, brain, robots or electronics.
```

[原系列底图](images/cover-bg.png) 为仓库已有的无字图，1024 × 1536。中文一律由 SVG 绘制，避免把字形交给生图模型。

## 图卡情境插画

以下封面插画于 2026-12-30 用 Codex 内置 ImageGen 生成。印刷质感的插画用于提示场景，编号、状态、分数和实验结论均由稿件提供。每张图使用各自的完整提示词。保留生成来源，发布时注明 AI 参与创作。

系列目录下的 `images/scenes/篇号.jpg` 是制图输入，原图只转 JPEG 格式。脚本把图片嵌入 SVG，单独复制封面也能显示插画。替换时用宽高比约 2:1 的无字图，重新导出后检查缩图和文字。

### [02 两张退款工单](images/scenes/02.jpg)

```text
A single wide horizontal 2:1, wordless editorial illustration for a Chinese beginner lesson on retrieving the wrong refund record. On a pale ivory paper backdrop two similar but visually distinct cream receipt slips, side by side with zigzag torn lower edges. A bold cornflower-blue hourglass pictogram is printed in the middle of the left receipt, a large vermilion check mark on the right one. A round dark-navy magnifying glass is focusing on the check mark on the right-hand receipt. Each receipt has a different pattern of blank horizontal stripes, no writing. Restrained mid-century science magazine print, slightly tilted composition, precise silhouettes in navy ink, cobalt blue, warm coral, layered paper shadows, spare fine screenprint texture. Bold, simple and warm, close crop, keep both objects and the magnifier fully within the frame. The two status symbols must be large and recognizable even at 250px wide. No other objects, dates, numbers, words, characters, letters, prices, type, hands, branding, logos or watermark.
```

### [20 只有一张去程票](images/scenes/20.jpg)

```text
Use case: illustration-story. One wide 2:1 landscape, wordless spot illustration for a Chinese beginner science series. A single long airline boarding pass in slight perspective lying on a desk, the ticket is cream with a blue band at the far end, perforation detail and a few abstract broad horizontal stripes in place of writing. Resting diagonally on this single ticket is a three dimensional little blue and ivory model passenger jet pointing right, coral tail, recognizable wings, tiny dark cabin windows, simple drop shadow. Only ONE ticket and one airplane. Seen from above. Art direction: restrained mid-century editorial screenprint, warm pale ivory paper backdrop, crisp navy ink contour, bold shapes in vivid cobalt blue and a single accent of coral red, subtle grain and paper shadows. Graphic, clear, lively, sophisticated, high readability on a phone. Center composition with some breathing room. No written language, letters, digits, logos, branding or watermark. No people, no labels, no type, no UI, no other objects.
```

### [23 读书助手的书架](images/scenes/23.jpg)

```text
Use case: illustration-story. One wide 2:1 landscape, wordless spot illustration for a Chinese beginner science series. On a little bookshelf, several thick cloth-bound books with blank cobalt and cream spines are standing in a row. One special blue book juts forward at an angle with a vivid coral ribbon bookmark hanging from it. A round magnifying glass is inspecting that ribbon and part of the book. The magnifying glass has a solid navy rim and handle. View slightly from above, sculptural overlap and quiet tactile texture. Art direction: restrained mid-century editorial screenprint, warm pale ivory paper backdrop, crisp navy ink contour, bold shapes in vivid cobalt blue and a single accent of coral red, subtle grain and paper shadows. Graphic, clear, lively, sophisticated, high readability on a phone. Center composition with some breathing room. No written language, letters, digits, logos, branding or watermark. No people, no labels, no type, no UI, no other objects.
```
