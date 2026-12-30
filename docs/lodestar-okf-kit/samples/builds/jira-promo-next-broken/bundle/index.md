---
okf_version: '0.3'
title: 'Jira: PROMO'
description: 'Promotions epics: what changed, when and in which release. Use it for change history.'
---

# Jira: PROMO

## Change

* [PROMO-412: Re-check promo eligibility when an item goes on clearance after the code is applied](/changes/PROMO-412.md) - The clearance promo check now re-runs when an item in a discounted cart goes on clearance and on mobile app cart edits (release 2026.10).
* [PROMO-430: Mobile app promo re-check](/changes/mobile-app-promo-recheck.md) - The mobile app re-runs the promo check after a cart edit.

## Decision

* [Mobile app uses the same eligibility call as the web cart](/decisions/PROMO-412/c88123.md) - Agreed in PROMO-412 comments: mobile app cart edits call check_clearance_promo like the web cart.
