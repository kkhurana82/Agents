---
type: Component
title: Check-in
description: Passenger check-in flow, including document and eligibility checks.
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
      concept_id: lodestar-registry:anchors/component/seating.checkin
      concept_type: Component
      lifecycle: stable
      domain: seat-operations
      source_kind: registry
      source_system: git
      source_ref: registry:component:seating.checkin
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
> **Component** · seat-operations
> **Source:** `registry:component:seating.checkin` @ `reg-v1.0` · extraction: human
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-07-01
<!-- /lodestar:header -->

# Check-in

Passenger check-in flow, including document and eligibility checks.

**Also known as:** `check-in`, `checkin`, `CKI`
