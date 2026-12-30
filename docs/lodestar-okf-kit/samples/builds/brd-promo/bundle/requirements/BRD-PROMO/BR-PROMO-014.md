---
type: Requirement
title: 'BR-PROMO-014: no promo code discount on a clearance item'
description: The system shall not apply a promo code discount to a clearance item.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-brd-adapter/0.3
  at: '2026-03-02T00:00:00Z'
verified:
- by: human:ba-signoff
  at: '2026-03-05T09:00:00Z'
sources:
- id: brd
  resource: https://wiki.example.com/display/BRD/BRD-PROMO
  title: BRD-PROMO Promotions
  author: team:promo-product
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: brd-promo:requirements/BRD-PROMO/BR-PROMO-014
      concept_type: Requirement
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: brd
      source_system: confluence
      source_ref: brd:BRD-PROMO#BR-PROMO-014
      source_revision: v12
      source_url: https://wiki.example.com/display/BRD/BRD-PROMO
      extraction: template
      trust_tier: human_reviewed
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
      - rel: specifies
        target: brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276
    acme-lodestar.us-central1.lodestar-requirement:
      req_id: BR-PROMO-014
      req_kind: functional
      priority: must
      req_status: implemented
---

<!-- lodestar:header v1 -->
> **Requirement** · order-management › system:storefront › component:storefront.promotions
> **Source:** `brd:BRD-PROMO#BR-PROMO-014` @ `v12` · extraction: template
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-03-02
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** specifies `brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276`
<!-- /lodestar:header -->

# Requirement

The system shall not apply a promo code discount to a clearance item.[^brd]

| Priority | Status |
|---|---|
| Must | Implemented |

[^brd]: BRD-PROMO section 4, row BR-PROMO-014
