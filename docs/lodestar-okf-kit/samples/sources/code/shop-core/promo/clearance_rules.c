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
