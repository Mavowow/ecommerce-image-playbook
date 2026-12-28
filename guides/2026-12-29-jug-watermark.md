# [mavowow.com](https://mavowow.com) · 31 张量杯图批量加水印，为什么 9 MB 的图还要缩小？ / Why resize a 9 MB photo before watermarking 31 measuring jug images?

## 简体中文

**这张竖图只有 9 MB，高度却有 4800 像素，超过了 4096 像素的单边上限。** 只压缩文件、保留原宽高，问题还在。建议从干净原片等比导出一份 3072 × 4096 像素的副本，再看刻度是否清楚。

给经销商的样图要统一标明用途，可以用 [Mavowow 批量加水印](https://mavowow.com/zh/ai-tools/batch-watermark?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_jug-watermark)添加文字。每批最多 30 张，支持 JPG、PNG、WebP。每张最多 20 MB，宽和高都不能超过 4096 像素。如果对方要求保留 4800 像素原高，这个入口不适合那份交付。

### 先查文件，再分批

假设有 17 张方图（S01–S17）和 14 张 3:4 竖图（P01–P14），每组内量杯的位置相近。用有权分发的无水印定稿做副本。下面三张要先处理，另外 28 张符合上述文件条件。

| 编号 | 拟用文件 | 在本地怎么处理 |
| --- | --- | --- |
| S16 | TIFF，2400 × 2400，8 MB | 另存为 PNG，重新检查文件大小。只改后缀不会转换格式。 |
| S17 | PNG，3000 × 3000，23 MB | 保持宽高，试导出 WebP。检查是否降到 20 MB 以内，细刻度有没有糊成一片。 |
| P14 | JPG，3600 × 4800，9 MB | 锁定比例，把高度设为 4096，宽度应为 3072。打开导出文件复查两边和文件大小。 |

### 四张试样怎么算进交付数？

1. 三张副本都复查通过后，每组选一浅一深。假设浅底是 S16、P13，深底是 S17、P14。这样四张试样覆盖了全部重导出的文件。
2. 方图和竖图分开试。在留白处加单个文字水印 `SAMPLE`，缩到预览大小看标记，再按原尺寸检查杯身。若浅底看不清文字，调整文字颜色后用干净副本重试。
3. 对照实物和原片，从 `250 mL` 的末位 0 看到对应刻度线。**加水印前就看不清，退回重导出。加完才被盖住，调整位置或边距。** 还原不了细节就暂停该图，别把缺一位的数字交给经销商。
4. 若四张试样都通过并作为交付稿，余下方图 15 张、竖图 12 张各做一批。按编号逐张复查，最终是 **2 + 2 + 15 + 12 = 31** 张。返工保留原编号，只交通过的版本。可用[方图与竖图试样表](2026-12-16-watermark-shoe-proofs.md#简体中文)记录遮挡问题。

Mavowow 发布 · 资料核对 2026-12-29 · AI 辅助编写。已核对公开工具说明，离线复算宽高和分批数量。文件与刻度均为假设，未上传、转码或加水印。

## English

**The portrait photo is only 9 MB, but its height of 4800 pixels exceeds the 4096-pixel limit per side.** Reducing the file size alone leaves the height unchanged. Export a proportional 3072 × 4096 copy from the clean original and check whether the scale is still legible.

For reseller proofs that need a common text label, try [Mavowow Batch watermark](https://mavowow.com/en/ai-tools/batch-watermark?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_jug-watermark). A batch takes up to 30 JPG, PNG or WebP images. Each file must be at most 20 MB, with neither dimension above 4096 pixels. If the reseller requires the original 4800-pixel height, this tool won’t fit that delivery.

### Check the files before splitting the batch

Suppose you have 17 square images (S01–S17) and 14 portraits at 3:4 (P01–P14). The jug sits in a similar position within each group. Work on copies of clean final images you have permission to distribute. Three files need attention. The other 28 meet the file requirements above.

| ID | Proposed input | What to do locally |
| --- | --- | --- |
| S16 | TIFF, 2400 × 2400, 8 MB | Export a PNG and check its file size. Changing the extension alone won’t convert the image. |
| S17 | PNG, 3000 × 3000, 23 MB | Keep the dimensions and try a WebP export. Check that it fits within 20 MB and the fine tick marks remain distinct. |
| P14 | JPG, 3600 × 4800, 9 MB | Lock the aspect ratio and set the height to 4096. Expect a width of 3072. Reopen the export and verify both dimensions and the file size. |

### Do the four test images count toward delivery?

1. Once all three exports pass, choose a light and a dark background from each group. Suppose S16 and P13 are light, while S17 and P14 are dark. Those four tests cover every re-export.
2. Test squares and portraits separately. Add a single text watermark reading `SAMPLE` in an empty area. Check the label at thumbnail size and the jug at full size. If the label fades into a light background, adjust the text color and retest on a clean copy.
3. Compare the image with the physical jug and the original photo. Trace the final zero in `250 mL` across to its tick mark. **If it was unreadable before watermarking, redo the export. If the watermark covers it, change the position or margin.** Hold the image if a digit is still missing.
4. If all four tests pass and count as final proofs, process the remaining 15 squares and 12 portraits in separate batches. Check each ID for a total of **2 + 2 + 15 + 12 = 31** images. Keep the ID on revisions and deliver only the approved version. Use the [square and portrait test table](2026-12-16-watermark-shoe-proofs.md#english) to track overlaps.

Published by Mavowow · Sources checked 2026-12-29 · Written with AI assistance. We reviewed the public tool instructions and checked the dimensions and batch counts offline. The files and markings are hypothetical. No images were uploaded, converted or watermarked.
