# Worked examples: one per source kind

All inputs are synthetic. One storyline runs through every source: *a promo code may not discount a clearance item*. Each source contributes a different kind of knowledge, and all five share anchors, so retrieval can join them.

## 1. Code repo (legacy C)

Profile `code-repo` → entry group `code-shop-core` → concept `rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`

### Input

```
/*
 * promo/clearance_rules.c
 * SYNTHETIC SAMPLE for the Lodestar OKF kit. A made-up online shop.
 */
#include "promo_types.h"

/* Returns PROMO_OK, or a reject code if the promo code may not discount the item. */
int check_clearance_promo(const cart_t *cart, const line_item_t *item)
{
    if (item->flags & ITEM_FLAG_CLEARANCE) {
        if (cart->promo_applied) {
            return PROMO_REJ_CLEARANCE;   /* clearance items take no promo discount */
        }
    }
    return PROMO_OK;
}
```

### OKF concept written by the build

````markdown
---
type: Business Rule
title: Promo code may not discount a clearance item
description: check_clearance_promo rejects a promo discount (PROMO_REJ_CLEARANCE) on a cart line marked
  as clearance.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-c-extractor/0.4
  at: '2026-09-14T08:00:00Z'
verified:
- by: process:lodestar-rule-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: code
  resource: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c#L9-L16
  title: promo/clearance_rules.c
  last_modified: '2026-09-14T08:00:00Z'
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
      concept_type: BusinessRule
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: code
      source_system: git
      source_ref: git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-445e04
      source_revision: 9c1e2f7a4b0d
      source_url: https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c#L9-L16
      extraction: deterministic
      trust_tier: machine_confirmed
      valid_from: '2026-09-14T08:00:00Z'
      owner_team: team:promotions
      build_id: code-shop-core-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: implements
        target: brd-promo:requirements/BRD-PROMO/BR-PROMO-014
      - rel: governed_by
        target: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: code
---

<!-- lodestar:header v1 -->
> **Business Rule** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-445e04` @ `9c1e2f7a4b0d` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-09-14
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** implements `brd-promo:requirements/BRD-PROMO/BR-PROMO-014`; governed by `hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`
<!-- /lodestar:header -->

# Rule

If the cart line has `ITEM_FLAG_CLEARANCE` set and the cart has a promo code
applied, the discount on that line is rejected with `PROMO_REJ_CLEARANCE` (41).[^code]

# Condition

```c
item->flags & ITEM_FLAG_CLEARANCE && cart->promo_applied
```

# Where it runs

`check_clearance_promo()` in `promo/clearance_rules.c`, part of
[the clearance rules module](/modules/promo/clearance_rules.c.md).

[^code]: promo/clearance_rules.c lines 9-16 at 9c1e2f7
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/code-shop-core/entries/rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04",
    "concept_type": "BusinessRule",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "primary_capability": "capability:promo-eligibility",
    "source_kind": "code",
    "source_system": "git",
    "source_ref": "git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-445e04",
    "source_revision": "9c1e2f7a4b0d",
    "source_url": "https://git.example.com/shop-core/blob/9c1e2f7a4b0d/promo/clearance_rules.c#L9-L16",
    "extraction": "deterministic",
    "trust_tier": "machine_confirmed",
    "valid_from": "2026-09-14T08:00:00Z",
    "owner_team": "team:promotions",
    "build_id": "code-shop-core-20261124T180000Z",
    "profile": "code-repo@2",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "capability:promo-eligibility",
      "term:clearance-item",
      "term:promo-code"
    ],
    "relations": [
      {
        "rel": "implements",
        "target": "brd-promo:requirements/BRD-PROMO/BR-PROMO-014"
      },
      {
        "rel": "governed_by",
        "target": "hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table"
      }
    ]
  },
  "acme-lodestar.us-central1.lodestar-rule": {
    "rule_kind": "eligibility",
    "enforcement": "code"
  },
  "dataplex-types.global.document": {
    "type": "business-rule"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build code-shop-core-20261124T180000Z  profile code-repo@2  entry group code-shop-core  concepts 3
  golden recall@3: 1.00 over 2 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="BusinessRule"
aspect:acme-lodestar.us-central1.lodestar-core.primary_component="component:storefront.promotions"
aspect:acme-lodestar.us-central1.lodestar-core.lifecycle="stable"
aspect:acme-lodestar.us-central1.lodestar-rule.rule_kind="eligibility"
```

## 1b. Any repo kind: rules-as-data in a Java service repo

Profile `code-repo` → entry group `code-promo-service` → concept `rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10`

### Input

```
# SYNTHETIC SAMPLE. Promo eligibility rules as data (per HLD-PROMO-002).
rules:
  - id: NO_PROMO_ON_CLEARANCE
    when: { item.clearance: true, cart.promo_applied: true }
    reject: PROMO_CLR
    owner: team:promotions
    effective_from: 2026-10-01
```

### OKF concept written by the build

````markdown
---
type: Business Rule
title: 'NO_PROMO_ON_CLEARANCE: promo code may not discount a clearance item (rules table)'
description: Rules-table row NO_PROMO_ON_CLEARANCE rejects a promo discount with PROMO_CLR on a clearance
  item.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-rules-config-extractor/0.1
  at: '2026-10-01T00:00:00Z'
verified:
- by: process:lodestar-parity-check
  at: '2026-11-24T18:05:00Z'
sources:
- id: row
  resource: https://git.example.com/promo-service/blob/4be09a1c77d2/src/main/resources/rules/promo-eligibility.yaml
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: code-promo-service:rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10
      concept_type: BusinessRule
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: code
      source_system: git
      source_ref: git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-54be10
      source_revision: 4be09a1c77d2
      extraction: deterministic
      trust_tier: machine_confirmed
      valid_from: '2026-10-01T00:00:00Z'
      owner_team: team:promotions
      build_id: code-promo-service-20261124T180000Z
      profile: code-repo@2
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: implements
        target: brd-promo:requirements/BRD-PROMO/BR-PROMO-014
      - rel: governed_by
        target: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
      - rel: same_as
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
    acme-lodestar.us-central1.lodestar-rule:
      rule_kind: eligibility
      enforcement: config
---

<!-- lodestar:header v1 -->
> **Business Rule** · order-management › system:storefront › component:storefront.promotions
> **Source:** `git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-54be10` @ `4be09a1c77d2` · extraction: deterministic
> **Trust:** machine_confirmed · **Status:** stable · **Valid from:** 2026-10-01
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** implements `brd-promo:requirements/BRD-PROMO/BR-PROMO-014`; governed by `hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`; same as `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# Rule

Row `NO_PROMO_ON_CLEARANCE` in `rules/promo-eligibility.yaml`, effective
2026-10-01: reject with `PROMO_CLR` when the item is on clearance and the cart
has a promo code applied.

```text
NO_PROMO_ON_CLEARANCE: item.clearance == true and cart.promo_applied == true -> reject PROMO_CLR
```

This is the rules-table form of the legacy C check, per the HLD decision.
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/code-promo-service/entries/rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "code-promo-service:rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-54be10",
    "concept_type": "BusinessRule",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "primary_capability": "capability:promo-eligibility",
    "source_kind": "code",
    "source_system": "git",
    "source_ref": "git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-54be10",
    "source_revision": "4be09a1c77d2",
    "extraction": "deterministic",
    "trust_tier": "machine_confirmed",
    "valid_from": "2026-10-01T00:00:00Z",
    "owner_team": "team:promotions",
    "build_id": "code-promo-service-20261124T180000Z",
    "profile": "code-repo@2",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "capability:promo-eligibility",
      "term:clearance-item",
      "term:promo-code"
    ],
    "relations": [
      {
        "rel": "implements",
        "target": "brd-promo:requirements/BRD-PROMO/BR-PROMO-014"
      },
      {
        "rel": "governed_by",
        "target": "hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table"
      },
      {
        "rel": "same_as",
        "target": "code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04"
      }
    ]
  },
  "acme-lodestar.us-central1.lodestar-rule": {
    "rule_kind": "eligibility",
    "enforcement": "config"
  },
  "dataplex-types.global.document": {
    "type": "business-rule"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build code-promo-service-20261124T180000Z  profile code-repo@2  entry group code-promo-service  concepts 5
  golden recall@3: 1.00 over 2 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="BusinessRule"
aspect:acme-lodestar.us-central1.lodestar-core.primary_component="component:storefront.promotions"
aspect:acme-lodestar.us-central1.lodestar-rule.enforcement="config"
```

## 1c. Any repo kind: Terraform in the same repo

Profile `code-repo` → entry group `code-promo-service` → concept `infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied`

### Input

```
# SYNTHETIC SAMPLE
resource "google_pubsub_topic" "promo_applied" {
  name   = "promo-applied"
  labels = { system = "storefront", component = "promotions" }
  message_retention_duration = "86400s"
}
```

### OKF concept written by the build

````markdown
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
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/code-promo-service/entries/infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "code-promo-service:infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied",
    "concept_type": "InfraResource",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "source_kind": "code",
    "source_system": "git",
    "source_ref": "git:promo-service:terraform/pubsub.tf#google_pubsub_topic.promo_applied",
    "source_revision": "4be09a1c77d2",
    "extraction": "deterministic",
    "trust_tier": "unverified",
    "valid_from": "2026-10-01T00:00:00Z",
    "owner_team": "team:promotions",
    "build_id": "code-promo-service-20261124T180000Z",
    "profile": "code-repo@2",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions"
    ]
  },
  "acme-lodestar.us-central1.lodestar-infra": {
    "tool": "terraform",
    "provider": "gcp",
    "resource_kind": "google_pubsub_topic"
  },
  "dataplex-types.global.document": {
    "type": "infra-resource"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build code-promo-service-20261124T180000Z  profile code-repo@2  entry group code-promo-service  concepts 5
  golden recall@3: 1.00 over 2 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="InfraResource"
aspect:acme-lodestar.us-central1.lodestar-core.primary_component="component:storefront.promotions"
aspect:acme-lodestar.us-central1.lodestar-infra.resource_kind="google_pubsub_topic"
```

## 2. HLD (AsciiDoc template)

Profile `arch-doc` → entry group `hld-promo` → concept `decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`

### Input

```
= HLD: Promotions Modernisation
:doc-id: HLD-PROMO-002
:system: system:storefront
:component: component:storefront.promotions
// SYNTHETIC SAMPLE written from the HLD AsciiDoc template.

[[ctx-overview]]
== Context
Promo eligibility checks are hard-coded in promo C functions and are hard to
change without a release.

[[dec-promo-eligibility-rules-table]]
=== Decision: promo eligibility rules move to a rules table
Status:: Accepted (2026-08-20)
Context:: Eligibility checks such as no-promo-on-clearance are coded per function.
Decision:: Express promo eligibility rules as rows in the modernised promotions
service's rules table. Legacy C checks stay authoritative until cut-over.
Consequences:: Rules become data with owners and effective dates; every legacy
rule needs a one-to-one migration and parity test.

[[des-promo-eligibility-service]]
=== Design: promo eligibility evaluation
The promotions service loads active rules for the store, evaluates them per
cart line and returns the first reject reason. Clearance and category rules
are evaluated before price-threshold rules.
```

### OKF concept written by the build

````markdown
---
type: Decision
title: Promo eligibility rules move to a rules table
description: Promo eligibility checks become rows in the modernised promotions service's rules table;
  legacy C checks stay authoritative until cut-over.
tags:
- promo-eligibility
- modernisation
status: stable
generated:
  by: lodestar-hld-adapter/0.2
  at: '2026-08-20T00:00:00Z'
verified:
- by: human:arch-review-board
  at: '2026-08-21T10:00:00Z'
sources:
- id: hld
  resource: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
  title: HLD-PROMO-002 Promotions Modernisation
  author: team:shop-architecture
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table
      concept_type: Decision
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: arch_doc
      source_system: git
      source_ref: hld:HLD-PROMO-002#dec-promo-eligibility-rules-table
      source_revision: a77d01c3e9f2
      source_url: https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc
      extraction: template
      trust_tier: human_reviewed
      valid_from: '2026-08-20T00:00:00Z'
      owner_team: team:shop-architecture
      build_id: hld-promo-20261124T180000Z
      profile: arch-doc@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
    acme-lodestar.us-central1.lodestar-decision:
      decision_status: accepted
      decided_on: '2026-08-20T00:00:00Z'
---

<!-- lodestar:header v1 -->
> **Decision** · order-management › system:storefront › component:storefront.promotions
> **Source:** `hld:HLD-PROMO-002#dec-promo-eligibility-rules-table` @ `a77d01c3e9f2` · extraction: template
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-08-20
> **Also about:** `capability:promo-eligibility`
<!-- /lodestar:header -->

# Decision

Express promo eligibility rules as rows in the modernised promotions service's
rules table. Legacy C checks stay authoritative until cut-over.[^hld]

# Context

Eligibility checks such as no-promo-on-clearance are hard-coded per C function,
so every change needs a release.

# Consequences

Rules become data with owners and effective dates. Every legacy rule needs a
one-to-one migration and a parity test.

[^hld]: HLD-PROMO-002, section dec-promo-eligibility-rules-table
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/hld-promo/entries/decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "hld-promo:decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table",
    "concept_type": "Decision",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "primary_capability": "capability:promo-eligibility",
    "source_kind": "arch_doc",
    "source_system": "git",
    "source_ref": "hld:HLD-PROMO-002#dec-promo-eligibility-rules-table",
    "source_revision": "a77d01c3e9f2",
    "source_url": "https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc",
    "extraction": "template",
    "trust_tier": "human_reviewed",
    "valid_from": "2026-08-20T00:00:00Z",
    "owner_team": "team:shop-architecture",
    "build_id": "hld-promo-20261124T180000Z",
    "profile": "arch-doc@1",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "capability:promo-eligibility"
    ]
  },
  "acme-lodestar.us-central1.lodestar-decision": {
    "decision_status": "accepted",
    "decided_on": "2026-08-20T00:00:00Z"
  },
  "dataplex-types.global.document": {
    "type": "decision"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build hld-promo-20261124T180000Z  profile arch-doc@1  entry group hld-promo  concepts 2
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="Decision"
aspect:acme-lodestar.us-central1.lodestar-core.primary_capability="capability:promo-eligibility"
aspect:acme-lodestar.us-central1.lodestar-core.trust_tier="human_reviewed"
aspect:acme-lodestar.us-central1.lodestar-decision.decision_status="accepted"
```

## 3. BRD

Profile `brd` → entry group `brd-promo` → concept `requirements/BRD-PROMO/BR-PROMO-014`

### Input

```
# BRD-PROMO: Promotions (SYNTHETIC SAMPLE)

## 4. Functional requirements

| ID           | Requirement                                                                  | Priority | Status      |
|--------------|------------------------------------------------------------------------------|----------|-------------|
| BR-PROMO-014 | The system shall not apply a promo code discount to a clearance item.        | Must     | Implemented |
```

### OKF concept written by the build

````markdown
---
type: Requirement
title: 'BR-PROMO-014: no promo code discount on a clearance item'
description: The system shall not apply a promo code discount to a clearance item.
tags:
- promo-eligibility
- clearance
- promo-code
status: stable
generated:
  by: lodestar-brd-adapter/0.3
  at: '2026-03-02T00:00:00Z'
verified:
- by: human:ba-signoff
  at: '2026-03-05T09:00:00Z'
sources:
- id: brd
  resource: https://wiki.example.com/display/BRD/BRD-PROMO
  title: BRD-PROMO Promotions
  author: team:promo-product
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: brd-promo:requirements/BRD-PROMO/BR-PROMO-014
      concept_type: Requirement
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      primary_capability: capability:promo-eligibility
      source_kind: brd
      source_system: confluence
      source_ref: brd:BRD-PROMO#BR-PROMO-014
      source_revision: v12
      source_url: https://wiki.example.com/display/BRD/BRD-PROMO
      extraction: template
      trust_tier: human_reviewed
      valid_from: '2026-03-02T00:00:00Z'
      owner_team: team:promo-product
      build_id: brd-promo-20261124T180000Z
      profile: brd@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - capability:promo-eligibility
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: specifies
        target: brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276
    acme-lodestar.us-central1.lodestar-requirement:
      req_id: BR-PROMO-014
      req_kind: functional
      priority: must
      req_status: implemented
---

<!-- lodestar:header v1 -->
> **Requirement** · order-management › system:storefront › component:storefront.promotions
> **Source:** `brd:BRD-PROMO#BR-PROMO-014` @ `v12` · extraction: template
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-03-02
> **Also about:** `capability:promo-eligibility`, `term:clearance-item`, `term:promo-code`
> **Relations:** specifies `brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276`
<!-- /lodestar:header -->

# Requirement

The system shall not apply a promo code discount to a clearance item.[^brd]

| Priority | Status |
|---|---|
| Must | Implemented |

[^brd]: BRD-PROMO section 4, row BR-PROMO-014
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/brd-promo/entries/requirements/BRD-PROMO/BR-PROMO-014`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "brd-promo:requirements/BRD-PROMO/BR-PROMO-014",
    "concept_type": "Requirement",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "primary_capability": "capability:promo-eligibility",
    "source_kind": "brd",
    "source_system": "confluence",
    "source_ref": "brd:BRD-PROMO#BR-PROMO-014",
    "source_revision": "v12",
    "source_url": "https://wiki.example.com/display/BRD/BRD-PROMO",
    "extraction": "template",
    "trust_tier": "human_reviewed",
    "valid_from": "2026-03-02T00:00:00Z",
    "owner_team": "team:promo-product",
    "build_id": "brd-promo-20261124T180000Z",
    "profile": "brd@1",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "capability:promo-eligibility",
      "term:clearance-item",
      "term:promo-code"
    ],
    "relations": [
      {
        "rel": "specifies",
        "target": "brd-promo:rules/BRD-PROMO/BR-PROMO-014/eligibility-631276"
      }
    ]
  },
  "acme-lodestar.us-central1.lodestar-requirement": {
    "req_id": "BR-PROMO-014",
    "req_kind": "functional",
    "priority": "must",
    "req_status": "implemented"
  },
  "dataplex-types.global.document": {
    "type": "requirement"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build brd-promo-20261124T180000Z  profile brd@1  entry group brd-promo  concepts 2
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="Requirement"
aspect:acme-lodestar.us-central1.lodestar-core.domain="order-management"
aspect:acme-lodestar.us-central1.lodestar-requirement.req_id="BR-PROMO-014"
```

## 4. Wiki (Confluence runbook)

Profile `wiki` → entry group `wiki-shopops` → concept `procedures/SHOPOPS/48213907`

### Input

```
Space: SHOPOPS   Page ID: 48213907   Version: 7   Labels: runbook, promotions
Title: Support: customer's promo code rejected on a clearance item
(SYNTHETIC SAMPLE)

When the cart shows a reject "PROMO CLR" or a customer asks why a promo code
did not discount an item:
1. Open the order in the support console and check which lines are clearance.
2. Explain that clearance items take no further promo discount.
3. If the customer wants the code applied, it still applies to the other lines. Do not override the clearance block.
```

### OKF concept written by the build

````markdown
---
type: Procedure
title: 'Support: customer''s promo code rejected on a clearance item'
description: Support agent steps when a customer's promo code does not discount a clearance item.
tags:
- runbook
- clearance
- promo-code
status: stable
generated:
  by: lodestar-confluence-adapter/0.2
  at: '2026-10-05T00:00:00Z'
verified:
- by: human:support-lead
  at: '2026-10-06T08:00:00Z'
sources:
- id: page
  resource: https://wiki.example.com/pages/viewpage.action?pageId=48213907
  title: 'SHOPOPS / Support: customer''s promo code rejected on a clearance item'
  author: team:support-ops
  usage_count: 312
  last_modified: '2026-10-05T00:00:00Z'
extra:
  aspects:
    acme-lodestar.us-central1.lodestar-core:
      concept_id: wiki-shopops:procedures/SHOPOPS/48213907
      concept_type: Procedure
      lifecycle: stable
      domain: order-management
      primary_system: system:storefront
      primary_component: component:storefront.promotions
      source_kind: wiki
      source_system: confluence
      source_ref: confluence:SHOPOPS:48213907
      source_revision: '7'
      source_url: https://wiki.example.com/pages/viewpage.action?pageId=48213907
      extraction: deterministic
      trust_tier: human_reviewed
      valid_from: '2026-10-05T00:00:00Z'
      owner_team: team:support-ops
      build_id: wiki-shopops-20261124T180000Z
      profile: wiki@1
      ontology_version: '1.1'
      anchors:
      - system:storefront
      - component:storefront.promotions
      - term:clearance-item
      - term:promo-code
      relations:
      - rel: describes
        target: code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04
---

<!-- lodestar:header v1 -->
> **Procedure** · order-management › system:storefront › component:storefront.promotions
> **Source:** `confluence:SHOPOPS:48213907` @ `7` · extraction: deterministic
> **Trust:** human_reviewed · **Status:** stable · **Valid from:** 2026-10-05
> **Also about:** `term:clearance-item`, `term:promo-code`
> **Relations:** describes `code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04`
<!-- /lodestar:header -->

# When to use

The cart shows reject `PROMO CLR`, or a customer asks why a promo code did not
discount an item.

# Steps

1. Open the order in the support console and check which lines are clearance.
2. Explain that clearance items take no further promo discount.
3. The code still applies to the other lines. Do not override the clearance block.
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/wiki-shopops/entries/procedures/SHOPOPS/48213907`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "wiki-shopops:procedures/SHOPOPS/48213907",
    "concept_type": "Procedure",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "source_kind": "wiki",
    "source_system": "confluence",
    "source_ref": "confluence:SHOPOPS:48213907",
    "source_revision": "7",
    "source_url": "https://wiki.example.com/pages/viewpage.action?pageId=48213907",
    "extraction": "deterministic",
    "trust_tier": "human_reviewed",
    "valid_from": "2026-10-05T00:00:00Z",
    "owner_team": "team:support-ops",
    "build_id": "wiki-shopops-20261124T180000Z",
    "profile": "wiki@1",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "term:clearance-item",
      "term:promo-code"
    ],
    "relations": [
      {
        "rel": "describes",
        "target": "code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04"
      }
    ]
  },
  "dataplex-types.global.document": {
    "type": "procedure"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build wiki-shopops-20261124T180000Z  profile wiki@1  entry group wiki-shopops  concepts 1
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="Procedure"
aspect:acme-lodestar.us-central1.lodestar-core.primary_component="component:storefront.promotions"
```

## 5. Jira (epic)

Profile `jira` → entry group `jira-promo` → concept `changes/PROMO-412`

### Input

```
{
  "_note": "SYNTHETIC SAMPLE",
  "key": "PROMO-412",
  "issuetype": "Epic",
  "project": "PROMO",
  "summary": "Re-check promo eligibility when an item goes on clearance after the code is applied",
  "status": "Done",
  "fixVersions": ["2026.10"],
  "components": ["Promotions"],
  "labels": ["promo-eligibility"],
  "updated": "2026-10-02T11:20:00Z",
  "children": [
    {"key": "PROMO-415", "issuetype": "Story", "summary": "Run clearance promo check when an item in a discounted cart goes on clearance"},
    {"key": "PROMO-419", "issuetype": "Bug",   "summary": "Clearance promo check skipped on mobile app cart edit"}
  ]
}
```

### OKF concept written by the build

````markdown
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
````

### Knowledge Catalog entry (kcmd's own converter, no GCP call)

`entryType`: `projects/dataplex-types/locations/global/entryTypes/document`  
`name`: `projects/acme-lodestar/locations/us-central1/entryGroups/jira-promo/entries/changes/PROMO-412`

```json
{
  "acme-lodestar.us-central1.lodestar-core": {
    "concept_id": "jira-promo:changes/PROMO-412",
    "concept_type": "Change",
    "lifecycle": "stable",
    "domain": "order-management",
    "primary_system": "system:storefront",
    "primary_component": "component:storefront.promotions",
    "primary_capability": "capability:promo-eligibility",
    "source_kind": "jira",
    "source_system": "jira",
    "source_ref": "jira:PROMO-412",
    "source_revision": "2026-10-02T11:20:00Z",
    "source_url": "https://jira.example.com/browse/PROMO-412",
    "extraction": "deterministic",
    "trust_tier": "unverified",
    "valid_from": "2026-10-02T11:20:00Z",
    "owner_team": "team:promotions",
    "build_id": "jira-promo-20261124T180000Z",
    "profile": "jira@1",
    "ontology_version": "1.1",
    "anchors": [
      "system:storefront",
      "component:storefront.promotions",
      "capability:promo-eligibility"
    ],
    "relations": [
      {
        "rel": "changes",
        "target": "code-shop-core:rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04"
      }
    ]
  },
  "acme-lodestar.us-central1.lodestar-change": {
    "change_status": "done",
    "release": "2026.10"
  },
  "dataplex-types.global.document": {
    "type": "change"
  }
}
```

The body (`dataplex-types.global.overview`) carries the reader header, the markdown, and kcmd's trailing `## OKF Metadata` block.

### Gate verdict (steady state)

```
build jira-promo-20261124T180000Z  profile jira@1  entry group jira-promo  concepts 2
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
```

### searchEntries predicate that finds it

```
aspect:acme-lodestar.us-central1.lodestar-core.concept_type="Change"
aspect:acme-lodestar.us-central1.lodestar-core.primary_capability="capability:promo-eligibility"
aspect:acme-lodestar.us-central1.lodestar-change.release="2026.10"
```

## 6. What the gate blocks: the next Jira run

`samples/builds/jira-promo-next-broken` is the same entry group one run later, with five planted defects: an alias used as an anchor, a vanished concept, a title-derived ID, an unverified LLM decision published as stable, and a hand-edited trust tier.

```
build jira-promo-20261125T060000Z  profile jira@1  entry group jira-promo  concepts 3
  changes/PROMO-401.md
    ERROR LIF001  concept vanished since build jira-promo-20261124T180000Z: kcmd push would DELETE its entry. Keep the file with status: deprecated, valid_to, and superseded_by if it moved or was replaced.
  changes/PROMO-412.md
    ERROR DER003  trust_tier 'human_reviewed' but current `verified` events (at >= generated.at, OKF v0.3 §5.3) give 'unverified'
    ERROR ANC001  anchor 'Promotions' is an alias; use canonical 'component:storefront.promotions'
    ERROR ANC003  primary_component 'Promotions' must be a component: anchor
    ERROR HDR001  reader header out of sync with frontmatter (run header --fix)
    WARN  LIF004  content changed but source_revision did not: non-deterministic emitter?
  changes/mobile-app-promo-recheck.md
    ERROR ID001  entry ID 'changes/mobile-app-promo-recheck' does not match ^changes/(?P<key>[A-Z][A-Z0-9]+-\d+)$ (IDs derive from source identity, never from titles)
  decisions/PROMO-412/c88123.md
    ERROR TRU003  unverified llm-extracted concept must be status: draft until verified
  golden recall@3: 1.00 over 1 question(s)
  => FAIL: 7 error(s), 1 warning(s)
(exit 1 - non-zero blocks kcmd push)

== pass 4: next HLD run, decision text changed since its human review ==
build hld-promo-20261125T060000Z  profile arch-doc@1  entry group hld-promo  concepts 2
  decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table.md
    WARN  TRU007  was human_reviewed; content changed since the review, so the review is no longer current (OKF v0.3 §5.3). Route to the owner for re-review.
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 1 warning(s)
(exit 0 - warnings do not block; the owner gets a re-review task)

== pass 5: next wiki run, two unlabelled pages through the LLM lane ==
[
  {
    "entry_id": "procedures/SHOPOPS/48219911",
    "type": "Procedure",
    "model_type": "Procedure",
    "confidence": 0.86,
    "registry_candidates": [
      "mobile app"
    ]
  },
  {
    "entry_id": "unclassified/SHOPOPS/48220450",
    "type": "Unclassified",
    "model_type": "Procedure",
    "confidence": 0.41,
    "registry_candidates": [
      "payment vendor"
    ]
  }
]
build wiki-shopops-20261125T010000Z  profile wiki@1  entry group wiki-shopops  concepts 3
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
(exit 0)
```

## 7. OKF v0.3 trust: an edit voids an old review

The HLD decision's text changed after the architecture board reviewed it. The emitter sets `generated.at` to the change time and keeps the old `verified` event as history. Under OKF v0.3 §5.3 only events at or after `generated.at` count, so trust drops from human_reviewed to unverified. The unchanged Design concept keeps its original `generated.at` through carry-forward, so its standing is untouched.

```yaml
---
type: Decision
title: Promo eligibility rules move to a rules table
description: Promo eligibility checks become rows in the modernised promotions service's rules table;
  legacy C checks are retired on 2027-03-31.
tags:
- promo-eligibility
- modernisation
status: stable
generated:
  by: lodestar-hld-adapter/0.2
  at: '2026-11-25T05:40:00Z'
verified:
- by: human:arch-review-board
  at: '2026-08-21T10:00:00Z'
sources:
- id: hld
  resource: https://git.example.com/arch-docs/blob/b81f2e0/HLD-PROMO-002.adoc
  title: HLD-PROMO-002 Promotions Modernisation
  author: team:shop-architecture
```

```
build hld-promo-20261125T060000Z  profile arch-doc@1  entry group hld-promo  concepts 2
  decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table.md
    WARN  TRU007  was human_reviewed; content changed since the review, so the review is no longer current (OKF v0.3 §5.3). Route to the owner for re-review.
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 1 warning(s)
(exit 0 - warnings do not block; the owner gets a re-review task)

== pass 5: next wiki run, two unlabelled pages through the LLM lane ==
[
  {
    "entry_id": "procedures/SHOPOPS/48219911",
    "type": "Procedure",
    "model_type": "Procedure",
    "confidence": 0.86,
    "registry_candidates": [
      "mobile app"
    ]
  },
  {
    "entry_id": "unclassified/SHOPOPS/48220450",
    "type": "Unclassified",
    "model_type": "Procedure",
    "confidence": 0.41,
    "registry_candidates": [
      "payment vendor"
    ]
  }
]
build wiki-shopops-20261125T010000Z  profile wiki@1  entry group wiki-shopops  concepts 3
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
(exit 0)
```

## 8. LLM lane: unlabelled wiki pages

Two wiki pages have no label, so no deterministic rule classifies them. `pipeline/llm_lane.py` sends each to a model with the prompt in `.agents/skills/lodestar-okf/references/classify.md` (the same text an Antigravity session follows) and the JSON schema from `lodestar_okf.spec.model_schema()`. Code owns identity (entry ID, source_ref, owner, dates); the model owns meaning (type, text, anchors, confidence). The model outputs here are canned fixtures (`samples/llm_lane_fixtures.json`), not a live model call.

* Page 48219911: confidence 0.86, at or above the wiki minimum of 0.8, so it becomes a `Procedure`. As LLM output with no review, it is `draft`.
* Page 48220450: confidence 0.41, so policy overrides the model's `Procedure` and quarantines it as `Unclassified` (draft).
* Both report `unresolved_terms` (mobile app, payment vendor) as registry candidates instead of guessing an anchor.

````markdown
---
type: Procedure
title: 'Support chat: customer sees PROMO CLR in the mobile app'
description: Support steps when a customer's promo code is refused on a clearance item (PROMO CLR) in
  the mobile app.
tags:
- clearance
- promo-code
- mobile-app
status: draft
generated:
  by: lodestar-llm-lane/0.1+fixture
  at: '2026-12-30T17:57:50Z'
sources:
- id: page
  resource: https://wiki.example.com/pages/viewpage.action?pageId=48219911
  title: SHOPOPS page 48219911
  last_modified: '2026-11-12T09:30:00Z'
...
````

```
[
  {
    "entry_id": "procedures/SHOPOPS/48219911",
    "type": "Procedure",
    "model_type": "Procedure",
    "confidence": 0.86,
    "registry_candidates": [
      "mobile app"
    ]
  },
  {
    "entry_id": "unclassified/SHOPOPS/48220450",
    "type": "Unclassified",
    "model_type": "Procedure",
    "confidence": 0.41,
    "registry_candidates": [
      "payment vendor"
    ]
  }
]
build wiki-shopops-20261125T010000Z  profile wiki@1  entry group wiki-shopops  concepts 3
  golden recall@3: 1.00 over 1 question(s)
  => PASS: 0 error(s), 0 warning(s)
(exit 0)
```
