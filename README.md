# [mavowow.com](https://mavowow.com) · Product image workflows · Mavowow 电商商品图制作与验收

[English](#english) · [简体中文](#简体中文)

## English

Four views of one serum bottle and four color options for one bag both call for four images. The serum photos should show the same packaging throughout. For the bags, each photo must also match the color selected in the store.

| What you need | Walkthrough | Easy-to-miss detail |
| --- | --- | --- |
| White background, detail and lifestyle views of one product | [Serum · Product image set](serum.md#english) | Can you see the dropper tip in a real photo? |
| One image for each color on sale | [Handbag · SKU batch images](handbag.md#english) | Does the navy option show the forest green bag? |
| A new setting for an existing product | [Headphones · Product background](headphones.md#english) | Does the headband disappear at thumbnail size? Does reflected light look like an LED strip? |

### Hand off the images with a review sheet

1. Copy [review.en.csv](review.en.csv). Keep the rows you need and replace the sample data. **Plan one row per image.** Set the ID, variant, intended use and acceptance criteria. Under Reference, enter the name of the source photo or an item code that the reviewer can look up.
2. Prepare the photos and replace the sample colors, parts and quantities with details from the item you sell. Sign in to upload and submit. Check how many images you can generate and the estimated credits before continuing.
3. Compare each image with the item and its original photos. Enter the final filename under Output file and set Status to `Pending`, `Rework` or `Approved`. Record problems under Notes and review replacements again. Keep rows for any images still missing.

### Optional offline check

Save the completed sheet as `review.local.csv` in UTF-8. Put the files to deliver in an `output` folder next to it. Run this from the repository directory with Python 3.9 or later. No external packages are needed.

```sh
python3 check_review.py review.local.csv output
```

The [checker](check_review.py) flags missing fields, duplicate IDs or filenames, unapproved rows, and missing or empty files. It exits with code 0 when all rows pass. It works offline and reads only the sheet and file metadata. It cannot detect unlisted tasks, judge the images or verify product details. Keep the completed sheet and product files local. Run the offline tests with `python3 -m unittest`.

### Sources and limits

The feature descriptions and steps use public Mavowow product pages and blog posts checked on December 15, 2026. The briefs and review criteria are examples. They include no generation results or independent evaluation. Use materials you have permission to use. Before publishing, verify product details, usage rights and channel requirements. A generated image cannot establish physical measurements or marketplace approval.

## 简体中文

同一瓶精华液要拍四个画面，和同一只手袋有四个在售颜色，交付时都可能是四张图。前者要逐张核对包装，后者还得防止把图挂到错误的颜色选项。选一个接近你手上商品的任务开始。

| 你要交什么图 | 参考哪份做法 | 最容易漏掉的检查 |
| --- | --- | --- |
| 一个商品的白底、细节和场景图 | [精华液 · 商品套图](serum.md#简体中文) | 实拍能否看清滴管末端 |
| 每个在售颜色一张选款图 | [手袋 · SKU 批量图](handbag.md#简体中文) | 选了藏蓝色，图上是否仍是墨绿色 |
| 保留商品，换一处拍摄环境 | [耳机 · 商品换背景](headphones.md#简体中文) | 缩小后头梁是否完整，反光是否像新增灯带 |

### 用一张表交接

1. 复制 [审图表 review.csv](review.csv)，保留所需行并替换示例。**每行代表一张要交的图**。开始制作前确认编号、款式、用途和通过条件，填入可供复查的实拍文件名或货号作为「依据」。
2. 按案例准备素材，把示例里的颜色、部件和件数改成实物信息。登录后再上传、提交，数量和消耗以页面当次显示为准。
3. 对照实物和原照审图。在「结果文件」填最终文件名，在「状态」填「待审」「返工」或「通过」。返工时记录具体问题，换图后重新审。保留暂缺的行，避免交接时漏图。

### 可选的离线核对

将填写后的表另存为 UTF-8 编码的 `review.local.csv`，把要交的文件放在同级的 `output` 文件夹。用 Python 3.9 或更新版本运行，无需安装依赖。

```sh
python3 check_review.py review.local.csv output
```

[核对脚本](check_review.py) 逐行检查必填项、重复编号或文件名、未通过的状态及缺失或空文件。全部符合时退出码为 0。脚本只看表格和文件信息，不联网，也无法发现表中从未列出的任务、判断图片内容或核实商品真伪。实际审图表与商品文件请留在本地。可用 `python3 -m unittest` 运行离线测试。

### 这些案例能说明什么

截至 2026-12-15，各案例列出的功能和操作依据来自 Mavowow 的公开产品页与博客。案例里的文案和审图标准供试做，未记录实际跑图结果或独立测评。请用有权使用的素材，发布前由商家核对商品信息、使用权限与销售渠道要求。生成图片不能替代商品实测或平台审核。
