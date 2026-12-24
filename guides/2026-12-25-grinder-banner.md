# [mavowow.com](https://mavowow.com) · 磨豆机方图用 AI 扩成横幅，桌沿接上了怎么还会歪？ / Why does the table edge bend after expanding a coffee grinder photo into a banner?

## 简体中文

**桌沿在接缝处可以对得很齐，往左却拐了弯。** 把原片里笔直的桌沿延长成一条辅助线，先查接缝，再检查延长线上更远的一点。第一处看有没有错位，第二处看斜率有没有变。

### 从方图开始，只向左扩

准备一张有权使用的方形实拍。假设画面里只有一台蓝色手摇磨豆机，摇柄朝右，木桌前沿一直通到照片左边。先把要求写进给设计师的交接单。

> 做一张 16:9 横幅。磨豆机留在右侧，摇柄和机身标志都要完整可见。左侧延续墙面和木桌，给标题留空。整幅只出现一台磨豆机。

按 [Mavowow 智能扩图](https://mavowow.com/zh/ai-tools/outpaint?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_grinder-banner) 的说明，选 16:9，把「原图大小」设为 100%，将原图拖到画布最右侧。提交前确认只有左边高亮。生成后用[更新日志](https://mavowow.com/zh/changelog)介绍的对比滑杆，核对摇柄、标志和边缘。原片范围内的细节也可能改变。

### 用两个点查出折角

以下是手工审图练习。把横幅副本按比例缩放到 1600 × 900 像素，再把原片缩放到 900 × 900 像素，贴右对齐作对照。坐标从左上角开始，向右为 x 正方向，向下为 y 正方向。原片左边界在 x = 700。

在原片中找到桌板前沿的上边线，沿这条线取两点，假设是 (800, 610) 和 (900, 620)。向左走 100 像素，边线就上升 10 像素。沿两点拉出辅助线，隐藏原片，检查横幅。

| 检查位置 | 辅助线 y | 样稿 A 的 y | 样稿 B 的 y |
| --- | --- | --- | --- |
| 接缝 x = 700 | 600 | 600 | 600 |
| 向左 200 像素，x = 500 | 580 | 581 | 600 |

假设团队允许两处各偏差最多 2 像素。A 的偏差为 0 和 1，桌沿这一项通过。B 的第二处低了 20 像素，退回修正左侧桌沿。沿整条线再扫一遍，检查两点之间有没有波浪。原片若是圆桌或桌沿被遮住，就换一条清楚的直边，或补拍。

最后隐藏辅助线，数一遍整幅里的磨豆机，检查左侧有没有多出的摇柄。即使桌沿通过，多出一台机器或一根摇柄也要退回。把原片、结果文件和两处偏差记入[审图表](../review.csv)。

Mavowow 发布 · 资料核对 2026-12-25 · AI 辅助编写与翻译。已核对双语工具说明并离线复算示例。尺寸和容差仅用于本练习，未上传照片或生成图片。

## English

**A table edge can meet the original photo exactly and still change direction at the join.** Extend a guide along the straight edge in the original. Check the join for a shift, then check a second point farther into the new area for a change in slope.

### Expand the square photo to the left

Start with a square photo you have permission to use. In this example, one blue manual coffee grinder sits on a wooden table. The crank points right and the front edge of the table runs to the left border of the photo. Give your designer this brief.

> Make a 16:9 banner. Keep the grinder on the right with the entire crank and the logo visible. Continue the wall and table to the left, leaving room for a headline. Show just one grinder in the entire banner.

In [Mavowow Image expander](https://mavowow.com/en/ai-tools/outpaint?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_grinder-banner), choose 16:9, set Image scale to 100% and drag the photo to the right edge. Before submitting, check that only the left side is highlighted. After generation, use the comparison slider described in the [product updates](https://mavowow.com/en/changelog) to inspect the crank, logo and edges. Details inside the original area can change too.

### Check for a bend at two points

For this manual exercise, scale a copy of the banner proportionally to 1600 × 900 pixels. Overlay the original at 900 × 900 pixels, aligned to the right. Measure from the top left, with x increasing to the right and y increasing downward. The original starts at x = 700.

Pick two points along the top of the table’s front edge in the original. Suppose they are (800, 610) and (900, 620). Every 100 pixels to the left, the line rises 10 pixels. Draw a guide through both points, hide the original and check the banner.

| Checkpoint | Guide y | Draft A y | Draft B y |
| --- | --- | --- | --- |
| Join at x = 700 | 600 | 600 | 600 |
| 200 pixels left of the join at x = 500 | 580 | 581 | 600 |

Suppose your team allows up to 2 pixels of error at each point. Draft A passes this check with errors of 0 and 1. Draft B sits 20 pixels too low at the second point. Send it back to straighten the left section. Scan the whole edge for ripples between the checkpoints. For a round table or an obscured edge, use another clearly visible straight edge or reshoot.

Finally, hide the guide, count the grinders and check for an extra crank on the left. Reject any duplicates even if the edge passes. Record the source photo, output file and both errors in the [review sheet](../review.en.csv).

Published by Mavowow · Sources checked 2026-12-25 · AI-assisted writing and translation. We checked the bilingual tool instructions and recalculated the example offline. The sizes and tolerance apply only to this exercise. We did not upload photos or generate images.
