---
type: Design
title: Promo eligibility evaluation in the promotions service
description: The promotions service evaluates active eligibility rules per cart line and returns the first
  reject reason.
tags:
- promo-eligibility
status: stable
generated:
  by: lodestar-hld-adapter/0.2
  at: '2026-08-20T00:00:00Z'
sources:
- id: hld
  resource: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
  title: HLD-PROMO-002 Promotions Modernisation
  author: team:shop-architecture
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: hld-promo:designs/HLD-PROMO-002/des-promo-eligibility-service
      concept_type: Design
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: arch_doc
      source_system: git
      source_ref: hld:HLD-PROMO-002#des-promo-eligibility-service
      source_revision: a77d01c3e9f2
      source_url: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
      extraction: template
      trust_tier: unverified
      valid_from: '2026-08-20T00:00:00Z'
      owner_team: team:shop-architecture
      build_id: hld-promo-20261124T180000Z
      profile: arch-doc@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      relations:
      - rel: governed_by
        target: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
      - rel: describes
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
---

<!-- lodestar:header v1 -->
> **Design** · order-management › system:storefront › component:storefront.promotions
> **Source:** `hld:HLD-PROMO-002#des-promo-eligibility-service` @ `a77d01c3e9f2` · extraction: template
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-08-20
> **Also about:** `capability:promo-eligibility`
> **Relations:** governed by `hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`; describes `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# Design

The promotions service loads active rules for the store, evaluates them per
cart line and returns the first reject reason. Clearance and category rules
run before price-threshold rules.
