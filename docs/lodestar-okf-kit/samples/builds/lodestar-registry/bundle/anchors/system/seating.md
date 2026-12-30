---
type: System
title: Seating System
description: The system that runs check-in, seat assignment and boarding.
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
      concept_id: lodestar-registry:anchors/system/seating
      concept_type: System
      lifecycle: stable
      domain: seat-operations
      source_kind: registry
      source_system: git
      source_ref: registry:system:seating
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
> **System** · seat-operations
> **Source:** `registry:system:seating` @ `reg-v1.0` · extraction: human
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-07-01
<!-- /lodestar:header -->

# Seating System

The system that runs check-in, seat assignment and boarding.

**Also known as:** `seat-core`, `SEATOPS`, `SEAT`
