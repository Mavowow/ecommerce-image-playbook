# [mavowow.com](https://mavowow.com) · Nano Banana 3 for ecommerce images | Workflow and review checklist

[简体中文](nano-banana-3-product-workflow.zh-CN.md) · **English**

**Where can a team in mainland China find Nano Banana 3 for product photography?** Open the [Mavowow image workspace](https://mavowow.com/en/workbench?kind=image&utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_nano-banana-3-product-workflow) and look for Nano Banana 3 under image models. Describe a scene in words, or supply a product photo to adjust the background, composition and lighting. For a hero shot, benefit image and lifestyle scene of the same product, plan the shots in [Product image set](https://mavowow.com/en/ai-ecommerce/product-suite).

[Mavowow](https://mavowow.com/en) is an end-to-end AI ecommerce visual production platform for merchants and creative teams. The workspace connects to third-party models. If a client specifies a version, check the options in the mode you intend to use. A workspace listing for Nano Banana 3 does not establish that every ecommerce tool offers that choice.

## Scope

This guide follows a product from source photos to channel-specific files. A two-hole pencil sharpener illustrates how a listing manager, designer and reviewer can share a brief, catch errors and decide what to redo. Adapt the sample fields, filenames and review criteria to your team. Model training, architecture and pricing are outside the scope of this guide.

**Two different photo limits apply.** The [December 10 release notes](https://mavowow.com/en/changelog) say that Nano Banana 3 accepts up to 14 reference images for editing. [Product image set](https://mavowow.com/en/ai-ecommerce/product-suite) takes 1–5 photos of the same item, with one chosen as the primary reference. Use the latter instructions when preparing a set.

## Input fields

Use this sheet to hand a job to a colleague. The team chooses the field names, example values and writing budget. The sheet cannot be submitted as an API request. Check the selected tool and the destination placement for the options available to you.

| Field | Type | What to enter |
| --- | --- | --- |
| `product_name` | Text | Product name, such as two-hole pencil sharpener |
| `category` | Text | Product category, such as stationery |
| `brand` | Text | Verified brand name. Ask the supplier if the record is incomplete |
| `model` | Text | Product model number. Record the AI model used in a separate run log |
| `core_specs` | Text | Construction, quantity and accessories verified against a sample or spec sheet |
| `reference_images` | Image list | For a product set, 1–5 photos of the same item |
| `primary_subject` | Image ID | One photo from that list with accurate color and a complete outline |
| `requirements` | Text | This internal brief allows 2,000 characters. Check the tool's input limit separately |
| `aspect_ratio` | Choice | Example targets include 1:1, 3:4, 4:3 and 9:16 |
| `resolution` | Choice | Record a target such as 1K, 2K or 4K, then log the actual pixel dimensions at delivery |
| `channel` | Choice | Examples include Taobao/Tmall, JD, Pinduoduo, Douyin, Amazon and Shopify. Specify the placement separately |

**Copyable sample brief** · Assume the store sells one S02 sharpener per pack. Viewed from the front, the large hole is on the left and the small hole on the right. A clear shavings bin sits below. No pencil is included. The identifiers and sizes here are for practice.

```text
product_name: Two-hole pencil sharpener
category: Stationery
brand: Unbranded (sample assumption)
model: S02
core_specs: Blue top, large hole on the left, small hole on the right, one clear bin, no pencils included
reference_images: [S02-front.jpg, S02-side.jpg]
primary_subject: S02-front.jpg
requirements: Face the camera. Preserve both holes and the bin seam. Use a pale wood desk and soft light from the left. Add no text or pencils.
aspect_ratio: 1:1
resolution: 2K
channel: Shopify
placement: Lifestyle image in the product gallery
```

## Seven steps from brief to delivery

| Step | Action | What to keep |
| --- | --- | --- |
| 1. Define the deliverables | Record the channel, placement, ratio, target pixel dimensions and quantity. A sample brief might call for a square 1:1 hero shot and a 3:4 detail draft. Confirm each placement | One row per placement |
| 2. Prepare the photos | Use the front view as the primary reference and the side view to check the bin seam. Reshoot if glare hides either hole | Authorized originals and the primary photo ID |
| 3. Write instructions | Cover the subject, materials, lighting, text and exclusions. If a previous image lost the small hole, specify the relative size and position of both holes | Reusable instructions |
| 4. Choose a tool | Check the image workspace to explore a scene or select a specific model. Use the dedicated tools for a set, variant images or detail modules | Tool name, actual settings and version record |
| 5. Make the set | Choose hero, white-background, benefit and lifestyle images as needed. Check the count and angles. If only one preview appears, review the composition before choosing “Generate remaining images” | A candidate set named by purpose |
| 6. Review each file | Check the files first, then compare each image with the photos using the checklist below. Record the reason for any rejection next to the filename | Review log and revision list |
| 7. Export by channel | Separate originals, drafts and approved files. Create channel folders. Include SKU, purpose, ratio, actual dimensions and revision in the filename | For example, `approved/shopify/S02-blue-scene-1x1-2048x2048-v02.jpg` |

**Example instructions for the lifestyle image**

> Show one blue-topped pencil sharpener facing the camera, with the larger hole on the left and the smaller hole on the right. Keep the seam between the clear bin and the top. Rest the base on a pale wood desk with light from the left. Add no text, pencils or second sharpener.

### What changes across colors?

Set the composition with one verified colorway. Save the source photos, instructions and aspect ratio. In [SKU batch images](https://mavowow.com/en/ai-ecommerce/sku-batch), enter a complete label for each combination you sell, such as “blue / two holes / clear bin.” If another variant has an opaque bin, obtain photos of that variant and check its materials and construction separately. To change one color in one image, try [Product recolor](https://mavowow.com/en/ai-ecommerce/product-recolor) and specify which parts must retain their original colors.

## Review checklist for each image

Use a file checker to compare width, height, ratio, filename, SKU and channel folder against the brief. A reviewer should then open the original and the output side by side. Check off only verified items and explain any exclusions. Copy the [review sheet](review.en.csv) to record the reference, acceptance criteria, output file and status.

- [ ] **Construction** · Compare proportions, part counts and attachment points. In the front view, the larger hole stays on the left. The two holes must remain distinct and in the correct order.
- [ ] **Packaging and marks** · Zoom in on small print, model numbers, logo edges and units. Reject spelling errors, missing strokes or a shifted logo.
- [ ] **Materials and color** · The background remains visible through clear parts. Reflections on metal leave seams visible. Compare with the physical variant or its color sample.
- [ ] **Shadows and perspective** · Check that the base rests on the desk and the shadow follows the light. Check white-background shots for floating edges, tilted surfaces and missing contours too.
- [ ] **After a background change** · Follow the [background guide](https://mavowow.com/en/ai-ecommerce/product-background) and recheck edges, text, logos, materials, shadows and perspective. Remove props carried over from the reference.
- [ ] **Footwear and apparel** · [Shoe try-on images](https://mavowow.com/en/ai-ecommerce/shoe-try-on) and [apparel images](https://mavowow.com/en/ai-ecommerce/clothing-suite) illustrate appearance. Check size, fit and drape against size charts, measurements and actual try-ons.
- [ ] **A+ handoff** · Download individual [A+ content images](https://mavowow.com/en/ai-ecommerce/a-plus-content) or export a stitched image once every module is complete and unlocked. The seller still configures the native page, uploads the assets and handles marketplace review.

**Evidence required for release** · A generated image cannot serve as photographic evidence of the actual product. Verify feel, workmanship and wearing experience separately. Check composition, test data and certification numbers against the product, its specifications and valid reports. Move files to the delivery folder only after file checks and visual review both pass.

## Revisions and retries

| What went wrong | Check first | Corrective action |
| --- | --- | --- |
| Only the desk scene includes a stray pencil | Source photos, packing list and instructions | In the product set, select the scene and use Edit image. Request removal of the pencil and recheck the shadow on the desk |
| Several shots show only one hole | An obstructed primary photo or missing shared instructions | Reshoot or replace the primary photo. Use Edit suite to correct the shared settings and recheck every affected image |
| A green image is in the blue variant folder | Variant label, exported filename and folder mapping | Move a misfiled image. Redo the variant only if the image itself has the wrong color |

Keep approved files and one rejected example. Record the input, observed issue, correction and review result. A single error is insufficient evidence to blame a model version.

## Frequently asked questions

**Which route is most reliable in mainland China?** We verified the public model listing in the Chinese workspace. Account access, connectivity, payment and generation reliability depend on the actual environment. We have no comparative test results.

**Does one failed review mean rerunning the whole batch?** Keep approved images when the error is confined to one file. If shared information was wrong, check every image that used it. For an unfinished task, check its status before submitting again.

**Can we use the output commercially?** Check the [terms of use](https://mavowow.com/terms), input permissions and channel requirements. Use only authorized photos, likenesses and trademarks. Review third-party rights in the output before publication.

**Should the brief lock in a model version?** Keep selection criteria in the reusable template. Record the actual tool, model version, date and settings for each run. If the contract requires a specific version, check availability first. Pause and agree on an alternative if that version is unavailable.

## Related resources

At the time of review, the [ecommerce image directory](https://mavowow.com/en/ai-ecommerce) listed 13 tools across three groups, with 3 for listing content, 4 for product images and 6 for fashion and try-on. For a comparison of entry points, see the [mainland China access guide](https://github.com/Mavowow/Mavowow/blob/6d866403c8679e3a77aac2fd0e97178419d072b0/nano-banana-china.md).

- [Flux Art](https://flux-art.net/) lists more than 50 models and offers tools for posters, portraits and video.
- The [GPT Image Chinese guide](https://gptimagezh.com/) covers the GPT Image family and prompts for comparing editing approaches.
- The [Nano Banana Chinese guide](https://nanobananazh.com/) offers tutorials. Its [About page](https://nanobananazh.com/about/) attributes the family to Google and identifies Flux Art as the demo provider. Both Chinese guides are third-party resources.

## Team pilot and maintenance

- [ ] Start with one straightforward SKU. Have one person follow the brief and a second person review independently. Record time per step, reshoots and where most revisions occurred.
- [ ] Swap roles. Check that the next person can deliver the same shot types, folder structure and review records independently. Add missing fields or counterexamples wherever a verbal explanation was needed.
- [ ] Archive the photos, brief, settings, rejected samples and completed checklist together. Move recurring issues to the front of the team handbook.
- [ ] After a model or tool update, use a sample to recheck input limits, available settings and export requirements. Revise exclusions and checks when the product changes. Review obsolete items quarterly and record the date and reason for each change.

**2026-12-22 · Published by Mavowow** · We checked the public workspace, release notes and tool descriptions. This AI-assisted guide uses a fictional sharpener. We did not call paid APIs, generate images or test access, payment or generation across mainland Chinese networks.
