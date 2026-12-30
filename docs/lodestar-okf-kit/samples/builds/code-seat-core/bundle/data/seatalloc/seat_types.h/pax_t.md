---
type: Data Entity
title: pax_t passenger record
description: Passenger record used by seat allocation; infant_count holds the number of lap infants.
tags:
- infant
status: stable
generated:
  by: lodestar-tpfc-extractor/0.4
  at: '2026-09-14T08:00:00Z'
verified:
- by: process:lodestar-rule-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: hdr
  resource: https://git.example.com/seat-core/blob/9c1e2f7a4b0d/seatalloc/seat_types.h
  title: seatalloc/seat_types.h
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-seat-core:data/seatalloc/seat_types.h/pax_t
      concept_type: DataEntity
      lifecycle: stable
      domain: seat-operations
      primary_system: system:seating
      primary_component: component:seating.seat-assignment
      source_kind: code
      source_system: git
      source_ref: git:seat-core:seatalloc/seat_types.h#pax_t
      source_revision: 9c1e2f7a4b0d
      source_url: https://git.example.com/seat-core/blob/9c1e2f7a4b0d/seatalloc/seat_types.h
      extraction: deterministic
      trust_tier: machine_confirmed
      valid_from: '2026-09-14T08:00:00Z'
      owner_team: team:seating
      build_id: code-seat-core-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:seating
      - component:seating.seat-assignment
      - term:infant
---

<!-- lodestar:header v1 -->
> **Data Entity** · seat-operations › system:seating › component:seating.seat-assignment
> **Source:** `git:seat-core:seatalloc/seat_types.h#pax_t` @ `9c1e2f7a4b0d` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-09-14
> **Also about:** `term:infant`
<!-- /lodestar:header -->

# Schema

| Field | Type | Meaning |
|---|---|---|
| surname | char[32] | Passenger surname |
| infant_count | short | Lap infants travelling with this passenger |
| cabin | char | Booked cabin |
