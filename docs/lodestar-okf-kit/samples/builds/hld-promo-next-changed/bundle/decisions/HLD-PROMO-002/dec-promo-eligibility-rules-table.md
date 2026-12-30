---
type: Decision
title: Promo eligibility rules move to a rules table
description: Promo eligibility checks become rows in the modernised promotions service's rules table;
  legacy C checks are retired on 2027-03-31.
tags:
- promo-eligibility
- modernisation
status: stable
generated:
  by: lodestar-hld-adapter/0.2
  at: '2026-11-25T05:40:00Z'
verified:
- by: human:arch-review-board
  at: '2026-08-21T10:00:00Z'
sources:
- id: hld
  resource: https://git.example.com/arch-docs/blob/b81f2e0/HLD-PROMO-002.adoc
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
      source_revision: b81f2e0d44aa
      source_url: https://git.example.com/arch-docs/blob/b81f2e0/HLD-PROMO-002.adoc
      extraction: template
      trust_tier: unverified
      valid_from: '2026-08-20T00:00:00Z'
      owner_team: team:shop-architecture
      build_id: hld-promo-20261125T060000Z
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
> **Source:** `hld:HLD-PROMO-002#dec-promo-eligibility-rules-table` @ `b81f2e0d44aa` · extraction: template
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-08-20
> **Also about:** `capability:promo-eligibility`
<!-- /lodestar:header -->

# Decision

Express promo eligibility rules as rows in the modernised promotions service's
rules table. Legacy C checks are retired on 2027-03-31.[^hld]

# Context

Eligibility checks such as no-promo-on-clearance are hard-coded per C function,
so every change needs a release.

# Consequences

Rules become data with owners and effective dates. Every legacy rule needs a
one-to-one migration and a parity test.

[^hld]: HLD-PROMO-002, section dec-promo-eligibility-rules-table
