---
type: Change
title: 'PROMO-430: Mobile app promo re-check'
description: The mobile app re-runs the promo check after a cart edit.
status: stable
generated:
  by: lodestar-jira-adapter/0.3
  at: '2026-11-25T06:00:00Z'
sources:
- id: promo-430
  resource: https://jira.example.com/browse/PROMO-430
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: jira-promo:changes/mobile-app-promo-recheck
      concept_type: Change
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      source_kind: jira
      source_system: jira
      source_ref: jira:PROMO-430
      source_revision: '2026-11-20T09:00:00Z'
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-11-20T09:00:00Z'
      owner_team: team:promotions
      build_id: jira-promo-20261125T060000Z
      profile: jira@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
    acme-lodestar.us-central1.lodestar-change:
      change_status: in_progress
---

<!-- lodestar:header v1 -->
> **Change** · order-management › system:storefront
> **Source:** `jira:PROMO-430` @ `2026-11-20T09:00:00Z` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-11-20
<!-- /lodestar:header -->

# Change

The mobile app re-runs the promo check after a cart edit.
