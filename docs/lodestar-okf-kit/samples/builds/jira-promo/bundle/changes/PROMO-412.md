---
type: Change
title: 'PROMO-412: Re-check promo eligibility when an item goes on clearance after the code is applied'
description: The clearance promo check now re-runs when an item in a discounted cart goes on clearance
  and on mobile app cart edits (release 2026.10).
tags:
- promo-eligibility
status: stable
generated:
  by: lodestar-jira-adapter/0.3
  at: '2026-10-02T11:20:00Z'
sources:
- id: promo-412
  resource: https://jira.example.com/browse/PROMO-412
  title: PROMO-412
- id: promo-415
  resource: https://jira.example.com/browse/PROMO-415
  title: PROMO-415 Run clearance promo check when an item in a discounted cart goes on clearance
- id: promo-419
  resource: https://jira.example.com/browse/PROMO-419
  title: PROMO-419 Clearance promo check skipped on mobile app cart edit
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: jira-promo:changes/PROMO-412
      concept_type: Change
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: jira
      source_system: jira
      source_ref: jira:PROMO-412
      source_revision: '2026-10-02T11:20:00Z'
      source_url: https://jira.example.com/browse/PROMO-412
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-10-02T11:20:00Z'
      owner_team: team:promotions
      build_id: jira-promo-20261124T180000Z
      profile: jira@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      relations:
      - rel: changes
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
    acme-lodestar.us-central1.lodestar-change:
      change_status: done
      release: '2026.10'
---

<!-- lodestar:header v1 -->
> **Change** · order-management › system:storefront › component:storefront.promotions
> **Source:** `jira:PROMO-412` @ `2026-10-02T11:20:00Z` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-02
> **Also about:** `capability:promo-eligibility`
> **Relations:** changes `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# Change

The clearance promo check now re-runs when an item in a discounted cart goes on clearance and on mobile app cart edits (release 2026.10).

# Work items

* PROMO-415 (Story): Run clearance promo check when an item in a discounted cart goes on clearance
* PROMO-419 (Bug): Clearance promo check skipped on mobile app cart edit
