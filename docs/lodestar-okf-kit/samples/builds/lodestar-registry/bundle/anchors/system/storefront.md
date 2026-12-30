---
type: System
title: Storefront
description: The system that runs the online shop's catalogue, cart, promotions and checkout.
status: stable
generated:
  by: human:registry-owners
  at: '2026-07-01T00:00:00Z'
verified:
- by: human:registry-owners
  at: '2026-07-01T00:00:00Z'
sources:
- id: reg
  resource: anchors/registry.yaml
  title: Lodestar anchor registry
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: lodestar-registry:anchors/system/storefront
      concept_type: System
      lifecycle: stable
      domain: order-management
      source_kind: registry
      source_system: git
      source_ref: registry:system:storefront
      source_revision: reg-v1.0
      extraction: human
      trust_tier: human_reviewed
      valid_from: '2026-07-01T00:00:00Z'
      owner_team: team:lodestar-registry
      build_id: lodestar-registry-20261124T180000Z
      profile: registry@1
      ontology_version: '1.1'
---

<!-- lodestar:header v1 -->
> **System** · order-management
> **Source:** `registry:system:storefront` @ `reg-v1.0` · extraction: human
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-07-01
<!-- /lodestar:header -->

# Storefront

The system that runs the online shop's catalogue, cart, promotions and checkout.

**Also known as:** `storefront`, `shop-core`, `SHOPOPS`, `PROMO`
