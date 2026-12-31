# [mavowow.com](https://mavowow.com) · AI 场景图里，宠物餐垫长宽比没变，怎么看起来大了？ / Why does a pet feeding mat look bigger in an AI scene even when its shape is right?

## 简体中文

**把垫子和地砖一起量。** 假设宠物餐垫实测为 30 × 20 cm，地面每隔 10 cm 有一道砖缝。垂直俯拍时，垫子长边应跨 3 格，短边应跨 2 格。长宽比保持 3∶2，垫子相对地砖仍可能放大了。

### 拍一张垫子，再拍一张空地面

这张商品图要还原指定的方砖地面。下面的检查方法适用于薄垫平铺，垫面与地面可近似看作同一平面，四边平行于砖缝，画面没有明显透视缩短或镜头畸变的情形。

1. 只用有权使用的实拍。正上方拍一张蓝色餐垫白底图，拍全四角和白色包边。再从正上方拍空地面，保留垫子预定位置四周的砖缝。
2. 在现场沿横、纵两个方向各量一次，从第 1 道缝中心量到第 5 道缝中心。假设各为 40 cm，且相邻间隔都相等。五道缝之间有四格，每格 40 ÷ 4 = 10 cm，已经算入缝宽。
3. 在 [Mavowow 商品换背景](https://mavowow.com/zh/ai-ecommerce/product-background?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_mat-tile-scale)上传白底图，在「背景来源」选「参考背景图」，另传空地面照片。背景参考用于引导场景，生成后还要检查格子有没有变化。

> 垂直俯拍，一张蓝色宠物餐垫平铺在浅灰方砖上，长边横跨三格，短边纵跨两格，四边与砖缝平行。保留白色包边和四周可见的砖缝。左上方柔光，边缘贴地，有轻微接触阴影。不放食碗。

### 在每张成图里重新量一格

把成图和空地面照片并排看。沿垫子上、下两侧检查竖缝，沿左、右两侧检查横缝。用修图软件的标尺量相邻缝中心的像素间距。先查各段是否均匀、横纵是否等距，再用垫子的外沿跨度除以同方向的格距。量到白色包边的外沿，避开阴影。

| 假设成图 | 格距 | 垫子宽 × 高 | 审图决定 |
| --- | --- | --- | --- |
| A | 横纵均为 80 px | 240 × 160 px | 横跨 3 格、纵跨 2 格。通过比例检查，再看包边和接触阴影。 |
| B | 横纵均为 80 px | 300 × 200 px | 横跨 3.75 格、纵跨 2.5 格。两个方向都比预期大 25%，退回。 |
| C | 横向依次为 70、80、90、80 px，纵向均为 80 px | 240 × 160 px | 横向平均值也是 80 px，但格子宽窄不一，暂停判断。 |

B 要重新写清垫子占几格。C 先沿砖缝拉[辅助线检查直边](2026-12-25-grinder-banner.md#简体中文)，再核对各段间距。若视角已经变斜，或重做后格距仍不稳定，直接在原地面铺好垫子补拍。

**这个检查只能发现画面与拍摄要求的矛盾。** 即使 A 通过，也无法证明图中的格子真的有 10 cm。商品尺寸以实物测量为准。

Mavowow 发布 · 2027-01-01 核对商品换背景公开说明 · AI 辅助编写。以上是手工审图建议。已离线复算三组假设数据，未实测、拍摄、上传或生成图片。

## English

**Measure the mat against the tiles.** Suppose a pet feeding mat measures 30 × 20 cm and the grout lines run every 10 cm. In a straight overhead view, the mat should span three tile intervals across and two down. It can keep its 3:2 shape and still look too large for that floor.

### Photograph the mat and the empty floor separately

The brief calls for a specific square-tiled floor. This check works for a thin mat lying flat, with its edges parallel to the grout lines. Treat the mat and floor as one plane only when the height difference is negligible. Avoid views with visible foreshortening or lens distortion.

1. Use photos you have permission to use. Shoot the blue mat from directly above on white, keeping all four corners and the white binding in view. Take another overhead photo of the empty floor with grout lines visible around the intended placement.
2. On the actual floor, measure from the center of the first grout line to the center of the fifth in each direction. Suppose both spans measure 40 cm and adjacent lines are evenly spaced. Five lines give four intervals, so each interval measures 40 ÷ 4 = 10 cm, including the grout.
3. Upload the white-background shot to [Mavowow Product Background Changer](https://mavowow.com/en/ai-ecommerce/product-background?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_mat-tile-scale). Under “Background source”, choose “Reference image” and add the empty floor photo separately. The reference guides the scene. Check the grid again in the result.

> Shoot straight down on one blue pet feeding mat lying flat on pale gray square tiles. Make it span three tile intervals across and two down, with all edges parallel to the grout lines. Keep the white binding and the visible grid around the mat. Use soft light from the upper left and a faint contact shadow where the edges touch the floor. Leave out the bowl.

### Measure one interval again in each result

Put the result beside the empty floor photo. Inspect the vertical grout lines above and below the mat and the horizontal lines on both sides. Use the ruler in an image editor to measure pixels between adjacent line centers. Check for even spacing and equal horizontal and vertical intervals. Then divide each mat dimension by the interval on the same axis. Measure to the outside of the white binding, excluding the shadow.

| Sample | Grout spacing | Mat width × height | Review decision |
| --- | --- | --- | --- |
| A | 80 px both ways | 240 × 160 px | Three intervals across and two down. The scale check passes. Check the binding and contact shadow next. |
| B | 80 px both ways | 300 × 200 px | 3.75 intervals across and 2.5 down. Both dimensions are 25% too large relative to the grid. Send it back. |
| C | 70, 80, 90 and 80 px across, 80 px throughout vertically | 240 × 160 px | The horizontal average is also 80 px. Defer judgment because the spacing varies. |

For B, restate how many intervals the mat should span. For C, [use guides to check straight edges](2026-12-25-grinder-banner.md#english) along the grout lines, then recheck individual intervals. If the view has tilted or the spacing still varies after a revision, photograph the mat on the actual floor.

**This check only flags conflicts with the brief.** Even A cannot prove that a depicted interval measures 10 cm in real life. Use physical measurements for the product dimensions.

Published by Mavowow · Public background replacement instructions checked 2027-01-01 · Written with AI assistance. These are manual review suggestions. We recalculated the three hypothetical examples offline without measuring products, taking photos, uploading files or generating images.
