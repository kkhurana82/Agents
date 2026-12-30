---
type: Interface
title: promo-applied event (publishPromoApplied)
description: Event published to Pub/Sub topic promo-applied after a promo code is applied.
status: stable
generated:
  by: lodestar-java-extractor/0.1
  at: '2026-10-01T00:00:00Z'
sources:
- id: src
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/src/main/java/com/example/promo/PromoService.java
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:interfaces/src/main/java/com/example/promo/PromoService.java/publishPromoApplied
      concept_type: Interface
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:promo-service:src/main/java/com/example/promo/PromoService.java#publishPromoApplied
      source_revision: 4be09a1c77d2
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-10-01T00:00:00Z'
      owner_team: team:promotions
      build_id: code-promo-service-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      relations:
      - rel: provisioned_by
        target: code-promo-service:infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied
    acme-lodestar.us-central1.lodestar-interface:
      protocol: pubsub
      direction: outbound
---

<!-- lodestar:header v1 -->
> **Interface** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:src/main/java/com/example/promo/PromoService.java#publishPromoApplied` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-01
> **Relations:** provisioned by `code-promo-service:infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied`
<!-- /lodestar:header -->

# Contract

Published by `PromoService.applyPromo()` after a promo code is applied.
