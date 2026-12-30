---
okf_version: '0.3'
title: 'Code: promo-service (Java, OpenAPI, Terraform)'
description: 'Modernised promotions service: rules table, REST API, events and the GCP resources behind
  them. Use it for how the new promotions service works and is deployed.'
---

# Code: promo-service (Java, OpenAPI, Terraform)

## Business Rule

* [NO_PROMO_ON_CLEARANCE: promo code may not discount a clearance item (rules table)](/rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10.md) - Rules-table row NO_PROMO_ON_CLEARANCE rejects a promo discount with PROMO_CLR on a clearance item.

## Infra Resource

* [Pub/Sub topic promo-applied](/infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied.md) - Terraform-managed GCP Pub/Sub topic that carries promo-applied events, retained for one day.

## Interface

* [POST /carts/{cartId}/promo (applyPromo)](/interfaces/api/promo-api.yaml/applyPromo.md) - REST operation that applies a promo code or returns 422 with a reason code such as PROMO_CLR.
* [promo-applied event (publishPromoApplied)](/interfaces/src/main/java/com/example/promo/PromoService.java/publishPromoApplied.md) - Event published to Pub/Sub topic promo-applied after a promo code is applied.

## Module

* [PromoService (promotions service)](/modules/src/main/java/com/example/promo/PromoService.java.md) - Spring service that evaluates the promo rules table and publishes promo-applied events.
