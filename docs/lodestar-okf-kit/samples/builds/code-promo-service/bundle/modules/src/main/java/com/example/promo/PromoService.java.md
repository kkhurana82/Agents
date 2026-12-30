---
type: Module
title: PromoService (promotions service)
description: Spring service that evaluates the promo rules table and publishes promo-applied events.
tags:
- promo-eligibility
status: stable
generated:
  by: lodestar-java-extractor/0.1
  at: '2026-10-01T00:00:00Z'
verified:
- by: process:lodestar-parity-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: src
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/src/main/java/com/example/promo/PromoService.java
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:modules/src/main/java/com/example/promo/PromoService.java
      concept_type: Module
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:promo-service:src/main/java/com/example/promo/PromoService.java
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
      relations:
      - rel: enforces
        target: code-promo-service:rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10
      - rel: exposes
        target: code-promo-service:interfaces/api/promo-api.yaml/applyPromo
      - rel: calls
        target: code-promo-service:interfaces/src/main/java/com/example/promo/PromoService.java/publishPromoApplied
    acme-lodestar.us-central1.lodestar-module:
      language: java
      module_kind: service
---

<!-- lodestar:header v1 -->
> **Module** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:src/main/java/com/example/promo/PromoService.java` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-10-01
> **Also about:** `capability:promo-eligibility`
> **Relations:** enforces `code-promo-service:rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10`; exposes `code-promo-service:interfaces/api/promo-api.yaml/applyPromo`; calls `code-promo-service:interfaces/src/main/java/com/example/promo/PromoService.java/publishPromoApplied`
<!-- /lodestar:header -->

# Purpose

`applyPromo()` asks the rules table for the first reject reason. If there is
none, it applies the promo code and publishes a `promo-applied` event.
