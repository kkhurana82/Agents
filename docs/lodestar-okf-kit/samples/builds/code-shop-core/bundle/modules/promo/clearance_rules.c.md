---
type: Module
title: promo/clearance_rules.c
description: Clearance-related promo eligibility checks called when a promo code is applied.
tags:
- promo-eligibility
- clearance
status: stable
generated:
  by: lodestar-c-extractor/0.4
  at: '2026-09-14T08:00:00Z'
verified:
- by: process:lodestar-rule-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: code
  resource: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c
  title: promo/clearance_rules.c
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-shop-core:modules/promo/clearance_rules.c
      concept_type: Module
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:shop-core:promo/clearance_rules.c
      source_revision: 9c1e2f7a4b0d
      source_url: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c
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
      relations:
      - rel: enforces
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
      - rel: reads
        target: code-shop-core:data/promo/promo_types.h/line_item_t
    acme-lodestar.us-central1.lodestar-module:
      language: c
      module_kind: program
---

<!-- lodestar:header v1 -->
> **Module** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:shop-core:promo/clearance_rules.c` @ `9c1e2f7a4b0d` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-09-14
> **Also about:** `term:clearance-item`
> **Relations:** enforces `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`; reads `code-shop-core:data/promo/promo_types.h/line_item_t`
<!-- /lodestar:header -->

# Purpose

Holds clearance-related promo eligibility checks. Applying a promo code calls
`check_clearance_promo()` for each cart line before the discount is committed.

# Functions

* `check_clearance_promo(cart, item)` - rejects a promo discount on clearance items.
