/* SYNTHETIC SAMPLE. Cart and line-item records used by the promotions code. */
typedef struct cart {
    char  cart_id[16];
    char  promo_code[12];
    short promo_applied;     /* 1 when a promo code is applied to the cart */
} cart_t;

typedef struct line_item {
    char           sku[16];
    int            qty;
    unsigned short flags;    /* ITEM_FLAG_* bit flags */
} line_item_t;

#define ITEM_FLAG_CLEARANCE  0x0004
#define PROMO_OK             0
#define PROMO_REJ_CLEARANCE  41
