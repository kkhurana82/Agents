---
okf_version: '0.3'
title: 'Code: shop-core (legacy C)'
description: 'Legacy storefront promotions code: modules, promo eligibility rules and record layouts.
  Use it for how the legacy storefront enforces promo rules.'
---

# Code: shop-core (legacy C)

## Business Rule

* [Promo code may not discount a clearance item](/rules/promo/clearance_rules.c/check_clearance_promo/eligibility-445e04.md) - check_clearance_promo rejects a promo discount (PROMO_REJ_CLEARANCE) on a cart line marked as clearance.

## Data Entity

* [line_item_t cart line record](/data/promo/promo_types.h/line_item_t.md) - Cart line record used by the promotions code; the ITEM_FLAG_CLEARANCE bit in flags marks a clearance item.

## Module

* [promo/clearance_rules.c](/modules/promo/clearance_rules.c.md) - Clearance-related promo eligibility checks called when a promo code is applied.
