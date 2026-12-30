# SYNTHETIC SAMPLE
resource "google_pubsub_topic" "promo_applied" {
  name   = "promo-applied"
  labels = { system = "storefront", component = "promotions" }
  message_retention_duration = "86400s"
}
