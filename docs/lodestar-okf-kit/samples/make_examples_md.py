"""Builds samples/EXAMPLES.md from the real files: for each source kind, the
input, the OKF concept the build wrote, the Knowledge Catalog entry kcmd turns
it into (samples/catalog_preview, produced by Google's own converter), the
gate verdict, and the searchEntries predicate that finds it."""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
P, L = "acme-lodestar", "us-central1"

def _hash(rel: str) -> str:
    return next((HERE / "builds" / rel).glob("*.md")).stem.split("-")[-1]


CODE_HASH = _hash("code-shop-core/bundle/rules/promo/clearance_rules.c/check_clearance_promo")
SVC_HASH = _hash("code-promo-service/bundle/rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE")
COMP = "component:storefront.promotions"

EXAMPLES = [
    ("1. Code repo (legacy C)", "code-shop-core", "code-repo",
     "sources/code/shop-core/promo/clearance_rules.c",
     "rules/promo/clearance_rules.c/check_clearance_promo/eligibility-" + CODE_HASH,
     {"concept_type": "BusinessRule", "primary_component": COMP, "lifecycle": "stable"},
     "lodestar-rule", {"rule_kind": "eligibility"}),
    ("1b. Any repo kind: rules-as-data in a Java service repo", "code-promo-service", "code-repo",
     "sources/code/promo-service/src/main/resources/rules/promo-eligibility.yaml",
     "rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-" + SVC_HASH,
     {"concept_type": "BusinessRule", "primary_component": COMP},
     "lodestar-rule", {"enforcement": "config"}),
    ("1c. Any repo kind: Terraform in the same repo", "code-promo-service", "code-repo",
     "sources/code/promo-service/terraform/pubsub.tf",
     "infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied",
     {"concept_type": "InfraResource", "primary_component": COMP},
     "lodestar-infra", {"resource_kind": "google_pubsub_topic"}),
    ("2. HLD (AsciiDoc template)", "hld-promo", "arch-doc",
     "sources/hld/HLD-PROMO-002.adoc",
     "decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table",
     {"concept_type": "Decision", "primary_capability": "capability:promo-eligibility", "trust_tier": "human_reviewed"},
     "lodestar-decision", {"decision_status": "accepted"}),
    ("3. BRD", "brd-promo", "brd",
     "sources/brd/BRD-PROMO.md",
     "requirements/BRD-PROMO/BR-PROMO-014",
     {"concept_type": "Requirement", "domain": "order-management"},
     "lodestar-requirement", {"req_id": "BR-PROMO-014"}),
    ("4. Wiki (Confluence runbook)", "wiki-shopops", "wiki",
     "sources/wiki/SHOPOPS-48213907.md",
     "procedures/SHOPOPS/48213907",
     {"concept_type": "Procedure", "primary_component": COMP},
     None, {}),
    ("5. Jira (epic)", "jira-promo", "jira",
     "sources/jira/PROMO-412.json",
     "changes/PROMO-412",
     {"concept_type": "Change", "primary_capability": "capability:promo-eligibility"},
     "lodestar-change", {"release": "2026.10"}),
]


def predicate(core: dict, facet_name, facet: dict) -> str:
    parts = [f'aspect:{P}.{L}.lodestar-core.{k}="{v}"' for k, v in core.items()]
    if facet_name:
        parts += [f'aspect:{P}.{L}.{facet_name}.{k}="{v}"' for k, v in facet.items()]
    return "\n".join(parts)


def verdict(group: str) -> str:
    out = (HERE / "demo_output.txt").read_text()
    pass2 = out.split("== pass 2")[1].split("== pass 3")[0]
    block = next(b for b in pass2.split("\n\n") if f"entry group {group} " in b)
    return block.strip()


def main():
    md = ["# Worked examples: one per source kind", "",
          "All inputs are synthetic. One storyline runs through every source: *a promo code "
          "may not discount a clearance item*. Each source contributes a different kind of "
          "knowledge, and all five share anchors, so retrieval can join them.", ""]
    for title, group, profile, src, eid, core, fname, facet in EXAMPLES:
        concept = (HERE / "builds" / group / "bundle" / f"{eid}.md").read_text()
        entry = json.loads((HERE / "catalog_preview" / f"{group}.entries.json").read_text())[eid]
        aspects = {k: v["data"] for k, v in entry["aspects"].items() if "overview" not in k}
        md += [f"## {title}", "",
               f"Profile `{profile}` → entry group `{group}` → concept `{eid}`", "",
               "### Input", "", "```", (HERE / src).read_text().strip(), "```", "",
               "### OKF concept written by the build", "", "````markdown", concept.strip(), "````", "",
               "### Knowledge Catalog entry (kcmd's own converter, no GCP call)", "",
               f"`entryType`: `{entry['entryType']}`  ", f"`name`: `{entry['name']}`", "",
               "```json", json.dumps(aspects, indent=2), "```", "",
               "The body (`dataplex-types.global.overview`) carries the reader header, the markdown, "
               "and kcmd's trailing `## OKF Metadata` block.", "",
               "### Gate verdict (steady state)", "", "```", verdict(group), "```", "",
               "### searchEntries predicate that finds it", "", "```", predicate(core, fname, facet), "```", ""]
    broken = (HERE / "demo_output.txt").read_text().split("== pass 3: next Jira run with defects ==")[1].strip()
    md += ["## 6. What the gate blocks: the next Jira run", "",
           "`samples/builds/jira-promo-next-broken` is the same entry group one run later, with five "
           "planted defects: an alias used as an anchor, a vanished concept, a title-derived ID, an "
           "unverified LLM decision published as stable, and a hand-edited trust tier.", "",
           "```", broken, "```", ""]
    p4 = (HERE / "demo_output.txt").read_text().split("== pass 4: next HLD run, decision text changed since its human review ==")[1].strip()
    dec = (HERE / "builds/hld-promo-next-changed/bundle/decisions/HLD-PROMO-002/"
           "dec-promo-eligibility-rules-table.md").read_text()
    head = dec.split("extra:")[0].strip()
    md += ["## 7. OKF v0.3 trust: an edit voids an old review", "",
           "The HLD decision's text changed after the architecture board reviewed it. The emitter "
           "sets `generated.at` to the change time and keeps the old `verified` event as history. "
           "Under OKF v0.3 §5.3 only events at or after `generated.at` count, so trust drops from "
           "human_reviewed to unverified. The unchanged Design concept keeps its original "
           "`generated.at` through carry-forward, so its standing is untouched.", "",
           "```yaml", head, "```", "", "```", p4, "```", ""]
    p5 = (HERE / "demo_output.txt").read_text().split("== pass 5: next wiki run, two unlabelled pages through the LLM lane ==")[1].strip()
    llm = (HERE / "builds/wiki-shopops-next-llm/bundle/procedures/SHOPOPS/48219911.md").read_text()
    md += ["## 8. LLM lane: unlabelled wiki pages", "",
           "Two wiki pages have no label, so no deterministic rule classifies them. `pipeline/llm_lane.py` "
           "sends each to a model with the prompt in `.agents/skills/lodestar-okf/references/classify.md` (the "
           "same text an Antigravity session follows) and the JSON schema from `lodestar_okf.spec.model_schema()`. "
           "Code owns identity (entry ID, source_ref, owner, dates); the model owns meaning (type, text, "
           "anchors, confidence). The model outputs here are canned fixtures "
           "(`samples/llm_lane_fixtures.json`), not a live model call.", "",
           "* Page 48219911: confidence 0.86, at or above the wiki minimum of 0.8, so it becomes a `Procedure`. As "
           "LLM output with no review, it is `draft`.",
           "* Page 48220450: confidence 0.41, so policy overrides the model's `Procedure` and "
           "quarantines it as `Unclassified` (draft).",
           "* Both report `unresolved_terms` (mobile app, payment vendor) as registry candidates instead of guessing an anchor.", "",
           "````markdown", llm.split("extra:")[0].strip() + "\n...", "````", "", "```", p5, "```", ""]
    (HERE / "EXAMPLES.md").write_text("\n".join(md))
    print("wrote samples/EXAMPLES.md")


if __name__ == "__main__":
    main()
