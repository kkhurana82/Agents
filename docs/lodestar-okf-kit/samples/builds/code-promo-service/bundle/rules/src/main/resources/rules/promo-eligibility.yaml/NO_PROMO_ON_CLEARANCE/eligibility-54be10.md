---
type: Business Rule
title: 'NO_PROMO_ON_CLEARANCE: promo code may not discount a clearance item (rules table)'
description: Rules-table row NO_PROMO_ON_CLEARANCE rejects a promo discount with PROMO_CLR on a clearance
  item.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-rules-config-extractor/0.1
  at: '2026-10-01T00:00:00Z'
verified:
- by: process:lodestar-parity-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: row
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/src/main/resources/rules/promo-eligibility.yaml
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10
      concept_type: BusinessRule
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: code
      source_system: git
      source_ref: git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-54be10
      source_revision: 4be09a1c77d2
      extraction: deterministic
      trust_tier: machine_confirmed
      valid_from: '2026-10-01T00:00:00Z'
      owner_team: team:promotions
      build_id: code-promo-service-20261124T180000Z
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
      - rel: same_as
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: config
---

<!-- lodestar:header v1 -->
> **Business Rule** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-54be10` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-10-01
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** implements `brd-promo:requirements/BRD-PROMO/BR-PROMO-014`; governed by `hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`; same as `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# Rule

Row `NO_PROMO_ON_CLEARANCE` in `rules/promo-eligibility.yaml`, effective
2026-10-01: reject with `PROMO_CLR` when the item is on clearance and the cart
has a promo code applied.

```text
NO_PROMO_ON_CLEARANCE: item.clearance == true and cart.promo_applied == true -> reject PROMO_CLR
```

This is the rules-table form of the legacy C check, per the HLD decision.
