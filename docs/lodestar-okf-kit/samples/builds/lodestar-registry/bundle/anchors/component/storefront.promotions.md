---
type: Component
title: Promotions
description: Applies promo codes to carts, enforcing promo eligibility rules.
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
      concept_id: lodestar-registry:anchors/component/storefront.promotions
      concept_type: Component
      lifecycle: stable
      domain: order-management
      source_kind: registry
      source_system: git
      source_ref: registry:component:storefront.promotions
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
> **Component** · order-management
> **Source:** `registry:component:storefront.promotions` @ `reg-v1.0` · extraction: human
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-07-01
<!-- /lodestar:header -->

# Promotions

Applies promo codes to carts, enforcing promo eligibility rules.

**Also known as:** `promotions`, `promo`, `promo-service`, `Promotions`
