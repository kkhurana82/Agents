---
type: Business Rule
title: Promo code may not discount a clearance item
description: check_clearance_promo rejects a promo discount (PROMO_REJ_CLEARANCE) on a cart line marked
  as clearance.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-c-extractor/0.4
  at: '2026-09-14T08:00:00Z'
verified:
- by: process:lodestar-rule-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: code
  resource: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c#L9-L16
  title: promo/clearance_rules.c
  last_modified: '2026-09-14T08:00:00Z'
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
      concept_type: BusinessRule
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: code
      source_system: git
      source_ref: git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-445e04
      source_revision: 9c1e2f7a4b0d
      source_url: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c#L9-L16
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
      - capability:promo-eligibility
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: implements
        target: brd-promo:requirements/BRD-PROMO/BR-PROMO-014
      - rel: governed_by
        target: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: code
---

<!-- lodestar:header v1 -->
> **Business Rule** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-445e04` @ `9c1e2f7a4b0d` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-09-14
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** implements `brd-promo:requirements/BRD-PROMO/BR-PROMO-014`; governed by `hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`
<!-- /lodestar:header -->

# Rule

If the cart line has `ITEM_FLAG_CLEARANCE` set and the cart has a promo code
applied, the discount on that line is rejected with `PROMO_REJ_CLEARANCE` (41).[^code]

# Condition

```c
item->flags & ITEM_FLAG_CLEARANCE && cart->promo_applied
```

# Where it runs

`check_clearance_promo()` in `promo/clearance_rules.c`, part of
[the clearance rules module](/modules/promo/clearance_rules.c.md).

[^code]: promo/clearance_rules.c lines 9-16 at 9c1e2f7
