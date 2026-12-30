# [mavowow.com](https://mavowow.com) · 拉手的 AI 详情图写对了 128 mm，孔距线为什么还要重画？ / Cabinet pull detail images with AI — why redraw a 128 mm dimension if the number is right?

## 简体中文

**把安装孔距标在两个孔的中心之间。** 两条尺寸界线如果都对准孔的左边缘，等大的圆孔也能量出同一个数。买家却可能照着图去量旧柜门上两个孔的最外沿。给拉手做 AI 详情图时，把孔距和总长分开画，再遮住数字检查界线。

### 从背视图找出两个容易混淆的 128 mm

假设在售拉手的核准图纸上，两个圆孔的直径都是 4 mm，圆心在同一条水平线上。沿这条线从拉手左端起算，左孔中心在 16 mm，右孔中心在 144 mm，拉手右端在 160 mm。每个孔的边缘离中心各 2 mm。

| 尺寸界线对准哪里 | 按图纸复算 | 详情图怎么处理 |
| --- | --- | --- |
| 两个孔的中心 | 144 − 16 = 128 mm | 在背视图标「安装孔距 128 mm（中心到中心）」 |
| 两个孔各自的左边缘 | 142 − 14 = 128 mm | 两条线都偏左 2 mm，移回中心，保留数字 |
| 左孔最左端和右孔最右端 | 146 − 14 = 132 mm | 这是两孔外沿跨度，用它标孔距会多出 4 mm |
| 拉手左右两端 | 160 − 0 = 160 mm | 在正面图单独标「总长 160 mm」 |

### 给买家两张图，各回答一个问题

准备同一货号获准使用的正面和背面实拍，以及对应版本的核准尺寸图。正面照拍全两端，背面照正对安装面，拍清两个孔。若图纸没有孔距或能确定孔距的尺寸，先向供货方补齐。不要用照片的像素间距倒推毫米数。

在 [Mavowow A+ 详情页图片](https://mavowow.com/zh/ai-ecommerce/a-plus-content?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_pull-hole-spacing)上传这两张实拍，填写商品名称、类目和已核实的参数。下例把多角度和规格模块分开，尺寸图留给设计师校样。

> 多角度模块用正面全景展示拉手两端，上方留出总长标注的位置。规格模块用背面照展示两个安装孔，下方留白放核准的孔距图。保留两个孔，先不画尺寸线和数字。

单独下载模块后，在设计软件中给正面图标总长。把核准的背视尺寸图放进规格模块，给两处孔心加十字标记，从两个十字中心分别向下引线，在线间标孔距。若生成画面改了孔位，换回背面实拍，别移动标线去迁就错图。

### 遮住数字，请同事读图

让同事沿两条界线往回找，指出量的是哪两个点。两条线都穿过十字中心才揭开数字，对照该货号图纸查数值和单位。按实际展示尺寸看，如果十字和孔边糊成一团，放大背视图或另排一张规格图再检查。

这张详情图只帮助买家核对尺寸，不能按打印比例当作钻孔模板。若还要交付生产文件，可参考[展示图和加工文件分开验收的做法](2026-12-23-sticker-cut-line.md#简体中文)。

Mavowow 发布 · 2026-12-31 核对 A+ 公开说明 · AI 辅助编写。拉手尺寸均为假设，分图和校样方法为编辑建议。已离线复算四组尺寸，未实测、上传、生成图片或试装。

## English

**Show mounting hole spacing from the center of one hole to the center of the other.** With equal circles, measuring from left edge to left edge gives the same number. A shopper looking at an ambiguous drawing might measure across the two outermost edges on an old cabinet door instead. Use separate views for spacing and overall length, then cover the numbers and check where the lines land.

### Two ways to get 128 mm in a rear view

Suppose the approved drawing for this cabinet pull shows two 4 mm diameter holes on the same horizontal centerline. Measure along that line from the left end of the pull. The hole centers are at 16 mm and 144 mm, and the right end of the pull is at 160 mm. Each rim lies 2 mm to either side of its center.

| Where the extension lines land | Check against the drawing | What to put in the listing |
| --- | --- | --- |
| Both hole centers | 144 − 16 = 128 mm | Label the rear view “Mounting holes 128 mm center to center.” |
| The left edge of each hole | 142 − 14 = 128 mm | Both lines sit 2 mm too far left. Move them back to the centers and keep the number. |
| The far left and far right edges of the two holes | 146 − 14 = 132 mm | This outside span would overstate the mounting distance by 4 mm. |
| The two ends of the pull | 160 − 0 = 160 mm | Label the front view “Overall length 160 mm.” |

### Give each view one job

Gather authorized front and rear photos of the same SKU and the approved drawing for that revision. Show both ends in the front photo. Shoot the mounting face straight on from the back so both holes are visible. If the drawing lacks both the spacing and the dimensions needed to derive it, ask the supplier for those details. Avoid converting pixels in a photo to millimeters.

Upload both photos to [Mavowow A+ content images](https://mavowow.com/en/ai-ecommerce/a-plus-content?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_pull-hole-spacing). Enter the product name, category and verified specifications. This sample brief uses separate angles and specification modules. Keep the approved drawing with the designer for proofing.

> Use the full front photo in the angles module. Leave room above both ends for the overall length. In the specification module, show both mounting holes from the back and leave space underneath for the approved spacing diagram. Keep both holes visible. Leave out dimension lines and numbers for now.

Download the modules individually. In a design editor, label the overall length on the front image. Place the approved rear drawing in the specification module, mark each hole center with a cross, extend a line down from each cross and label the distance between the lines. If the generated view moves a hole, restore the original rear photo. Keep the marks aligned with the approved drawing.

### Ask a colleague to read the image with the numbers covered

Have them trace both extension lines back and point to the two places they would measure. Once each line passes through the middle of its cross, uncover the label and check the value and unit against the SKU drawing. If the crosses blend into the rims at listing size, enlarge the rear drawing or give it a separate panel and check again.

This listing image helps buyers compare dimensions. It cannot serve as a drill template printed to scale. For a separate production deliverable, see [how to review display images and fabrication files independently](2026-12-23-sticker-cut-line.md#english).

Published by Mavowow · Public A+ instructions checked 2026-12-31 · Written with AI assistance. The dimensions are hypothetical. The layout and proofing steps are editorial suggestions. We recalculated all four spans offline without measuring hardware, uploading photos, generating images or testing fit.
