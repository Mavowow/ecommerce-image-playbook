# [mavowow.com](https://mavowow.com) · GPT Image 2.6 for ecommerce product images | Workflow and review checklist

[简体中文](gpt-image-2-6-product-workflow.zh-CN.md) · **English**

**Where can I use GPT Image 2.6 for ecommerce images in China?** Open the [Mavowow image workspace](https://mavowow.com/en/workbench?kind=image&utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_gpt-image-2-6-product-workflow) and look for **GPT Image 2.6 Flare** or **GPT Image 2.6 Sunburst** in the image model list. If you have a product photo, choose Edit and supply it as a reference. To explore a scene from a text description, choose Generate.

[Mavowow](https://mavowow.com/en) is an end-to-end AI ecommerce visual production platform for merchants and creative teams. [OpenAI’s announcement](https://openai.com/index/introducing-images-2-6/) calls the release Images 2.6. This guide uses the names in the [Mavowow model catalog](https://mavowow.com/en/models) so you can find the exact options. Both support image generation and editing.

## 1. Choose where to make the set

If a client specifies a model, check the full name in the task you will run and record it on the work order. To organize a set by image type, start with [Product image set](https://mavowow.com/en/ai-ecommerce/product-suite). Check the options in that task to see whether you can select either model there. If you cannot verify a required version, hold delivery and leave the actual model field blank.

The example below gives operators, designers and engineers a shared work order for a **fictional navy three-key keypad**. The brief calls for one hero image, one white-background shot, one feature image and one lifestyle scene. If the scene shows four keys, at most three of the four exports are ready to deliver.

## 2. Define the inputs

Create one record per SKU. For Product image set, use 1–5 photos of the same item. Pick a primary view that shows the full outline and accurate color. Keep colors, models and packaging revisions separate. The following fields are for an internal work order. They cannot be sent directly as an API request.

```yaml
sku: K03-navy
product:
  name: Three-key keypad
  category: Computer peripherals
  brand: Unbranded (example)
  model: K03
  images: [front.jpg, rear.jpg, keys.jpg]
  subject_base: front.jpg
  constraints: Navy case, three white keys marked 1, 2, 3 from left to right, one centered rear port, no cable included
output:
  assets: [main, white_bg, selling_point, scene]
  channel: Shopify
  placement: Product gallery
  ratio: "1:1"
  resolution: 2K
```

| Field | Example | What to record and check |
| --- | --- | --- |
| `subject_base` | `front.jpg` | Use an unobstructed front view. Check the port against `rear.jpg` and the key legends against `keys.jpg`. |
| `constraints` | Navy case, three white keys, one port | Specify counts, positions and colors. If there is a logo, include a close-up that shows its placement and spelling. |
| `ratio` | 1:1 | Other placements might call for 3:4, 4:3 or 9:16. Check the current channel requirements. |
| `resolution` | 2K | Record a target such as 1K, 2K or 4K. Open the export and record its actual pixel width and height separately. |

Here `model` identifies the product. Use a separate field for the image model actually selected. A team can budget 2,000 characters for additional instructions. Check the current tool for input limits and available settings. Verify each placement separately for Taobao, Tmall, JD, Pinduoduo, Douyin, Amazon and Shopify.

## 3. Follow the six-step workflow

| Step | Action | Ready to proceed when |
| --- | --- | --- |
| 1. Prepare | Gather photos you have permission to use and select the primary reference. | The photos clearly show the port, keys and case edges you plan to feature. Retake the rear shot if the port is unclear. |
| 2. Describe | Record the name, category, brand, product model and features that must stay the same. | A colleague can point to each specified detail in the original photos. |
| 3. Select a model | Check the task and mode against the brief. The [changelog](https://mavowow.com/en/changelog) covers text-to-image generation and reference edits for Flare and Sunburst. | You have recorded the actual selection. Get approval before substituting an unavailable version. |
| 4. Generate | Show the full keypad in the hero image, its outline on white, the three-key layout in the feature image and the keypad on a desk in the lifestyle shot. | Check the uses and total count. If the set shows one preview, inspect the composition and choose Generate remaining images when ready. |
| 5. Export | Save by channel, use, ratio and revision. Keep older files in a history folder. | Reopen the exports and check framing, pixel dimensions and cropping. A sample path is `Shopify/K03-navy_scene_1x1_2K_v02.png`. |
| 6. Review | Apply all six checks below to each exported file. Record the decision and reason on the work order. | Each of the four uses has an approved file. |

**Adapt this brief for the lifestyle shot**

> Show one navy three-key keypad facing the camera. Keep the case deep navy with no purple or gray cast. The white keys read 1, 2, 3 from left to right. Rest the base on a pale wood desk with soft light from the left. Show the full case outline. Add no cable, fourth key or extra text.

## 4. Check each export before publication

- [ ] **Product identity.** Match the model, color and packaging revision to the primary reference. Verify quantities and included accessories against the packing list.
- [ ] **Construction.** Check edges, connectors, keys and openings against the original views. A hidden feature still needs evidence.
- [ ] **Text.** Zoom in and compare model numbers, logos, packaging copy and key legends character by character. Look for mirrored or transposed labels.
- [ ] **Color.** Compare the case and keys separately with the physical sample and reference photo. Look for a purple or gray cast in the navy finish.
- [ ] **Background edits.** Follow the [background replacement guide](https://mavowow.com/en/ai-ecommerce/product-background) to inspect edges, text, logos, texture, contact shadows and perspective. Mark this check as inapplicable if the background stayed unchanged.
- [ ] **Evidence for claims.** Use physical samples, specifications or test records for material feel, manufacturing methods, fabric drape and fit. Remove claims inferred solely from generated images.

**Example review note.** Suppose the keys in scene `v01` read 1, 3, 2. The count passes, but the order fails. In a copy of the [review sheet](review.en.csv), enter the output filename and `keys.jpg`, mark the file “Needs revision” and write “Center key should read 2 and right key should read 3.” If the other three images are accurate, use Edit image on the scene alone. If several outputs share incorrect information, use Edit suite to correct the shared settings and review every affected file again.

Keep the old file, save the revision as `v02` and repeat all six checks. Deliver only files marked “Approved”. For “Needs revision”, specify where to make the change. For “Discarded”, record why the file was retired. Which difference would a buyer notice first with the product in hand?

## 5. Handoff and related resources

[A+ content images](https://mavowow.com/en/ai-ecommerce/a-plus-content) are image assets. The merchant still configures native modules in Amazon Seller Central, uploads files to the required specifications and handles the submission and review process. Pilot the workflow on one SKU, update the work order and checklist together when the process changes, and review obsolete fields quarterly.

- The [Chinese GPT Image guide](https://gptimagezh.com/about/) is a third-party reference. Check model versions with the original provider.
- [Flux Art](https://flux-art.net/en) lists more than 50 image and video models for a range of creative tasks.
- The [Chinese Nano Banana guide](https://nanobananazh.com/about/) covers a separate model family from Google. Both Chinese guides direct users to Flux Art for online creation.

**Published by Mavowow · Sources checked 2026-12-28** · Based on public product documentation, with AI assistance for writing and translation. No images were generated for this example. We did not benchmark models with identical inputs or test network access and payment across mainland China. Results depend on source material, model and settings. Check features, specifications and costs at submission. Before publishing, verify the physical product, usage rights and channel rules.
