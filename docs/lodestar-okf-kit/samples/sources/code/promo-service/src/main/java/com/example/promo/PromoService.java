// SYNTHETIC SAMPLE for the Lodestar OKF kit. Modernised promotions service (Spring Boot).
package com.example.promo;

@Service
public class PromoService {
    private final RuleTable rules;           // loaded from rules/promo-eligibility.yaml
    private final PromoEventPublisher events;

    public PromoDecision applyPromo(Cart cart, PromoCode code) {
        Optional<Reject> reject = rules.firstReject(cart, code);
        if (reject.isPresent()) return PromoDecision.rejected(reject.get());
        events.publishPromoApplied(cart, code);   // -> Pub/Sub topic promo-applied
        return PromoDecision.applied(code);
    }
}
