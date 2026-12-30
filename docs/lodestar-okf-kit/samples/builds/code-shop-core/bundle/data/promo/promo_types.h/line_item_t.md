---
type: Data Entity
title: line_item_t cart line record
description: Cart line record used by the promotions code; the ITEM_FLAG_CLEARANCE bit in flags marks
  a clearance item.
tags:
- clearance
status: stable
generated:
  by: lodestar-c-extractor/0.4
  at: '2026-09-14T08:00:00Z'
verified:
- by: process:lodestar-rule-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: hdr
  resource: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/promo_types.h
  title: promo/promo_types.h
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-shop-core:data/promo/promo_types.h/line_item_t
      concept_type: DataEntity
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:shop-core:promo/promo_types.h#line_item_t
      source_revision: 9c1e2f7a4b0d
      source_url: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/promo_types.h
      extraction: deterministic
      trust_tier: machine_confirmed
      valid_from: '2026-09-14T08:00:00Z'
      owner_team: team:promotions
      build_id: code-shop-core-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - term:clearance-item
---

<!-- lodestar:header v1 -->
> **Data Entity** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:shop-core:promo/promo_types.h#line_item_t` @ `9c1e2f7a4b0d` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-09-14
> **Also about:** `term:clearance-item`
<!-- /lodestar:header -->

# Schema

| Field | Type | Meaning |
|---|---|---|
| sku | char[16] | Item SKU |
| qty | int | Quantity in the cart |
| flags | unsigned short | ITEM_FLAG_* bits; ITEM_FLAG_CLEARANCE marks a clearance item |
