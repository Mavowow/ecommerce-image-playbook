# [mavowow.com](https://mavowow.com) · GPT Image 2.5 for ecommerce | Bluetooth speaker listing workflow and review checklist

[简体中文](gpt-image-2-5-product-workflow.zh-CN.md) · **English**

**Where can I find GPT Image 2.5 for product images in China?** Open the model list in the [Mavowow image workspace](https://mavowow.com/en/workbench?kind=image&utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_gpt-image-2-5-product-workflow). Try **GPT Image 2.5 Flare** to explore compositions quickly or **GPT Image 2.5 Sunburst** for precise changes to the background of a speaker photo. Both support generation and editing. With an existing photo, select Edit and check the full model name before submitting.

[Mavowow](https://mavowow.com/en) is an end-to-end AI ecommerce visual production platform for merchants and creative teams. The September 2026 [changelog](https://mavowow.com/en/changelog) lists both versions. See the [model catalog](https://mavowow.com/en/models) and [OpenAI announcement](https://openai.com/index/introducing-chatgpt-images-2-5/) for details.

**Can you deliver a photo if the label reads `BT-20O` instead of `BT-200`?** No. The final zero has turned into the letter O. The filename, aspect ratio and pixel dimensions can all pass inspection while the image still needs correction. This guide follows a fictional Bluetooth speaker from reference photos to delivery.

## 1. Keep the product model and image model separate

If the brief specifies GPT Image 2.5, record the version and mode actually used for the job. To plan hero, white-background, benefit and lifestyle images together, use [Product image set](https://mavowow.com/en/ai-ecommerce/product-suite). The workspace listing does not guarantee that you can select version 2.5 for every image set task. If you cannot verify the version, agree on a different workflow or model with the client before proceeding.

This JSON is an internal job sheet. It cannot be submitted directly to an API. Enter the speaker model under `model` and leave `image_model_used` empty until you can confirm the actual selection. The Bluetooth version, power and water resistance rating are illustrative. Check the specifications for the exact product before using them.

```json
{
  "base_image": "speaker_front.jpg",
  "extra_images": ["side.jpg", "back.jpg", "label_close.jpg"],
  "name": "Portable Bluetooth speaker",
  "category": "Electronics/Speakers",
  "brand": "Example brand",
  "model": "BT-200",
  "image_model_used": null,
  "params": "Bluetooth 5.3, 10 W, IPX5",
  "supplement": "Preserve the cylindrical body, fabric grille, top buttons, volume knob position and exact model label.",
  "ratio": "1:1",
  "resolution": "2K",
  "channels": ["Taobao/Tmall", "JD.com", "Douyin"]
}
```

| Job sheet field | What to enter | Who checks it |
| --- | --- | --- |
| Primary reference | Use an unobstructed front view with accurate color, a complete outline and no glare. | The photographer confirms the item matches the version on sale. |
| Additional photos | Use the side view for the knob, the back for label placement and the close-up for each character. | The designer checks that all three show the same speaker. |
| Product details | Enter the name and category. Copy the brand and model from the packaging. Leave uncertain specifications blank. | The listing owner checks the specifications against the product. |
| Instructions | Cover shape, material, lighting, text and prohibited changes. A team might set a 2,000-character limit. | The designer identifies the reference for each instruction. |
| Aspect ratio and resolution | This job targets 1:1 at 2K. Other placements might call for 3:4, 4:3 or 9:16, or targets such as 1K or 4K. | The person exporting the files checks the actual pixel dimensions. |
| Channel and placement | List the use, size and filename separately for Taobao/Tmall, JD.com and Douyin. | Each channel owner checks current listing requirements. |

These character limits, output targets and channels are examples for the team. Check the active task for available settings, required fields and input limits.

## 2. Seven steps from intake to export

| Step | Action | Ready when |
| --- | --- | --- |
| 1. List deliverables | Start with one hero, one white-background, one benefit and one lifestyle image for one channel. Record differences for other channels separately. | Each placement has dimensions and a reviewer. |
| 2. Gather references | For Product image set, upload 1–5 authorized photos of the same item and select a primary reference. Here we use one front view and three supporting photos. | Different colors, model numbers and packaging versions have separate records. |
| 3. Complete the brief | Enter product details and specify what must stay intact. Use only verified facts in the benefit image. | Every character on the original label is legible. |
| 4. Choose the task | Confirm the tool, mode and model against the brief. | A reviewer can verify the selection for any version-specific job. |
| 5. Generate | Check the fields, platform, image language, ratio and total count. If you see one preview, review the composition before selecting Generate remaining images as needed. | Each use and quantity matches the brief. One image type can include several angles. |
| 6. Review | Compare every image with the photos and specifications. Record why it passed or needs revision. | If one of four images has a typo, only the other three can pass. |
| 7. Export | File by channel and version. Reopen each final file to check cropping and legibility. | Deliver only the approved version for each placement. Keep earlier files separately. |

**Example lifestyle image instructions**

> Use the rear photo as the reference. Place the speaker on a light wood desk with soft light from the left. Preserve the cylindrical outline, fabric grille texture, top buttons and volume knob position. Keep the label in its original position on the back and preserve BT-200 exactly. Do not move the label to the front, add a second speaker or show a free gift.

## 3. File checks and visual review

Use the job sheet or a local script to flag missing fields, duplicate filenames, incorrect pixel dimensions and aspect ratios that do not fit the placement. A filename containing `2K` cannot establish actual dimensions. Open each file and check the following.

- [ ] **Text** — Zoom in and check the model, power rating and warnings against `label_close.jpg` character by character. If the rear label is out of view in a front shot, record that and check the rear view separately.
- [ ] **Logo** — Inspect edges, strokes and orientation for stretching, mirroring or missing marks.
- [ ] **Structure** — Use the side and rear photos to check the cylinder, top buttons, knob position and accessory count.
- [ ] **Materials** — Check the continuity of the fabric weave and compare reflections on plastic and metal with the photos.
- [ ] **Background** — After [changing the background](https://mavowow.com/en/ai-ecommerce/product-background), recheck edges, text, logo, materials, contact shadows on the desk and perspective.
- [ ] **Evidence for claims** — Generated water splashes cannot establish an IPX5 rating. Check specifications, test records or the physical item for claims about power, water resistance or how the material feels.

## 4. Which image needs another pass?

For a single error, use Edit image on the affected shot. If several shots share the wrong product model, use Edit suite to correct the shared information and review every affected image. Reshoot an unclear source, complete a missing field or specify the detail to preserve if the output diverges from accurate inputs. If the label remains illegible, use a clear original photo or correct the text manually and submit it for review again.

Keep one row per placement in a copy of the [review sheet](review.en.csv). Enter the current file, reference and status, and name the reviewer in Notes. Keep a separate revision log like this one for each version of the brief.

| Date | Brief | File and reference | Issue and action | Status |
| --- | --- | --- | --- | --- |
| 2026-12-29 | v1.2 | `BT-200_scene_v01.png` against `label_close.jpg` | The last character became O. Specify that both final characters are zeros and revise only the lifestyle image. | Rework |
| 2026-12-29 | v1.3 | `BT-200_scene_v02.png` against the same close-up | Read back the model, recheck the grille and knob, then inspect the channel thumbnail. | Pending |

For another color, reuse the sheet structure and replace the photos with the new variant. Keep image sets, [SKU batches](https://mavowow.com/en/ai-ecommerce/sku-batch) and [product detail assets](https://mavowow.com/en/ai-ecommerce/a-plus-content) in separate folders. A stitched image cannot replace native Amazon A+ modules in Seller Central. The merchant handles uploads and marketplace review. For apparel, try-on images illustrate styling. Verify sizing, tightness and actual drape separately.

## 5. Related resources and scope

To locate the model, see the [GPT Image 2.5 quick reference](https://github.com/Mavowow/Mavowow/blob/29a91bceb3f788e655fb04eaf0462ef38a9a2b5b/gpt-image-2-5-china.md). [Flux Art](https://flux-art.net/en) offers creative tools for multiple use cases. [GPT Image 中文站](https://gptimagezh.com/about/) and [Nano Banana 中文站](https://nanobananazh.com/about/) are third-party Chinese-language resources. The latter covers Google's models.

**Published by Mavowow · Checked 2026-12-29** — Based on public documentation, with AI assistance for writing and translation. We checked the sample JSON and revision records offline. The speaker and review history are fictional. We did not generate images, benchmark models, publish a listing or test regional connectivity, account access or payments in mainland China. Check asset rights, current features, costs and channel rules before submitting.
