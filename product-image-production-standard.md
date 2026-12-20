# [mavowow.com](https://mavowow.com) · Ecommerce product image production standard | Which tools do you need for an AI product shoot?

[简体中文](product-image-production-standard.zh-CN.md) · **English**

> Production standard · v1.0 · Effective 2026-12-08 · Product information checked 2026-12-20  
> For ecommerce creative teams, store operators and external production partners

This standard covers still images made from real product photos for ecommerce listings. Use product image sets for the hero shot, feature highlights and lifestyle scenes. Use bulk SKU images when shoppers need to distinguish colors or styles. Use A+ detail images for individual product page modules. Every deliverable must be traceable to a source photo, a version and a review record.

Mavowow is an end-to-end AI ecommerce visual production platform for merchants and creative teams. This project uses one brief across these tasks. Fill in the fields shown by each tool. [Mavowow tools](https://mavowow.com/en) · [Choosing a tool](#9-choosing-a-tool)

## 1. Purpose and scope

Imagine two operators preparing images of the same cup. One shot on white has a blue cast and the other looks yellow. An external designer sends a detail image that omits the dimensions. To find the cause, identify the source photo and specification sheet behind each set, then check who verified the color and measurements. The steps below cover intake, the brief, production, review and archiving.

### 1.1 In scope

- Fill gaps in an existing shoot with white-background images, lifestyle scenes, feature highlights, variant images and product detail modules.
- Target channels include Taobao, Tmall, JD.com, Pinduoduo, Douyin, Amazon and Shopify.
- Supply 1–5 original photos of the same product, its name, category, brand, model and key specifications. The project brief allows up to 2,000 characters for additional instructions.
- Common aspect ratios are 1:1, 3:4, 4:3 and 9:16. Filenames can indicate 1K, 2K or 4K. See section 4 for delivery requirements.

These are project conventions. Check the options in each tool when you submit a job and verify the destination channel’s requirements separately. At intake, check that the outline and essential parts are visible. Photograph any missing angles before proceeding.

### 1.2 Out of scope

- **Photography.** Start with genuine photos. If the source is inadequate, reshoot it. Never infer the product’s construction from a generated image.
- **Store management.** The merchant enters product data, publishes the listing and handles platform review.
- **Native Amazon A+ pages.** [A+ detail images](https://mavowow.com/en/ai-ecommerce/a-plus-content) provide visual assets. The merchant configures native modules in Seller Central, uploads the files and completes the review process.
- **Evidence of materials or workmanship.** Generated images alone cannot establish texture, construction quality, drape or fit.
- **Legal review.** This checklist flags model releases, likeness rights and trademark permissions. The team responsible for permissions reviews the documents.

For example, check the model’s specifications and test report before claiming that a cup retains heat. Steam in a product image cannot substantiate that claim.

## 2. Folder structure

```text
visual/
├── products/
│   └── {sku}/
│       ├── 00-source/      # Original photos, read-only after intake
│       ├── 01-white/       # White-background images
│       ├── 02-main/        # Hero images and feature highlights
│       ├── 03-scene/       # Lifestyle scenes
│       ├── 04-detail/      # Product detail modules
│       ├── 05-sku/         # Size, style and color variants
│       └── meta/
│           ├── input.yaml  # Production brief
│           └── review.md   # Review record
├── presets/                # Aspect ratios and settings
└── archive/                # Retired listing assets
```

Make `00-source` read-only after intake. Never save generated files there. Keep the two most recent published versions in the archive. Apply the team’s retention policy to older versions.

Organizing files by placement helps operators locate a white-background image, a scene or a detail module. Keeping original photos separate gives reviewers a stable reference for revisions.

```mermaid
flowchart LR
  A["One SKU"] --> B["00-source · Originals, read-only"]
  A --> C["01-white · White background"]
  A --> D["02-main · Hero and features"]
  A --> E["03-scene · Lifestyle"]
  A --> F["04-detail · Detail modules"]
  A --> G["05-sku · Variants"]
  A --> H["meta · Brief and review"]
```

## 3. File naming

```text
{sku}_{use}_{ratio}_{resolution}_{version}_{yyyymmdd}.{ext}

SKU-1042_white_1x1_2k_v03_20261025.jpg
SKU-1042_scene_4x3_2k_v03_20261025_desk.jpg
use: white | main | scene | detail | sku
ratio: 1x1 | 3x4 | 4x3 | 9x16
resolution: 1k | 2k | 4k
version: start at v01 and increment for each revision
```

- Before the extension, use only ASCII letters, digits, hyphens and underscores. Avoid spaces and parentheses.
- Increase the version for every revision. Keep earlier versions intact.
- For scenes, append a scene code after the date and before the extension. Examples include `desk`, `shelf`, `outdoor` and `bag`.
- Submit `meta/input.yaml` with the batch.

Search for `SKU-1042` to locate the product, then check the scene code and version to distinguish the desk and outdoor shots. Similar thumbnails can hide differences between revisions.

## 4. Aspect ratios and resolution

The table lists this project’s delivery presets. Channel names illustrate possible placements. Check the current dimensions and content rules for each destination before submitting.

| Use | Aspect ratio | Resolution | Example placement or channel |
| --- | --- | --- | --- |
| Hero or main image | 1:1 | 2K | Taobao, Tmall, JD.com, Shopify |
| Portrait main image | 3:4 | 2K | Douyin |
| Lifestyle scene | 4:3 or 9:16 | 2K | Product pages and editorial placements |
| Product detail module | Tall portrait | 2K | Product detail pages |
| Material or detail close-up | As needed | 4K | Detail pages and A+ assets |
| Campaign banner | Per channel | 2K | Campaign landing pages |

List every aspect ratio for one SKU on the same work order. Reserve 1K for drafts, deliver at 2K or higher and use 4K for close-ups. Compare versions to check how much of each frame the product occupies.

Plan the crop and margins first. If a tool requires separate runs for different formats, start each run from the original. Repeatedly cropping an earlier export can change the product’s scale and margins.

## 5. Input fields

The following fields belong to the team’s `meta/input.yaml`. Check each tool for its current required inputs.

| Field | Required | Instructions |
| --- | --- | --- |
| sku | Yes | Match the folder and filenames. |
| Photos | Yes | Supply 1–5 original photos of the product. Avoid copies compressed by messaging apps. |
| Name, category, brand and model | Yes | Match the store’s product record. |
| Key specifications | Yes | Include dimensions, capacity, material, color and accessory count. |
| Additional instructions | No | Use up to 2,000 characters in the brief to identify physical features that must stay unchanged. |

Keep additional instructions to three to five short items, one constraint per item. For example, preserve the cup’s original color, keep the printed capacity unchanged and retain the mark on the lid.

Check pixel dimensions and file size at intake. A compressed thumbnail can obscure the edges of a print, fine measurement marks or reflections on metal.

## 6. Production workflow

1. **Collect the photos.** Inspect 1–5 originals of the same product. Check for front, side, interior and detail views as required for each placement.
2. **Create the folders.** Write `input.yaml` and specify the target channels and ratios.
3. **Prepare the image on white.** Set margins and shadow direction, then refine the cutout and edges.
4. **Build the image set.** Choose a reference with accurate color and a complete outline. Plan the hero shot, feature highlights and scenes on one work order to keep the style consistent. For variant selectors, describe one complete variant per row.
5. **Create the detail modules.** Use verified information for dimension comparisons, material close-ups, capacity illustrations and packing lists.
6. **Review each image.** Work through section 7.
7. **Submit the files.** Complete section 8, store the files and record the review in `review.md`.

A white background makes errors in the outline or construction easier to spot. Check that image first so the same error does not spread across the image set and detail modules.

```mermaid
flowchart TD
  A["1 Collect photos"] --> B["2 Set up folders and brief"] --> C["3 Prepare the image on white"]
  C --> D["4 Build the set"] --> E["5 Create detail modules"] --> F{"6 Review"}
  F -->|Pass| G["7 Submit and log the version"]
  F -->|Fail| H["Correct the relevant step"]
  H --> F
```

## 7. Image review checklist

```markdown
- [ ] Color matches the physical product or color card and stays consistent across hero and detail images.
- [ ] Construction matches the item, including layers, handles, hardware and the number of accessories.
- [ ] Packaging text, capacity, model and instructions are legible, correctly spelled and free of merged letters.
- [ ] The logo has all its strokes, sits in the right place and retains its proportions.
- [ ] Cutout edges are clean, with no background spill or gray cast on transparent parts.
- [ ] Shadows point in a consistent direction and horizontal features such as cabinet edges stay level.
- [ ] The product occupies a consistent share of the frame across crops.
- [ ] The file follows channel rules and contains no prohibited badges or watermarks.
```

After replacing a background, recheck the edges, text, logo, materials, shadows and perspective. Compare the hero, detail and white-background images side by side. Pay particular attention to color shifts and shadow direction.

The reviewer signs `review.md`. Copy the [review sheet](review.en.csv), enter one row per deliverable and put the source filename in the **Reference** column.

```mermaid
flowchart LR
  A["Review"] --> B["Product accuracy"]
  A --> C["Image quality"]
  A --> D["Channel requirements"]
  B --> E["Color · Construction · Text · Logo"]
  C --> F["Edges · Shadows and perspective"]
  D --> G["Aspect ratio · Channel rules"]
```

## 8. Pre-submission checks

In this example, `true` shows the condition required to pass. Record each result after checking it. Leave unchecked items pending.

```yaml
pre_submit:
  files:
    naming_matches_pattern: true
    source_dir_untouched: true
    input_yaml_present: true
  content:
    color_verified: true
    structure_matches_spec: true
    text_and_logo_legible: true
    edges_clean: true
    perspective_checked: true
  compliance:
    no_exaggerated_wording: true   # Avoid exaggerated claims
    no_extra_accessories: true     # Do not imply missing features or extras are included
    portrait_and_trademark_authorized: true
  review:
    reviewer: ""
    reviewed_at: ""
    version: ""
```

If any item is `false` or still pending, return to the relevant production step. Record the reviewer, review time and version before submitting.

If a scene implies that a separately sold cup sleeve comes in the box, set `no_extra_accessories` to `false`. Correct the image and check it again against the actual packing list.

## 9. Choosing a tool

This project uses Mavowow for product images. Choose the tool by deliverable. The store handles uploads, review and publication.

| Task | Tools | What to check |
| --- | --- | --- |
| Listing assets | [Product image sets](https://mavowow.com/en/ai-ecommerce/product-suite?utm_source=github&utm_medium=referral&utm_campaign=developer_resources&utm_content=playbook_production-standard), [A+ detail images](https://mavowow.com/en/ai-ecommerce/a-plus-content), [bulk SKU images](https://mavowow.com/en/ai-ecommerce/sku-batch) | Distinguish multiple views of one item from selector images for different styles and colors. |
| Product photo editing | [Reference layouts](https://mavowow.com/en/ai-ecommerce/reference-clone), [retouching](https://mavowow.com/en/ai-ecommerce/product-retouch), [recoloring](https://mavowow.com/en/ai-ecommerce/product-recolor), [background changes](https://mavowow.com/en/ai-ecommerce/product-background) | Check construction, color, branding and accessories against the item. |
| Apparel and accessories | [Apparel image sets](https://mavowow.com/en/ai-ecommerce/clothing-suite), virtual garment and accessory try-on, model pose changes, face swaps and [shoe try-on](https://mavowow.com/en/ai-ecommerce/shoe-try-on) | Verify the style, accompanying items and permission to use model images. |

The project also lists Flux Art as an optional way to compare texture rendering. Store comparison drafts separately. Review final images against the same original photos and specifications.

For video, check the selected model’s duration, aspect ratio and reference options in the [video workspace](https://mavowow.com/en/workbench?kind=video). This standard covers acceptance of still images only.

## 10. Versions and changes

- v1.0 (2026-12-08) introduced the folder structure, file naming rules, ratios and review checklist.
- Describe the scope of each change in the commit message. If naming, ratios or review criteria change, recheck all existing SKUs.
- Document the image requirements for a new channel before starting production for it.

List affected deliverables with each revision. Recheck each one before reusing an existing image.

## 11. Known limitations

Reshoot inadequate sources, compare questionable product details with the physical item and recheck channel rules when they change. This standard helps teams trace each delivery. Results still depend on the source material, model and settings.

Before publishing, verify construction, colors, text, specifications, usage rights and the target channel’s requirements. Check the relevant platform’s current pages for pricing, features and specifications.

Published by Mavowow · Chinese and English product information checked on 2026-12-20 · AI-assisted editing and translation. No quantitative comparison using identical images and prompts was performed.
