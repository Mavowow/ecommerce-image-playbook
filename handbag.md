# [mavowow.com](https://mavowow.com) · Match four handbag colors to their SKUs · 四色手袋，怎样避免选款图挂错颜色？

[English](#english) · [简体中文](#简体中文)

## English

*Illustrative brief and review criteria. No generation run is reported here.*

In Mavowow’s [SKU batch images](https://mavowow.com/en/ai-ecommerce/sku-batch), each variant label corresponds to one image. Give the designer the exact color names from your store before making the images.

### Start with the store options

The four bags in this example each have one top handle and a gold-tone clasp. Match the colors below to rows B01–B04 of the [review sheet](review.en.csv) in order. Keep the IDs in the sheet and enter one complete variant per line.

```text
Burgundy / one top handle / gold-tone clasp
Ivory / one top handle / gold-tone clasp
Forest green / one top handle / gold-tone clasp
Navy / one top handle / gold-tone clasp
```

If you sell the ivory bag in two sizes, write two complete ivory lines and add a row with its own ID. Record measured dimensions in the specifications. The photos cannot establish actual capacity or size differences.

### Prepare a batch you can verify

1. Upload 1–5 shared photos of the same design. If the navy bag has a silver-tone clasp, change its line and include a photo showing the finish. Set aside any colors you cannot verify.
2. Paste the lines and check the variants on screen. Use the same aspect ratio throughout. For a specific layout, add a reference you have permission to use. Try “Center one front-facing bag on a pale gray background. Show the entire handle. Keep the image free of charms and text.”
3. Split the work according to the available batch size. If only the first two images are ready, keep B03 and B04 on the sheet with blank output filenames.

### Check in both directions

- **From store option to image.** Select each color in the store preview and check the photo against inventory. If forest green and navy look too similar at thumbnail size, use the same background and lighting. Compare the real items under consistent light before changing saturation.
- **From image to item.** Check the flap curve, handle rings and clasp color. Flag any charms or prices carried over from the layout reference. Include an ID, color and version in the filename, such as `B04-navy-v2.jpg`. Enter the actual filename on the sheet.

[Create images for the variants you sell](https://mavowow.com/en/ai-ecommerce/sku-batch?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_sku)

Source · [Mavowow Blog · Make SKU images for one handbag in four colors](https://mavowow.com/blog/en/handbag-sku-images.html) · [All workflows](README.md#english)

## 简体中文

*以下是制作与审图示例，未记录实际生成结果。*

Mavowow 的 [SKU 批量图](https://mavowow.com/zh/ai-ecommerce/sku-batch)按款式组合组织图片，每个标签对应一张选款图。先用店铺现有的颜色名建立对照，再交给设计师出图。

### 先抄店铺选项，再填款式

这份示例假设四款都有一只提手和金色搭扣。按下列顺序把颜色与[审图表](review.csv)中的 B01–B04 对齐。编号留在表里，输入时每行只写一个真实在售组合。

```text
酒红色 / 单提手 / 金色搭扣
米白色 / 单提手 / 金色搭扣
墨绿色 / 单提手 / 金色搭扣
藏蓝色 / 单提手 / 金色搭扣
```

如果米白色分大小号，就把第二行拆成两个完整组合，审图表也增加一行并另编编号。真实尺寸请按实测参数填写，图片不能证明容量或大小差异。

### 先做一批能核对的图

1. 上传同款手袋的 1–5 张共用实拍。若藏蓝款实际用银扣，先改那一行，再补银扣实拍。没有颜色依据的款式先搁置。
2. 粘贴各行款式，核对页面列出的组合。选相同的输出比例，有固定构图时另传有权使用的排版参考图。可补充「每张只放一只包，正面居中，提手完整入镜，浅灰背景，不添加挂件或文字」。
3. 按页面当前可生成数量分批。若只生成前两张，B03 和 B04 仍保留在表中，结果文件留空。

### 交接时反查一次

- **从选项找图片。** 按库存记录依次点选每个颜色，在店铺预览中核对对应图片。墨绿、藏蓝缩小后难区分时，先统一背景和光线，再对照同光线下的实物。不要靠提高饱和度拉开色差。
- **从图片找实物。** 逐张比对翻盖弧度、提手连接环和搭扣颜色。若图片多出排版参考中的挂件或价格，标记返工。文件名建议包含货号、颜色和版本，例如 `B04-navy-v2.jpg`，并在表中写下实际文件名。

[按在售款式制作 SKU 批量图](https://mavowow.com/zh/ai-ecommerce/sku-batch?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_sku)

案例参考 [Mavowow 博客 · 同款手袋有四个颜色，SKU 图怎么批量做？](https://mavowow.com/blog/zh/handbag-sku-images.html) · [返回任务列表](README.md#简体中文)
