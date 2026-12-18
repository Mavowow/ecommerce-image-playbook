# [mavowow.com](https://mavowow.com) · 拼色伞商品图该选哪种 AI 工具？ / Which AI tool fits a two-tone umbrella photo?

## 简体中文

**实物没变，照片偏色，用商品精修。只想把一张图里的深色伞片换成另一种在售颜色，用商品换色。两款都要做同版式的选款图，用 SKU 批量图。** 先问清要交哪张图，三种工具不必挨个用。

### 同款折叠伞的三种修图需求

假设同款折叠伞有「藏蓝拼米白」和「酒红拼米白」两个在售款。每把伞有八片伞布，四深四浅，交替排列，外沿都是黑色包边。准备有权使用的两款实拍，把两把伞分别撑开，在相同光线下俯拍，让整个伞面入镜。

| 收到的要求 | 选哪个入口 | 交图前怎么查 |
|---|---|---|
| 藏蓝款拍得偏黄，米白也变黄了 | 在[商品精修](https://mavowow.com/zh/ai-ecommerce/product-retouch)上传一张清晰实拍，选「校正颜色」 | 对照藏蓝款实物。米白若被修成纯白，退回。 |
| 只缺酒红款的一张图，想沿用藏蓝款的构图 | 在[商品换色](https://mavowow.com/zh/ai-ecommerce/product-recolor?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_umbrella-colors)上传一张颜色准确的藏蓝款照片，目标选「酒红」，范围选「指定部位」 | 对照酒红款实物看深色伞片，再逐条检查接缝和黑包边。 |
| 两个款式都缺选款图，要求构图统一 | 在 [SKU 批量图](https://mavowow.com/zh/ai-ecommerce/sku-batch)上传两款实拍，分两行写「藏蓝拼米白／黑包边」和「酒红拼米白／黑包边」，共用排版设置 | 逐行核对标签与图片。别把一把伞的两种颜色拆成两款。 |

### 只改深色伞片时，可以这样写

> 只把四片藏蓝色伞布改成酒红色。保留四片米白色伞布、黑色包边、原有接缝和布面褶皱。深浅交替的顺序保持不变。

商品换色用文字指定区域，页面没有手绘蒙版。**从任意一片开始，顺时针检查每一道接缝，最后别漏掉第八片和第一片之间的接缝。** 即使深浅各四片，只要两片酒红相邻，这张图也得返工。

实拍裁掉了伞边就先补拍。只有目标色号、没有实物可核对时，先留作配色草稿。在[审图表](../review.csv)的「通过条件」写下「每道接缝两侧一深一浅，黑包边连续」，在「依据」填对应款的实拍文件名。

Mavowow 发布 · 2026-12-19 核对三项工具的公开说明 · AI 辅助编写。折叠伞为假设案例，未上传照片、生成图片或实测色差。

## English

**Use Product retouching to correct a color cast, Product recolor to change the dark panels in one photo to another color you sell, or SKU batch images for matching views of both variants.** Pick one tool based on the image you need to deliver.

### Two folding umbrellas, three requests

Suppose you sell the same umbrella in two colorways, navy with ivory and burgundy with ivory. Each canopy has eight alternating panels, four dark and four light, with black trim around the edge. Use only authorized photos. Shoot each open umbrella from directly above under the same lighting. Include the entire canopy.

| Request | Where to start | What to check |
|---|---|---|
| The navy umbrella has a yellow cast, even on the ivory panels. | Upload one clear photo to [Product retouching](https://mavowow.com/en/ai-ecommerce/product-retouch) and select Correct color. | Compare with the actual navy umbrella. Reject an edit that turns ivory into pure white. |
| You need just the burgundy image and want the composition of the navy photo. | In [Product recolor](https://mavowow.com/en/ai-ecommerce/product-recolor?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_umbrella-colors), upload one color-accurate photo of the navy umbrella. Select Burgundy and set Recolor scope to Specific area. | Compare the dark panels with the burgundy sample, then inspect each seam and the black trim. |
| Both variants need images in the same layout. | Upload both photos to [SKU batch images](https://mavowow.com/en/ai-ecommerce/sku-batch). Enter “navy and ivory / black trim” and “burgundy and ivory / black trim” on separate lines and use a shared layout. | Check each image against its label. Keep both colors of each umbrella together. |

### A brief for changing just the dark panels

> Change only the four navy panels to burgundy. Keep the four ivory panels, black trim, seams and fabric folds intact. Preserve the alternating pattern.

Product recolor takes a written description of the area. The page has no manual mask brush. **Start at any panel and check every seam clockwise, including the seam between panels eight and one.** Four dark and four light panels can still be wrong. Send the image back if two burgundy panels touch along a seam.

Reshoot if part of the canopy is missing from the photo. If you have only a color code and no physical sample to check, keep the image as a color study. In the [review sheet](../review.en.csv), enter “One dark and one light panel at every seam, continuous black trim” under Acceptance criteria. Put the matching source filename under Reference.

Published by Mavowow · Public instructions for all three tools checked on 2026-12-19 · Written with AI assistance. This example uses hypothetical umbrellas. We did not upload photos, generate images or measure color differences.
