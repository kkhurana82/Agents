---
type: Business Rule
title: Promo discount rejected on a clearance item (as stated in BR-PROMO-014)
description: 'Business rule extracted from BR-PROMO-014: reject a promo code discount on a clearance item.'
tags:
- promo-eligibility
- clearance
- promo-code
status: draft
generated:
  by: lodestar-brd-adapter/0.3+gemini-2.5-pro
  at: '2026-11-24T18:00:00Z'
sources:
- id: brd
  resource: https://wiki.example.com/display/BRD/BRD-PROMO
  title: BRD-PROMO Promotions
  author: team:promo-product
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276
      concept_type: BusinessRule
      lifecycle: draft
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: brd
      source_system: confluence
      source_ref: brd:BRD-PROMO#BR-PROMO-014/eligibility-631276
      source_revision: v12
      source_url: https://wiki.example.com/display/BRD/BRD-PROMO
      extraction: llm
      confidence: 0.91
      trust_tier: unverified
      valid_from: '2026-03-02T00:00:00Z'
      owner_team: team:promo-product
      build_id: brd-promo-20261124T180000Z
      profile: brd@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: same_as
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: unknown
---

<!-- lodestar:header v1 -->
> **Business Rule** · order-management › system:storefront › component:storefront.promotions
> **Source:** `brd:BRD-PROMO#BR-PROMO-014/eligibility-631276` @ `v12` · extraction: llm (0.91)
> **Trust:** unverified · **Status:** draft · **Valid from:** 2026-03-02
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** same as `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# Rule

Reject a promo code discount on a clearance item.

```text
clearance(item) and promo_applied(cart) => reject
```
