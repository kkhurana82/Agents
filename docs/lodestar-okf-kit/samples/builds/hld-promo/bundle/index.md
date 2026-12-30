---
okf_version: '0.3'
title: 'HLD: HLD-PROMO-002'
description: Promotions modernisation decisions and designs. Use it for why promo eligibility is moving
  to a rules table.
---

# HLD: HLD-PROMO-002

## Decision

* [Promo eligibility rules move to a rules table](/decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table.md) - Promo eligibility checks become rows in the modernised promotions service's rules table; legacy C checks stay authoritative until cut-over.

## Design

* [Promo eligibility evaluation in the promotions service](/designs/HLD-PROMO-002/des-promo-eligibility-service.md) - The promotions service evaluates active eligibility rules per cart line and returns the first reject reason.
