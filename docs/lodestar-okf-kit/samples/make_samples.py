"""Writes the sample builds: one per source kind, plus a broken second Jira run.

This script stands in for the five source adapters. Each block below is what
that adapter would decide from the synthetic input in samples/sources/ (type,
anchors, facet values, relations). The real decisions come from your
extractors; the point here is that every adapter calls the same emit_concept().
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from lodestar_okf.emit import emit_concept, write_index  # noqa: E402
from lodestar_okf.kit import load_kit  # noqa: E402

KIT = load_kit()
PROJECT, LOCATION = "acme-lodestar", "us-central1"
BUILDS = HERE / "builds"
T1 = "20261124T180000Z"


def h6(s: str) -> str:
    return hashlib.sha256(" ".join(s.split()).encode()).hexdigest()[:6]


def workspace(group: str, dirname: str | None = None) -> Path:
    d = BUILDS / (dirname or group)
    if d.exists():
        shutil.rmtree(d)
    (d / "bundle").mkdir(parents=True)
    (d / "catalog.yaml").write_text(f"scope: entryGroup.{PROJECT}.{LOCATION}.{group}\nlayout: okf\n")
    return d


def emit(d: Path, group: str, profile: str, **kw):
    return emit_concept(KIT, d, project=PROJECT, location=LOCATION, entry_group=group, profile=profile, **kw)


# Stable IDs that cross-build relations point at. Derived from source identity.
CODE_RULE_COND = "item->flags & ITEM_FLAG_CLEARANCE && cart->promo_applied"
CODE_RULE = f"rules/promo/clearance_rules.c/check_clearance_promo/eligibility-{h6(CODE_RULE_COND)}"
BRD_RULE_STMT = "clearance(item) and promo_applied(cart) => reject"
BRD_RULE = f"rules/BRD-PROMO/BR-PROMO-014/eligibility-{h6(BRD_RULE_STMT)}"
HLD_DEC = "decisions/HLD-PROMO-002/dec-promo-eligibility-rules-table"
BRD_REQ = "requirements/BRD-PROMO/BR-PROMO-014"

SYS, COMP, CAP = "system:storefront", "component:storefront.promotions", "capability:promo-eligibility"
DOMAIN = "order-management"


# --------------------------------------------------------------------------- registry
def registry():
    g = "lodestar-registry"
    d = workspace(g)
    bid = f"{g}-{T1}"
    for a in KIT.anchors.values():
        prefix, rest = a["id"].split(":", 1)
        ctype = KIT.anchor_type_for_prefix(prefix)
        dom = a["id"] if prefix == "domain" else a.get("domain") or \
            KIT.anchors.get(a.get("system", ""), {}).get("domain") or f"domain:{DOMAIN}"
        aliases = ", ".join(f"`{x}`" for x in a.get("aliases", []))
        emit(d, g, "registry", entry_id=f"anchors/{prefix}/{rest}", ctype=ctype,
             title=a["title"], description=a["description"],
             body=f"# {a['title']}\n\n{a['description']}\n\n**Also known as:** {aliases}\n",
             core=dict(domain=dom.split(":", 1)[1], source_system="git",
                       source_ref=f"registry:{prefix}:{rest}", source_revision="reg-v1.0",
                       extraction="human", valid_from="2026-07-01T00:00:00Z",
                       owner_team="team:lodestar-registry", build_id=bid),
             sources=[{"id": "reg", "resource": "anchors/registry.yaml", "title": "Lodestar anchor registry"}],
             generated={"by": "human:registry-owners", "at": "2026-07-01T00:00:00Z"},
             verified=[{"by": "human:registry-owners", "at": "2026-07-01T00:00:00Z"}])
    write_index(d, "Lodestar anchor registry", "Canonical domains, systems, components, capabilities and terms every Lodestar bundle anchors to. Use it to resolve names and aliases.")
    return d, bid


# --------------------------------------------------------------------------- 1. code repo
def code():
    g = "code-shop-core"
    d = workspace(g)
    bid = f"{g}-{T1}"
    sha = "9c1e2f7a4b0d"
    common = dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP, source_system="git",
                  source_revision=sha, extraction="deterministic",
                  valid_from="2026-09-14T08:00:00Z", owner_team="team:promotions", build_id=bid)
    gen = {"by": "lodestar-c-extractor/0.4", "at": "2026-09-14T08:00:00Z"}
    url = f"https://git.example.com/shop-core/blob/{sha}/promo"
    check = [{"by": "process:lodestar-rule-check", "at": "2026-11-24T18:05:00Z"}]

    emit(d, g, "code-repo", entry_id=CODE_RULE, ctype="BusinessRule",
         title="Promo code may not discount a clearance item",
         description="check_clearance_promo rejects a promo discount (PROMO_REJ_CLEARANCE) on a cart line marked as clearance.",
         tags=["promo-eligibility", "clearance", "promo-code"],
         body=f"""# Rule

If the cart line has `ITEM_FLAG_CLEARANCE` set and the cart has a promo code
applied, the discount on that line is rejected with `PROMO_REJ_CLEARANCE` (41).[^code]

# Condition

```c
{CODE_RULE_COND}
```

# Where it runs

`check_clearance_promo()` in `promo/clearance_rules.c`, part of
[the clearance rules module](/modules/promo/clearance_rules.c.md).

[^code]: promo/clearance_rules.c lines 9-16 at {sha[:7]}
""",
         core={**common, "primary_capability": CAP,
               "source_ref": f"git:shop-core:promo/clearance_rules.c#check_clearance_promo/eligibility-{h6(CODE_RULE_COND)}",
               "source_url": f"{url}/clearance_rules.c#L9-L16",
               "anchors": [SYS, COMP, CAP, "term:clearance-item", "term:promo-code"],
               "relations": [{"rel": "implements", "target": f"brd-promo:{BRD_REQ}"},
                             {"rel": "governed_by", "target": f"hld-promo:{HLD_DEC}"}]},
         facet={"rule_kind": "eligibility", "enforcement": "code"},
         sources=[{"id": "code", "resource": f"{url}/clearance_rules.c#L9-L16",
                   "title": "promo/clearance_rules.c", "last_modified": "2026-09-14T08:00:00Z"}],
         generated=gen, verified=check)

    emit(d, g, "code-repo", entry_id="modules/promo/clearance_rules.c", ctype="Module",
         title="promo/clearance_rules.c",
         description="Clearance-related promo eligibility checks called when a promo code is applied.",
         tags=["promo-eligibility", "clearance"],
         body="""# Purpose

Holds clearance-related promo eligibility checks. Applying a promo code calls
`check_clearance_promo()` for each cart line before the discount is committed.

# Functions

* `check_clearance_promo(cart, item)` - rejects a promo discount on clearance items.
""",
         core={**common, "source_ref": "git:shop-core:promo/clearance_rules.c",
               "source_url": f"{url}/clearance_rules.c",
               "anchors": [SYS, COMP, "term:clearance-item"],
               "relations": [{"rel": "enforces", "target": f"{g}:{CODE_RULE}"},
                             {"rel": "reads", "target": f"{g}:data/promo/promo_types.h/line_item_t"}]},
         facet={"language": "c", "module_kind": "program"},
         sources=[{"id": "code", "resource": f"{url}/clearance_rules.c", "title": "promo/clearance_rules.c"}],
         generated=gen, verified=check)

    emit(d, g, "code-repo", entry_id="data/promo/promo_types.h/line_item_t", ctype="DataEntity",
         title="line_item_t cart line record",
         description="Cart line record used by the promotions code; the ITEM_FLAG_CLEARANCE bit in flags marks a clearance item.",
         tags=["clearance"],
         body="""# Schema

| Field | Type | Meaning |
|---|---|---|
| sku | char[16] | Item SKU |
| qty | int | Quantity in the cart |
| flags | unsigned short | ITEM_FLAG_* bits; ITEM_FLAG_CLEARANCE marks a clearance item |
""",
         core={**common, "source_ref": "git:shop-core:promo/promo_types.h#line_item_t",
               "source_url": f"{url}/promo_types.h",
               "anchors": [SYS, COMP, "term:clearance-item"]},
         sources=[{"id": "hdr", "resource": f"{url}/promo_types.h", "title": "promo/promo_types.h"}],
         generated=gen, verified=check)
    write_index(d, "Code: shop-core (legacy C)", "Legacy storefront promotions code: modules, promo eligibility rules and record layouts. Use it for how the legacy storefront enforces promo rules.")
    return d, bid


# --------------------------------------------------------------------------- 2. HLD
HLD_DEC_BODY = """# Decision

Express promo eligibility rules as rows in the modernised promotions service's
rules table. {when}[^hld]

# Context

Eligibility checks such as no-promo-on-clearance are hard-coded per C function,
so every change needs a release.

# Consequences

Rules become data with owners and effective dates. Every legacy rule needs a
one-to-one migration and a parity test.

[^hld]: HLD-PROMO-002, section dec-promo-eligibility-rules-table
"""
HLD_DES_BODY = """# Design

The promotions service loads active rules for the store, evaluates them per
cart line and returns the first reject reason. Clearance and category rules
run before price-threshold rules.
"""
HLD_DES_ID = "designs/HLD-PROMO-002/des-promo-eligibility-service"
HLD_TITLE = "HLD-PROMO-002 Promotions Modernisation"


def hld():
    g = "hld-promo"
    d = workspace(g)
    bid = f"{g}-{T1}"
    common = dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP, source_system="git",
                  source_revision="a77d01c3e9f2", extraction="template",
                  owner_team="team:shop-architecture", build_id=bid,
                  source_url="https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc")
    gen = {"by": "lodestar-hld-adapter/0.2", "at": "2026-08-20T00:00:00Z"}
    src = [{"id": "hld", "resource": "https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc",
            "title": HLD_TITLE, "author": "team:shop-architecture"}]

    emit(d, g, "arch-doc", entry_id=HLD_DEC, ctype="Decision",
         title="Promo eligibility rules move to a rules table",
         description="Promo eligibility checks become rows in the modernised promotions service's rules table; legacy C checks stay authoritative until cut-over.",
         tags=["promo-eligibility", "modernisation"],
         body=HLD_DEC_BODY.format(when="Legacy C checks stay authoritative until cut-over."),
         core={**common, "primary_capability": CAP,
               "source_ref": "hld:HLD-PROMO-002#dec-promo-eligibility-rules-table",
               "valid_from": "2026-08-20T00:00:00Z", "anchors": [SYS, COMP, CAP]},
         facet={"decision_status": "accepted", "decided_on": "2026-08-20T00:00:00Z"},
         sources=src, generated=gen,
         verified=[{"by": "human:arch-review-board", "at": "2026-08-21T10:00:00Z"}])

    emit(d, g, "arch-doc", entry_id=HLD_DES_ID, ctype="Design",
         title="Promo eligibility evaluation in the promotions service",
         description="The promotions service evaluates active eligibility rules per cart line and returns the first reject reason.",
         tags=["promo-eligibility"], body=HLD_DES_BODY,
         core={**common, "source_ref": "hld:HLD-PROMO-002#des-promo-eligibility-service",
               "valid_from": "2026-08-20T00:00:00Z", "anchors": [SYS, COMP, CAP],
               "relations": [{"rel": "governed_by", "target": f"{g}:{HLD_DEC}"},
                             {"rel": "describes", "target": f"code-shop-core:{CODE_RULE}"}]},
         sources=src, generated=gen)
    write_index(d, "HLD: HLD-PROMO-002", "Promotions modernisation decisions and designs. Use it for why promo eligibility is moving to a rules table.")
    return d, bid


# --------------------------------------------------------------------------- 3. BRD
def brd():
    g = "brd-promo"
    d = workspace(g)
    bid = f"{g}-{T1}"
    common = dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP,
                  primary_capability=CAP, source_system="confluence",
                  source_revision="v12", valid_from="2026-03-02T00:00:00Z",
                  owner_team="team:promo-product", build_id=bid,
                  source_url="https://wiki.example.com/display/BRD/BRD-PROMO")
    src = [{"id": "brd", "resource": "https://wiki.example.com/display/BRD/BRD-PROMO",
            "title": "BRD-PROMO Promotions", "author": "team:promo-product"}]

    emit(d, g, "brd", entry_id=BRD_REQ, ctype="Requirement",
         title="BR-PROMO-014: no promo code discount on a clearance item",
         description="The system shall not apply a promo code discount to a clearance item.",
         tags=["promo-eligibility", "clearance", "promo-code"],
         body="""# Requirement

The system shall not apply a promo code discount to a clearance item.[^brd]

| Priority | Status |
|---|---|
| Must | Implemented |

[^brd]: BRD-PROMO section 4, row BR-PROMO-014
""",
         core={**common, "source_ref": "brd:BRD-PROMO#BR-PROMO-014", "extraction": "template",
               "anchors": [SYS, COMP, CAP, "term:clearance-item", "term:promo-code"],
               "relations": [{"rel": "specifies", "target": f"{g}:{BRD_RULE}"}]},
         facet={"req_id": "BR-PROMO-014", "req_kind": "functional", "priority": "must", "req_status": "implemented"},
         sources=src, generated={"by": "lodestar-brd-adapter/0.3", "at": "2026-03-02T00:00:00Z"},
         verified=[{"by": "human:ba-signoff", "at": "2026-03-05T09:00:00Z"}])

    # The rule stated inside the requirement, extracted by an LLM. Unverified,
    # so policy forces status: draft. Its same_as edge to the code rule is a
    # reconciliation candidate for a human to confirm.
    emit(d, g, "brd", entry_id=BRD_RULE, ctype="BusinessRule",
         title="Promo discount rejected on a clearance item (as stated in BR-PROMO-014)",
         description="Business rule extracted from BR-PROMO-014: reject a promo code discount on a clearance item.",
         tags=["promo-eligibility", "clearance", "promo-code"],
         body=f"""# Rule

Reject a promo code discount on a clearance item.

```text
{BRD_RULE_STMT}
```
""",
         core={**common, "source_ref": f"brd:BRD-PROMO#BR-PROMO-014/eligibility-{h6(BRD_RULE_STMT)}",
               "extraction": "llm", "confidence": 0.91,
               "anchors": [SYS, COMP, CAP, "term:clearance-item", "term:promo-code"],
               "relations": [{"rel": "same_as", "target": f"code-shop-core:{CODE_RULE}"}]},
         facet={"rule_kind": "eligibility", "enforcement": "unknown"},
         sources=src, generated={"by": "lodestar-brd-adapter/0.3+gemini-2.5-pro", "at": "2026-11-24T18:00:00Z"},
         status="draft")
    write_index(d, "BRD: BRD-PROMO", "Promotions business requirements and the rules they state. Use it for what the business requires.")
    return d, bid


# --------------------------------------------------------------------------- 4. wiki
WIKI_INDEX = ("Wiki: SHOPOPS", "Storefront support runbooks. Use it for what a support agent does when a customer asks about an order.")


def wiki(dirname=None, bid=None, previous=None):
    g = "wiki-shopops"
    d = workspace(g, dirname)
    bid = bid or f"{g}-{T1}"
    url = "https://wiki.example.com/pages/viewpage.action?pageId=48213907"
    emit(d, g, "wiki", previous_bundle=previous, entry_id="procedures/SHOPOPS/48213907", ctype="Procedure",
         title="Support: customer's promo code rejected on a clearance item",
         description="Support agent steps when a customer's promo code does not discount a clearance item.",
         tags=["runbook", "clearance", "promo-code"],
         body="""# When to use

The cart shows reject `PROMO CLR`, or a customer asks why a promo code did not
discount an item.

# Steps

1. Open the order in the support console and check which lines are clearance.
2. Explain that clearance items take no further promo discount.
3. The code still applies to the other lines. Do not override the clearance block.
""",
         core=dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP, source_system="confluence",
                   source_ref="confluence:SHOPOPS:48213907", source_revision="7", source_url=url,
                   extraction="deterministic", valid_from="2026-10-05T00:00:00Z",
                   owner_team="team:support-ops", build_id=bid,
                   anchors=[SYS, COMP, "term:clearance-item", "term:promo-code"],
                   relations=[{"rel": "describes", "target": f"code-shop-core:{CODE_RULE}"}]),
         sources=[{"id": "page", "resource": url,
                   "title": "SHOPOPS / Support: customer's promo code rejected on a clearance item",
                   "author": "team:support-ops", "usage_count": 312,
                   "last_modified": "2026-10-05T00:00:00Z"}],
         generated={"by": "lodestar-confluence-adapter/0.2", "at": "2026-10-05T00:00:00Z"},
         verified=[{"by": "human:support-lead", "at": "2026-10-06T08:00:00Z"}])
    write_index(d, *WIKI_INDEX)
    return d, bid


# --------------------------------------------------------------------------- 5. Jira
def jira_change(d, g, bid, key, summary, desc, status, release, children, relations, comp_anchor):
    emit(d, g, "jira", entry_id=f"changes/{key}", ctype="Change",
         title=f"{key}: {summary}", description=desc, tags=["promo-eligibility"],
         body=f"# Change\n\n{desc}\n\n# Work items\n\n" +
              "\n".join(f"* {c['key']} ({c['issuetype']}): {c['summary']}" for c in children) + "\n",
         core=dict(domain=DOMAIN, primary_system=SYS, primary_component=comp_anchor, primary_capability=CAP,
                   source_system="jira", source_ref=f"jira:{key}", source_revision="2026-10-02T11:20:00Z",
                   source_url=f"https://jira.example.com/browse/{key}", extraction="deterministic",
                   valid_from="2026-10-02T11:20:00Z", owner_team="team:promotions", build_id=bid,
                   anchors=[SYS, comp_anchor, CAP], relations=relations),
         facet={"change_status": status, "release": release},
         # Child tickets are evidence on the epic, not concepts of their own.
         sources=[{"id": key.lower(), "resource": f"https://jira.example.com/browse/{key}", "title": key}] +
                 [{"id": c["key"].lower(), "resource": f"https://jira.example.com/browse/{c['key']}",
                   "title": f"{c['key']} {c['summary']}"} for c in children],
         generated={"by": "lodestar-jira-adapter/0.3", "at": "2026-10-02T11:20:00Z"})


EPIC = ("PROMO-412", "Re-check promo eligibility when an item goes on clearance after the code is applied",
        "The clearance promo check now re-runs when an item in a discounted cart goes on clearance and on mobile app cart edits (release 2026.10).")
JIRA_INDEX = ("Jira: PROMO", "Promotions epics: what changed, when and in which release. Use it for change history.")


def jira():
    g = "jira-promo"
    d = workspace(g)
    bid = f"{g}-{T1}"
    jira_change(d, g, bid, *EPIC, "done", "2026.10",
                [{"key": "PROMO-415", "issuetype": "Story", "summary": "Run clearance promo check when an item in a discounted cart goes on clearance"},
                 {"key": "PROMO-419", "issuetype": "Bug", "summary": "Clearance promo check skipped on mobile app cart edit"}],
                [{"rel": "changes", "target": f"code-shop-core:{CODE_RULE}"}], COMP)
    jira_change(d, g, bid, "PROMO-401", "Show promo-excluded items in the cart",
                "The cart marks items a promo code does not discount.",
                "done", "2026.09",
                [{"key": "PROMO-402", "issuetype": "Story", "summary": "Mark clearance items as promo-excluded in the cart"}],
                [], COMP)
    write_index(d, *JIRA_INDEX)
    return d, bid


def jira_next_broken():
    """The next Jira run, with the defects the gate exists to catch."""
    g = "jira-promo"
    d = workspace(g, "jira-promo-next-broken")
    bid = f"{g}-20261125T060000Z"
    # (a) anchor written as a raw Jira component name instead of its canonical ID
    jira_change(d, g, bid, *EPIC, "done", "2026.10",
                [{"key": "PROMO-415", "issuetype": "Story", "summary": "Run clearance promo check when an item in a discounted cart goes on clearance"}],
                [{"rel": "changes", "target": f"code-shop-core:{CODE_RULE}"}], "Promotions")
    # (b) PROMO-401 silently dropped: kcmd push would delete its entry
    # (c) path derived from the summary instead of the Jira key
    emit(d, g, "jira", entry_id="changes/mobile-app-promo-recheck", ctype="Change",
         title="PROMO-430: Mobile app promo re-check", description="The mobile app re-runs the promo check after a cart edit.",
         body="# Change\n\nThe mobile app re-runs the promo check after a cart edit.\n",
         core=dict(domain=DOMAIN, primary_system=SYS, source_system="jira",
                   source_ref="jira:PROMO-430", source_revision="2026-11-20T09:00:00Z",
                   extraction="deterministic", valid_from="2026-11-20T09:00:00Z",
                   owner_team="team:promotions", build_id=bid, anchors=[SYS]),
         facet={"change_status": "in_progress"},
         sources=[{"id": "promo-430", "resource": "https://jira.example.com/browse/PROMO-430"}],
         generated={"by": "lodestar-jira-adapter/0.3", "at": "2026-11-25T06:00:00Z"})
    # (d) decision pulled from a comment by an LLM, published as stable without verification
    emit(d, g, "jira", entry_id="decisions/PROMO-412/c88123", ctype="Decision",
         title="Mobile app uses the same eligibility call as the web cart",
         description="Agreed in PROMO-412 comments: mobile app cart edits call check_clearance_promo like the web cart.",
         body="# Decision\n\nMobile app cart edits call the same eligibility check as the web cart.\n",
         core=dict(domain=DOMAIN, primary_system=SYS, source_system="jira",
                   source_ref="jira:PROMO-412#comment-88123", source_revision="2026-11-21T10:00:00Z",
                   extraction="llm", confidence=0.84, valid_from="2026-11-21T10:00:00Z",
                   owner_team="team:promotions", build_id=bid, anchors=[SYS]),
         facet={"decision_status": "accepted"},
         sources=[{"id": "c", "resource": "https://jira.example.com/browse/PROMO-412?focusedCommentId=88123"}],
         generated={"by": "lodestar-jira-adapter/0.3+gemini-2.5-pro", "at": "2026-11-25T06:00:00Z"},
         status="stable")
    # (e) someone hand-edits trust_tier after generation (header now stale too)
    p = d / "bundle" / "changes" / "PROMO-412.md"
    p.write_text(p.read_text().replace("trust_tier: unverified", "trust_tier: human_reviewed", 1))
    write_index(d, *JIRA_INDEX)
    return d, bid


# --------------------------------------------------------------------------- 1b. any repo kind
SVC_RULE_ROW = "NO_PROMO_ON_CLEARANCE: item.clearance == true and cart.promo_applied == true -> reject PROMO_CLR"
SVC_RULE = f"rules/src/main/resources/rules/promo-eligibility.yaml/NO_PROMO_ON_CLEARANCE/eligibility-{h6(SVC_RULE_ROW)}"
SVC_TOPIC = "infra/terraform/pubsub.tf/google_pubsub_topic.promo_applied"
SVC_JAVA = "src/main/java/com/example/promo/PromoService.java"


def code_promo_service():
    """A modern monorepo: Java service + rules-as-data + OpenAPI + Terraform.
    Four extractors (app-code, rules-config, api-spec, terraform) feed one build
    through the same code-repo profile and the same emit_concept()."""
    g = "code-promo-service"
    d = workspace(g)
    bid = f"{g}-{T1}"
    sha = "4be09a1c77d2"
    url = f"https://git.example.com/promo-service/blob/{sha}"
    common = dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP, source_system="git",
                  source_revision=sha, extraction="deterministic", valid_from="2026-10-01T00:00:00Z",
                  owner_team="team:promotions", build_id=bid)
    at = "2026-10-01T00:00:00Z"      # commit time of the content = last meaningful change
    check = [{"by": "process:lodestar-parity-check", "at": "2026-11-24T18:05:00Z"}]

    emit(d, g, "code-repo", entry_id=f"modules/{SVC_JAVA}",
         ctype="Module", title="PromoService (promotions service)",
         description="Spring service that evaluates the promo rules table and publishes promo-applied events.",
         tags=["promo-eligibility"],
         body="""# Purpose

`applyPromo()` asks the rules table for the first reject reason. If there is
none, it applies the promo code and publishes a `promo-applied` event.
""",
         core={**common, "source_ref": f"git:promo-service:{SVC_JAVA}",
               "anchors": [SYS, COMP, CAP],
               "relations": [{"rel": "enforces", "target": f"{g}:{SVC_RULE}"},
                             {"rel": "exposes", "target": f"{g}:interfaces/api/promo-api.yaml/applyPromo"},
                             {"rel": "calls", "target": f"{g}:interfaces/{SVC_JAVA}/publishPromoApplied"}]},
         facet={"language": "java", "module_kind": "service"},
         sources=[{"id": "src", "resource": f"{url}/{SVC_JAVA}"}],
         generated={"by": "lodestar-java-extractor/0.1", "at": at}, verified=check)

    emit(d, g, "code-repo", entry_id=SVC_RULE, ctype="BusinessRule",
         title="NO_PROMO_ON_CLEARANCE: promo code may not discount a clearance item (rules table)",
         description="Rules-table row NO_PROMO_ON_CLEARANCE rejects a promo discount with PROMO_CLR on a clearance item.",
         tags=["promo-eligibility", "clearance", "promo-code"],
         body=f"""# Rule

Row `NO_PROMO_ON_CLEARANCE` in `rules/promo-eligibility.yaml`, effective
2026-10-01: reject with `PROMO_CLR` when the item is on clearance and the cart
has a promo code applied.

```text
{SVC_RULE_ROW}
```

This is the rules-table form of the legacy C check, per the HLD decision.
""",
         core={**common, "primary_capability": CAP,
               "source_ref": f"git:promo-service:src/main/resources/rules/promo-eligibility.yaml#NO_PROMO_ON_CLEARANCE/eligibility-{h6(SVC_RULE_ROW)}",
               "anchors": [SYS, COMP, CAP, "term:clearance-item", "term:promo-code"],
               "relations": [{"rel": "implements", "target": f"brd-promo:{BRD_REQ}"},
                             {"rel": "governed_by", "target": f"hld-promo:{HLD_DEC}"},
                             {"rel": "same_as", "target": f"code-shop-core:{CODE_RULE}"}]},
         facet={"rule_kind": "eligibility", "enforcement": "config"},
         sources=[{"id": "row", "resource": f"{url}/src/main/resources/rules/promo-eligibility.yaml"}],
         generated={"by": "lodestar-rules-config-extractor/0.1", "at": at}, verified=check)

    emit(d, g, "code-repo", entry_id="interfaces/api/promo-api.yaml/applyPromo", ctype="Interface",
         title="POST /carts/{cartId}/promo (applyPromo)",
         description="REST operation that applies a promo code or returns 422 with a reason code such as PROMO_CLR.",
         tags=["promo-eligibility"],
         body="""# Contract

`POST /carts/{cartId}/promo`, operationId `applyPromo`, Promo API 1.4.0.

| Status | Meaning |
|---|---|
| 200 | Promo code applied |
| 422 | Promo code not allowed, with a reason code (for example `PROMO_CLR`) |
""",
         core={**common, "source_ref": "git:promo-service:api/promo-api.yaml#applyPromo",
               "anchors": [SYS, COMP]},
         facet={"protocol": "rest", "direction": "inbound"},
         sources=[{"id": "spec", "resource": f"{url}/api/promo-api.yaml"}],
         generated={"by": "lodestar-openapi-extractor/0.1", "at": at})

    emit(d, g, "code-repo", entry_id=f"interfaces/{SVC_JAVA}/publishPromoApplied",
         ctype="Interface", title="promo-applied event (publishPromoApplied)",
         description="Event published to Pub/Sub topic promo-applied after a promo code is applied.",
         body="# Contract\n\nPublished by `PromoService.applyPromo()` after a promo code is applied.\n",
         core={**common, "source_ref": f"git:promo-service:{SVC_JAVA}#publishPromoApplied",
               "anchors": [SYS, COMP],
               "relations": [{"rel": "provisioned_by", "target": f"{g}:{SVC_TOPIC}"}]},
         facet={"protocol": "pubsub", "direction": "outbound"},
         sources=[{"id": "src", "resource": f"{url}/{SVC_JAVA}"}],
         generated={"by": "lodestar-java-extractor/0.1", "at": at})

    emit(d, g, "code-repo", entry_id=SVC_TOPIC, ctype="InfraResource",
         title="Pub/Sub topic promo-applied",
         description="Terraform-managed GCP Pub/Sub topic that carries promo-applied events, retained for one day.",
         body="""# Resource

`google_pubsub_topic.promo_applied` in `terraform/pubsub.tf`.

| Attribute | Value |
|---|---|
| name | promo-applied |
| message_retention_duration | 86400s |
| labels | system=storefront, component=promotions |
""",
         core={**common, "source_ref": "git:promo-service:terraform/pubsub.tf#google_pubsub_topic.promo_applied",
               "anchors": [SYS, COMP]},
         facet={"tool": "terraform", "provider": "gcp", "resource_kind": "google_pubsub_topic"},
         sources=[{"id": "tf", "resource": f"{url}/terraform/pubsub.tf"}],
         generated={"by": "lodestar-terraform-extractor/0.1", "at": at})
    write_index(d, "Code: promo-service (Java, OpenAPI, Terraform)",
                "Modernised promotions service: rules table, REST API, events and the GCP resources behind them. "
                "Use it for how the new promotions service works and is deployed.")
    return d, bid


def hld_next_changed():
    """Next HLD run after someone edits the decision's text. The emitter carries the
    old human review forward as history, but it is no longer current (OKF v0.3
    §5.3), so trust drops to unverified and the gate flags it for re-review."""
    g = "hld-promo"
    prev = BUILDS / g / "bundle"
    d = workspace(g, "hld-promo-next-changed")
    bid = f"{g}-20261125T060000Z"
    common = dict(domain=DOMAIN, primary_system=SYS, primary_component=COMP, source_system="git",
                  source_revision="b81f2e0d44aa", extraction="template",
                  owner_team="team:shop-architecture", build_id=bid,
                  source_url="https://git.example.com/arch-docs/blob/b81f2e0/HLD-PROMO-002.adoc")
    src = [{"id": "hld", "resource": "https://git.example.com/arch-docs/blob/b81f2e0/HLD-PROMO-002.adoc",
            "title": HLD_TITLE, "author": "team:shop-architecture"}]
    # changed: the legacy C checks are now retired on a fixed date
    emit(d, g, "arch-doc", previous_bundle=prev, entry_id=HLD_DEC, ctype="Decision",
         title="Promo eligibility rules move to a rules table",
         description="Promo eligibility checks become rows in the modernised promotions service's rules table; legacy C checks are retired on 2027-03-31.",
         tags=["promo-eligibility", "modernisation"],
         body=HLD_DEC_BODY.format(when="Legacy C checks are retired on 2027-03-31."),
         core={**common, "primary_capability": CAP,
               "source_ref": "hld:HLD-PROMO-002#dec-promo-eligibility-rules-table",
               "valid_from": "2026-08-20T00:00:00Z", "anchors": [SYS, COMP, CAP]},
         facet={"decision_status": "accepted", "decided_on": "2026-08-20T00:00:00Z"},
         sources=src, generated={"by": "lodestar-hld-adapter/0.2", "at": "2026-11-25T05:40:00Z"})
    # unchanged: generated.at carried forward, nothing to re-review
    old = "https://git.example.com/arch-docs/blob/a77d01c/HLD-PROMO-002.adoc"
    emit(d, g, "arch-doc", previous_bundle=prev, entry_id=HLD_DES_ID, ctype="Design",
         title="Promo eligibility evaluation in the promotions service",
         description="The promotions service evaluates active eligibility rules per cart line and returns the first reject reason.",
         tags=["promo-eligibility"], body=HLD_DES_BODY,
         core={**{**common, "source_revision": "a77d01c3e9f2", "source_url": old},
               "source_ref": "hld:HLD-PROMO-002#des-promo-eligibility-service",
               "valid_from": "2026-08-20T00:00:00Z", "anchors": [SYS, COMP, CAP],
               "relations": [{"rel": "governed_by", "target": f"{g}:{HLD_DEC}"},
                             {"rel": "describes", "target": f"code-shop-core:{CODE_RULE}"}]},
         sources=[{**src[0], "resource": old}],
         generated={"by": "lodestar-hld-adapter/0.2", "at": "2026-11-25T05:40:00Z"})
    write_index(d, "HLD: HLD-PROMO-002", "Promotions modernisation decisions and designs. "
                "Use it for why promo eligibility is moving to a rules table.")
    return d, bid


def wiki_next_llm():
    """Next wiki run: the labelled runbook goes through the deterministic path as
    before; two unlabelled pages go through the LLM lane (pipeline/llm_lane.py)."""
    from pipeline.llm_lane import classify_and_emit, read_confluence_export
    bid = "wiki-shopops-20261125T010000Z"
    d, _ = wiki("wiki-shopops-next-llm", bid, previous=BUILDS / "wiki-shopops" / "bundle")
    results = []
    for page in ("SHOPOPS-48219911.md", "SHOPOPS-48220450.md"):
        results.append(classify_and_emit(KIT, read_confluence_export(HERE / "sources/wiki" / page),
                                         build_dir=d, build_id=bid,
                                         previous=BUILDS / "wiki-shopops" / "bundle", model="fake"))
    write_index(d, *WIKI_INDEX)
    (HERE / "llm_lane_results.json").write_text(json.dumps(results, indent=2) + "\n")
    return d, bid


if __name__ == "__main__":
    for fn in (registry, code, code_promo_service, hld, brd, wiki, jira, jira_next_broken, hld_next_changed, wiki_next_llm):
        d, bid = fn()
        print(f"wrote {d.relative_to(HERE.parent)}  ({bid})")
