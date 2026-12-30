---
type: Change
title: 'PROMO-401: Show promo-excluded items in the cart'
description: The cart marks items a promo code does not discount.
tags:
- promo-eligibility
status: stable
generated:
  by: lodestar-jira-adapter/0.3
  at: '2026-10-02T11:20:00Z'
sources:
- id: promo-401
  resource: https://jira.example.com/browse/PROMO-401
  title: PROMO-401
- id: promo-402
  resource: https://jira.example.com/browse/PROMO-402
  title: PROMO-402 Mark clearance items as promo-excluded in the cart
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: jira-promo:changes/PROMO-401
      concept_type: Change
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: jira
      source_system: jira
      source_ref: jira:PROMO-401
      source_revision: '2026-10-02T11:20:00Z'
      source_url: https://jira.example.com/browse/PROMO-401
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-10-02T11:20:00Z'
      owner_team: team:promotions
      build_id: jira-promo-20261124T180000Z
      profile: jira@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      relations: []
    acme-lodestar.us-central1.lodestar-change:
      change_status: done
      release: '2026.09'
---

<!-- lodestar:header v1 -->
> **Change** · order-management › system:storefront › component:storefront.promotions
> **Source:** `jira:PROMO-401` @ `2026-10-02T11:20:00Z` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-02
> **Also about:** `capability:promo-eligibility`
<!-- /lodestar:header -->

# Change

The cart marks items a promo code does not discount.

# Work items

* PROMO-402 (Story): Mark clearance items as promo-excluded in the cart
