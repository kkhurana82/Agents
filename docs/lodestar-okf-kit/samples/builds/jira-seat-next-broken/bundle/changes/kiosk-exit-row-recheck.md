---
type: Change
title: 'SEAT-430: Kiosk exit-row re-check'
description: Kiosk re-runs the exit-row check after a seat change.
status: stable
generated:
  by: lodestar-jira-adapter/0.3
  at: '2026-11-25T06:00:00Z'
sources:
- id: seat-430
  resource: https://jira.example.com/browse/SEAT-430
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: jira-seat:changes/kiosk-exit-row-recheck
      concept_type: Change
      lifecycle: stable
      domain: seat-operations
      primary_system: system:seating
      source_kind: jira
      source_system: jira
      source_ref: jira:SEAT-430
      source_revision: '2026-11-20T09:00:00Z'
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-11-20T09:00:00Z'
      owner_team: team:seating
      build_id: jira-seat-20261125T060000Z
      profile: jira@1
      ontology_version: '1.1'
      anchors:
      - system:seating
    acme-lodestar.us-central1.lodestar-change:
      change_status: in_progress
---

<!-- lodestar:header v1 -->
> **Change** · seat-operations › system:seating
> **Source:** `jira:SEAT-430` @ `2026-11-20T09:00:00Z` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-11-20
<!-- /lodestar:header -->

# Change

Kiosk re-runs the exit-row check after a seat change.
