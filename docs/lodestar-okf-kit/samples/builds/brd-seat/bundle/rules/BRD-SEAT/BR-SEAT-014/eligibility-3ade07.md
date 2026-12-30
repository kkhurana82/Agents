---
type: Business Rule
title: Exit-row seat rejected when passenger has an infant (as stated in BR-SEAT-014)
description: 'Business rule extracted from BR-SEAT-014: reject an exit-row seat if the passenger travels
  with an infant.'
tags:
- seat-eligibility
- infant
- exit-row
status: draft
generated:
  by: lodestar-brd-adapter/0.3+gemini-2.5-pro
  at: '2026-11-24T18:00:00Z'
sources:
- id: brd
  resource: https://wiki.example.com/display/BRD/BRD-SEAT
  title: BRD-SEAT Seat Assignment
  author: team:seat-product
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: brd-seat:rules/BRD-SEAT/BR-SEAT-014/eligibility-3ade07
      concept_type: BusinessRule
      lifecycle: draft
      domain: seat-operations
      primary_system: system:seating
      primary_component: component:seating.seat-assignment
      primary_capability: capability:seat-eligibility
      source_kind: brd
      source_system: confluence
      source_ref: brd:BRD-SEAT#BR-SEAT-014/eligibility-3ade07
      source_revision: v12
      source_url: https://wiki.example.com/display/BRD/BRD-SEAT
      extraction: llm
      confidence: 0.91
      trust_tier: unverified
      valid_from: '2026-03-02T00:00:00Z'
      owner_team: team:seat-product
      build_id: brd-seat-20261124T180000Z
      profile: brd@1
      ontology_version: '1.1'
      anchors:
      - system:seating
      - component:seating.seat-assignment
      - capability:seat-eligibility
      - term:infant
      - term:exit-row
      relations:
      - rel: same_as
        target: code-seat-core:rules/seatalloc/infant_rules.c/check_exit_row_infant/eligibility-353743
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: unknown
---

<!-- lodestar:header v1 -->
> **Business Rule** · seat-operations › system:seating › component:seating.seat-assignment
> **Source:** `brd:BRD-SEAT#BR-SEAT-014/eligibility-3ade07` @ `v12` · extraction: llm (0.91)
> **Trust:** unverified · **Status:** draft · **Valid from:** 2026-03-02
> **Also about:** `capability:seat-eligibility`, `term:infant`, `term:exit-row`
> **Relations:** same as `code-seat-core:rules/seatalloc/infant_rules.c/check_exit_row_infant/eligibility-353743`
<!-- /lodestar:header -->

# Rule

Reject an exit-row seat when the passenger travels with an infant.

```text
exit_row(seat) and infant_count(pax) > 0 => reject
```
