---
type: Infra Resource
title: Pub/Sub topic promo-applied
description: Terraform-managed GCP Pub/Sub topic that carries promo-applied events, retained for one day.
status: stable
generated:
  by: lodestar-terraform-extractor/0.1
  at: '2026-10-01T00:00:00Z'
sources:
- id: tf
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/terraform/pubsub.tf
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied
      concept_type: InfraResource
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: code
      source_system: git
      source_ref: git:promo-service:terraform/pubsub.tf#google_pubsub_topic.promo_applied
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
    acme-lodestar.us-central1.lodestar-infra:
      tool: terraform
      provider: gcp
      resource_kind: google_pubsub_topic
---

<!-- lodestar:header v1 -->
> **Infra Resource** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:terraform/pubsub.tf#google_pubsub_topic.promo_applied` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-01
<!-- /lodestar:header -->

# Resource

`google_pubsub_topic.promo_applied` in `terraform/pubsub.tf`.

| Attribute | Value |
|---|---|
| name | promo-applied |
| message_retention_duration | 86400s |
| labels | system=storefront, component=promotions |
