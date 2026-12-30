---
type: Interface
title: PUT /passengers/{paxId}/seat (assignSeat)
description: REST operation that assigns a seat or returns 422 with a reason code such as INF_EXIT.
tags:
- seat-eligibility
status: stable
generated:
  by: lodestar-openapi-extractor/0.1
  at: '2026-10-01T00:00:00Z'
sources:
- id: spec
  resource: https://git.example.com/seat-service/blob/4be09a1c77d2/api/seat-api.yaml
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-seat-service:interfaces/api/seat-api.yaml/assignSeat
      concept_type: Interface
      lifecycle: stable
      domain: seat-operations
      primary_system: system:seating
      primary_component: component:seating.seat-assignment
      source_kind: code
      source_system: git
      source_ref: git:seat-service:api/seat-api.yaml#assignSeat
      source_revision: 4be09a1c77d2
      extraction: deterministic
      trust_tier: unverified
      valid_from: '2026-10-01T00:00:00Z'
      owner_team: team:seating
      build_id: code-seat-service-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:seating
      - component:seating.seat-assignment
    acme-lodestar.us-central1.lodestar-interface:
      protocol: rest
      direction: inbound
---

<!-- lodestar:header v1 -->
> **Interface** · seat-operations › system:seating › component:seating.seat-assignment
> **Source:** `git:seat-service:api/seat-api.yaml#assignSeat` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** unverified · **Status:** stable · **Valid from:** 2026-10-01
<!-- /lodestar:header -->

# Contract

`PUT /passengers/{paxId}/seat`, operationId `assignSeat`, Seat API 1.4.0.

| Status | Meaning |
|---|---|
| 200 | Seat assigned |
| 422 | Seat not allowed, with a reason code (for example `INF_EXIT`) |
