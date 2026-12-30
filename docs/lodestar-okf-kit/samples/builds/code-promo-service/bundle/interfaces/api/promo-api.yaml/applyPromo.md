---
type: Interface
title: POST /carts/{cartId}/promo (applyPromo)
description: REST operation that applies a promo code or returns 422 with a reason code such as PROMO_CLR.
tags:
- promo-eligibility
status: stable
generated:
  by: lodestar-openapi-extractor/0.1
  at: '2026-10-01T00:00:00Z'
sources:
- id: spec
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/api/promo-api.yaml
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:interfaces/api/promo-api.yaml/applyPromo
      concept_type: Interface
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:promo-service:api/promo-api.yaml#applyPromo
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
    acme-lodestar.us-central1.lodestar-interface:
      protocol: rest
      direction: inbound
---

<!-- lodestar:header v1 -->
> **Interface** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:api/promo-api.yaml#applyPromo` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-01
<!-- /lodestar:header -->

# Contract

`POST /carts/{cartId}/promo`, operationId `applyPromo`, Promo API 1.4.0.

| Status | Meaning |
|---|---|
| 200 | Promo code applied |
| 422 | Promo code not allowed, with a reason code (for example `PROMO_CLR`) |
