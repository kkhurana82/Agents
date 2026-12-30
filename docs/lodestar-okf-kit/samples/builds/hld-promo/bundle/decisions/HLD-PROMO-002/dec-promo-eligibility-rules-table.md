---
type: Decision
title: Promo eligibility rules move to a rules table
description: Promo eligibility checks become rows in the modernised promotions service's rules table;
  legacy C checks stay authoritative until cut-over.
tags:
- promo-eligibility
- modernisation
status: stable
generated:
  by: lodestar-hld-adapter/0.2
  at: '2026-08-20T00:00:00Z'
verified:
- by: human:arch-review-board
  at: '2026-08-21T10:00:00Z'
sources:
- id: hld
  resource: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
  title: HLD-PROMO-002 Promotions Modernisation
  author: team:shop-architecture
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
      concept_type: Decision
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: arch_doc
      source_system: git
      source_ref: hld:HLD-PROMO-002#dec-promo-eligibility-rules-table
      source_revision: a77d01c3e9f2
      source_url: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
      extraction: template
      trust_tier: human_reviewed
      valid_from: '2026-08-20T00:00:00Z'
      owner_team: team:shop-architecture
      build_id: hld-promo-20261124T180000Z
      profile: arch-doc@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
    acme-lodestar.us-central1.lodestar-decision:
      decision_status: accepted
      decided_on: '2026-08-20T00:00:00Z'
---

<!-- lodestar:header v1 -->
> **Decision** · order-management › system:storefront › component:storefront.promotions
> **Source:** `hld:HLD-PROMO-002#dec-promo-eligibility-rules-table` @ `a77d01c3e9f2` · extraction: template
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-08-20
> **Also about:** `capability:promo-eligibility`
<!-- /lodestar:header -->

# Decision

Express promo eligibility rules as rows in the modernised promotions service's
rules table. Legacy C checks stay authoritative until cut-over.[^hld]

# Context

Eligibility checks such as no-promo-on-clearance are hard-coded per C function,
so every change needs a release.

# Consequences

Rules become data with owners and effective dates. Every legacy rule needs a
one-to-one migration and a parity test.

[^hld]: HLD-PROMO-002, section dec-promo-eligibility-rules-table
