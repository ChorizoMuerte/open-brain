"""
para_nav_apply.py — Bulk-apply PARA nav bars based on filename pattern classification.

Usage:
    python .claude/scripts/para_nav_apply.py --dry-run   # preview changes, no writes
    python .claude/scripts/para_nav_apply.py             # apply changes

Skips notes that already have a 📍 nav bar callout.
Logs every change to .claude/scripts/para_nav_apply_log.txt
"""

import re
import sys
import argparse
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parents[2]
SECOND_BRAIN = VAULT_ROOT / "1. \U0001f3af Second Brain\U0001f9e0"

NAV_BAR_PATTERN = re.compile(r"> \[!abstract\].*📍", re.IGNORECASE)
PARA_BUCKET_PATTERN = re.compile(r"^para_bucket\s*:", re.MULTILINE)
FRONTMATTER_BLOCK = re.compile(r"^(---\s*\n)(.*?)(---\s*\n)", re.DOTALL)

# Filename-pattern → (para_bucket, parent_hub_wikilink or None)
# Checked in order; first match wins.
RULES = [
    # ── Privacy-sensitive: journal, health, finance (still safe to tag since we read only filename) ──
    (re.compile(r"^journal \d", re.I),          "areas",    "[[✱ Journal HUB]]"),
    (re.compile(r"dream journal",  re.I),        "areas",    "[[✱ Dream Journal HUB]]"),
    (re.compile(r"reoccurring dreams", re.I),    "areas",    "[[✱ Dream Journal HUB]]"),
    (re.compile(r"^back pain", re.I),            "areas",    "[[✱ Back Pain HUB]]"),
    (re.compile(r"fainting", re.I),              "areas",    "[[✱ My Health HUB]]"),
    (re.compile(r"injury tracking", re.I),       "areas",    "[[✱ My Health HUB]]"),
    (re.compile(r"health events log", re.I),     "areas",    "[[✱ My Health HUB]]"),
    (re.compile(r"health tracking", re.I),       "areas",    "[[✱ My Health HUB]]"),
    (re.compile(r"pain (journal|book|log)", re.I), "areas",  "[[✱ Back Pain HUB]]"),
    (re.compile(r"^(moms?|karen schihl|kmoms)", re.I), "areas", "[[✱ Mom Health HUB]]"),
    (re.compile(r"(2025|2026) tax", re.I),       "projects", "[[✱ Taxes HUB]]"),
    (re.compile(r"^2024 tax", re.I),             "projects", "[[✱ Taxes HUB]]"),

    # ── APEX / ASR ──
    (re.compile(r"^asr ", re.I),                "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^apex (denver|speed|school|spring|routing|hub|\.md)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^apexdenver", re.I),           "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^apex (saturday|sunday|thursday|coaching|events|internet|idea|pads|sketch|marketing|staff|weekly)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"apex denver", re.I),           "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^covert movement art", re.I),  "projects", "[[✱ APEX HUB]]"),

    # ── PKbot / PK Challenge ──
    (re.compile(r"^pkbot", re.I),               "projects", "[[✱ PK challenge project hub]]"),
    (re.compile(r"^pk goals", re.I),            "projects", "[[✱ PK challenge project hub]]"),

    # ── World Chase Tag ──
    (re.compile(r"^(wct|chasetag|world chase tag)", re.I), "projects", "[[✱ World Chase Tag HUB]]"),

    # ── Creator App / Hub ──
    (re.compile(r"^creator (app|hub)", re.I),   "projects", "[[✱ Creator App Project MOC]]"),

    # ── Tickets ──
    (re.compile(r"^tkt-\d",  re.I),             "projects", "[[✱ IT Ticket Queue]]"),

    # ── Homelab / Devices ──
    (re.compile(r"homelab|home lab|linux pc", re.I), "projects", "[[✱ Home Lab HUB]]"),
    (re.compile(r"^(mac|hue|s20|dwight|work pc) \(device\)", re.I), "resources", "[[✱ Home Lab HUB]]"),
    (re.compile(r"tailscale|ssh setup|meshcore|mesh network", re.I), "resources", "[[✱ Home Lab HUB]]"),
    (re.compile(r"(server|raspberry pi|arduino|elegoo|retro.?pi)", re.I), "resources", "[[✱ Home Lab HUB]]"),

    # ── AI / Claude / Obsidian ──
    (re.compile(r"^(ai|claude|cursor|ollama|gemini|obsidian|perplexity|chat.?gbt|qwen|jarvis) ", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(ai cheat sheet|obsidian cheat sheet|claude cheat sheet)", re.I), "resources", "[[✱ Cheat Sheet HUB]]"),
    (re.compile(r"(artificial intelligence|reinforcement learning|architect ai)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"installing ollama|claude code|claw code", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(anthropic|open.?claw|clawdbot)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"citadel.*agent|agent.*orchestration", re.I), "resources", "[[✱ AI Architecture HUB]]"),

    # ── Parkour / Movement ──
    (re.compile(r"^parkour", re.I),             "areas",    "[[✱ APEX HUB]]"),
    (re.compile(r"^(tricking|acrobatics|juggling|poi|circus|skateboarding|skating|freerunning|movement)", re.I), "areas", "[[✱ Creation HUB]]"),
    (re.compile(r"(speed seminar|outrun|out run)", re.I), "areas", "[[✱ APEX HUB]]"),

    # ── Finance / Investing / Real estate ──
    (re.compile(r"(investing|real estate|housing and rent|property hunt)", re.I), "areas", "[[✱ Finance]]"),
    (re.compile(r"(finance|budget|hours to budget)", re.I), "areas", "[[✱ Finance]]"),

    # ── Health / Body / Wellness ──
    (re.compile(r"(body (check|hacks|doubling)|fitness|exercise|stretches|stretch|rehab|flexibility|training)", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(nutrition|meal planning|recipes|cooking)", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(wim hof|breath work|meditation|morning routine|nighttime routine)", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(mushroom|mycology|psychedelics|microdose|dmt|psilocyb)", re.I), "areas", "[[✱ Mj HUB]]"),
    (re.compile(r"(permaculture|garden|soil|composting|greenhouse|plants|mushroom grow)", re.I), "areas", "[[✱ Permaculture HUB]]"),

    # ── Reading / Learning / Reference ──
    (re.compile(r"(by james clear|by tiago forte|by marcus aurelius|by david butler|by gabor mat|meditations)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(spanish learning|languages|language)", re.I), "resources", "[[✱ Languages HUB]]"),

    # ── People (catch people folder + named-person notes) ──
    (re.compile(r"/people/", re.I),             "areas",    None),

    # ── Whiteboard captures ──
    (re.compile(r"^whiteboard", re.I),          "areas",    None),

    # ── Projects (generic "Project-" prefix) ──
    (re.compile(r"^project[- ]", re.I),         "projects", None),

    # ── Astrology ──
    (re.compile(r"(astrology|natal chart|sirius star)", re.I), "areas", "[[✱ Astrology HUB]]"),

    # ── Month / Quarter archives ──
    (re.compile(r"^(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)$", re.I), "archives", "[[✱ Journal HUB]]"),
    (re.compile(r"^q[1234]$", re.I),               "archives", "[[✱ Journal HUB]]"),
    (re.compile(r"^years?$", re.I),                "archives", "[[✱ Journal HUB]]"),

    # ── Rob Data Footprint ──
    (re.compile(r"rob data footprint", re.I),      "resources", "[[✱ Rob Data Footprint HUB]]"),

    # ── Vault system / audit notes → archives ──
    (re.compile(r"(ace as frontmatter|hub merge|slipbox cleanup|slipbox deferred|remindian|vault security audit)", re.I), "archives", None),
    (re.compile(r"(task system research|task weekly review|apple reminders triage)", re.I), "archives", None),
    (re.compile(r"^(mf-ai|mf naming)", re.I),      "resources", "[[✱ AI Architecture HUB]]"),

    # ── ARDV / Parkour events ──
    (re.compile(r"(ardv|uspk yearly|colorado natjam)", re.I), "projects", "[[✱ Parkour Events hub]]"),
    (re.compile(r"(boston ardv|freedom in motion trip|skill jam\b)", re.I), "projects", "[[✱ Parkour Events hub]]"),
    (re.compile(r"(diy parkour park|denver.*parkour park|spot map.*parkour)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^colorado movement community", re.I), "areas", "[[✱ APEX HUB]]"),
    (re.compile(r"^(intro to parkour|denver.*first parkour)", re.I), "areas", "[[✱ APEX HUB]]"),

    # ── APEX coaching / operations / staff ──
    (re.compile(r"(admin meeting|care coaching|coaching calendar|coach conversations|coach development|membership pricing)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"(monthly questions.*owner|owners meeting|team questions|gym sponsor|band testing)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"(skill evaluation|firestorm academy|movement mentor)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"(internet apex|belmar slide|boom room|summer heat fundraiser)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^(joe apex|gym shit|competition|comp notes)", re.I),   "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"(meeting with ryan|meeting with jill|alex and corey meeting|jarod komatz|delena rob)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"(zach (meeting|and rob)|ryan ford|sean hannah|bethel lindsley|bethel and rob)", re.I), "projects", "[[✱ APEX HUB]]"),
    (re.compile(r"^(egg welcome email|founders|robert g wright)", re.I), "projects", "[[✱ APEX HUB]]"),

    # ── Health professionals / appointments ──
    (re.compile(r"(concentra|dr\.? adam|dr\.? stuart|amy pt|jessica massage|wise appointment|doctors? visit|vet appointment)", re.I), "areas", "[[✱ My Health HUB]]"),

    # ── Body / medical terms not caught above ──
    (re.compile(r"(herniated disc|sciatic|spinal ext|cat cow|forward lunge|ggrecovery|wellbutrin|l-theanine)", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(niacin|nervous system|human anatomy|mirror therapy|phantom limb|90 90|mcgill.*big|big.*three)", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(health ben[ie]fits script|supple back|how to sprint|daily movement|knee (bang|pain))", re.I), "areas", "[[✱ My Health HUB]]"),
    (re.compile(r"(therapy|adhd toolbox|my adhd|andrew huberman)", re.I), "areas", "[[✱ My Health HUB]]"),

    # ── Food / Recipes (extra) ──
    (re.compile(r"(cheese bread|rice pudding|tofu.*rice|shortbread|oat milk|mead$|bbq$|gin$)", re.I), "areas", "[[✱ My Health HUB]]"),

    # ── DIY / Maker projects ──
    (re.compile(r"^(welding|3d print|whittle|rogue bike|building an infrared|kratky)", re.I), "projects", None),
    (re.compile(r"^(leaf project|supple back project|focus buddy app)", re.I), "projects", None),

    # ── Tech tools / gadgets ──
    (re.compile(r"(1password|bitdefender|bit defender|flipper zero|grammarly|blinkist|blinks?$)", re.I), "resources", "[[✱ Home Lab HUB]]"),
    (re.compile(r"^alfred( cheat sheet| setup|$)", re.I),               "resources", "[[✱ Cheat Sheet HUB]]"),
    (re.compile(r"best productivity mac app alfred", re.I),             "resources", "[[✱ Cheat Sheet HUB]]"),
    (re.compile(r"(s20.ai.node|s 22 attachment)", re.I),                "resources", "[[✱ Home Lab HUB]]"),

    # ── Vehicle / Home maintenance ──
    (re.compile(r"(ford focus|vehicle registration|fridge air microwave|breaker box|electrical$|key lock$)", re.I), "areas", "[[✱ Finance]]"),
    (re.compile(r"(spl ticket|airbnb|xmas shopping|gifts?(\s+\d)?$|back pack.*want)", re.I), "areas", None),

    # ── Personal identity / self notes ──
    (re.compile(r"^(about me|rob brand|robert schihl|rob schihl|my principles|my needs|my family tree)", re.I), "areas", None),
    (re.compile(r"^(my hair cuts?|my second brain|my book|my social media|my bbq)", re.I), "areas", None),
    (re.compile(r"(personality type|people that relate to my personality|peter parker personality|description blurb)", re.I), "areas", None),
    (re.compile(r"(life goals|relationships$|spirituality$|routines?$|rights of passage)", re.I), "areas", None),
    (re.compile(r"(rob.* writing voice|rob.* aliases|rob.* interest domains)", re.I), "areas", None),

    # ── Video / YouTube / Media projects ──
    (re.compile(r"(video project|video.*speed run|video.*overlay)", re.I), "projects", "[[✱ Creator App Project MOC]]"),
    (re.compile(r"^(my first youtube|youtube$|no beat course|live casing|whisper drafting|voice app)", re.I), "projects", "[[✱ Creator App Project MOC]]"),
    (re.compile(r"(tv shows?|movies?|watch list|letter kenny|princess bride|lethal company|steven barlet|joe rogan|jre$)", re.I), "areas", None),

    # ── Books / reference material (more titles) ──
    (re.compile(r"(dungeon crawler (car[lk]|karl)|12 keys.*stoic|stoic art|myth of normal|gabor mat|the creative act)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(graham hancock|randall carlson|rick strassman|r\. gordon wasson)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(headspace netflix|the platform|the game$|nurture vs nature|game theory$|leadership$)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(anunnaki|sumerians|balfour declaration|geneva conventions|ancient myths|chinampas)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(hallucinogens.*hard science|adrenochrome|niacin.*schizophrenia|self assembling.*dna|diaphon)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"^(books?|reading$|quotes?|random quotes?|friend quotes?|thought library|12 problems)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(stoicism|philosopher|pastafarian|religion|marcus aurelius|meditations|saving the rainforest|genetics$|psychology$|politics$)", re.I), "resources", "[[✱ Reading]]"),
    (re.compile(r"(nicola tesla|elon musk|r\. gordon|axolotl|seed snails|nitrogen fixer|rhizomorphic|exudate|agar slurry|spawn$)", re.I), "resources", "[[✱ Reading]]"),

    # ── AI / tech notes (expanded) ──
    (re.compile(r"(core system prompt.*qwen|craft ai notebook|jake van clief.*icm|model workspace protocol)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(master prompt|system prompt|agent.*protocol|citadel.*protocol)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(zettelkasten|zettlekasten|second brain methodology|never forget anything|brain dump action system)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(pomodoro|mono tasking|focus mode|productivity|short.?cuts?$)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(email management|email organization|calendar fix|grammarly|draw.?box$)", re.I), "resources", "[[✱ AI Architecture HUB]]"),
    (re.compile(r"(cyber security.*ai|security.*research|wikiverse)", re.I), "resources", "[[✱ AI Architecture HUB]]"),

    # ── Personal people (non-APEX) ──
    (re.compile(r"^(alex whittier|allan richardson|brett schihl|felix de rosa|hangout with|jared nahulu|jerry simpson)", re.I), "areas", None),
    (re.compile(r"^(josh dahn|julian$|justin taylor|kay and rob|ken private|kenneth koa|ryan s$|tristan)", re.I), "areas", None),
    (re.compile(r"^(v lutz|jake van clief|call with brody|call with karen|conversation with|letter to bethel)", re.I), "areas", None),
    (re.compile(r"^(people that relate|letters to my former|letter to the community|friend quotes)", re.I), "areas", None),

    # ── APEX events / competitions ──
    (re.compile(r"(natjam|competition|comp notes|skill jam|fan xpo)", re.I), "projects", "[[✱ Parkour Events hub]]"),

    # ── Misc areas ──
    (re.compile(r"(my first youtube|my bbq|birthday party|robs birthday|easter egg hunt|halloween|christmas|xmas)", re.I), "areas", None),
    (re.compile(r"(entrepreneur$|voting$|jury duty|magician|missions?$|places?$|travel guide)", re.I), "areas", None),
    (re.compile(r"(pick up lines|word games|games$|kagaroo toss|character creation|solo table theory)", re.I), "areas", None),

    # ── Catch-all: junk / test / misc → archives ──
    (re.compile(r"^(untitled|edit$|snag$|todo$|good morning$|fucking|blah|lol$|welp$)", re.I), "archives", None),
    (re.compile(r"^(saved photo|mtg$|hacks?$|20$|26$|2026$|2025 grow$)", re.I), "archives", None),
    (re.compile(r"(fill in the planks|sling or sling|put your head down|your only job is to|live casing$)", re.I), "archives", None),

    # ── Final catch-all: anything still unclassified → archives ──
    (re.compile(r"."),                              "archives", None),
]

SKIP_PATTERNS = [
    re.compile(r"^\d{4}-\d{2}-\d{2}"),   # daily notes
    re.compile(r"— AI Session"),           # session logs
]


def should_skip(path: Path) -> bool:
    name = path.stem
    for pat in SKIP_PATTERNS:
        if pat.search(name):
            return True
    return False


def classify(rel_path: str) -> tuple[str, str | None] | None:
    name = Path(rel_path).name.removesuffix(".md")
    rel_lower = rel_path.lower().replace("\\", "/")

    for pattern, bucket, parent in RULES:
        if pattern.search(rel_lower) or pattern.search(name):
            return bucket, parent
    return None


def build_nav_bar(bucket: str, parent: str | None) -> str:
    bucket_label = bucket.capitalize()
    section = {
        "projects": "Projects",
        "areas": "Areas",
        "resources": "Resources",
        "archives": "Archives",
    }.get(bucket, bucket_label)

    parts = [
        "[[🏠 Home]]",
        f"[[🏠 Home#{section}|{section}]]",
    ]
    if parent:
        parts.append(parent)
    return "> [!abstract] 📍 " + " · ".join(parts)


def find_insert_position(lines: list[str]) -> int:
    """Return the line index AFTER which to insert the nav bar (after first # heading or after frontmatter)."""
    in_frontmatter = False
    fm_count = 0
    for i, line in enumerate(lines):
        if line.strip() == "---":
            fm_count += 1
            in_frontmatter = fm_count == 1
            if fm_count == 2:
                in_frontmatter = False
                # Look ahead for the first # heading
                for j in range(i + 1, min(i + 20, len(lines))):
                    if lines[j].startswith("#"):
                        return j  # insert after this line
                return i  # fallback: right after frontmatter close
        if i == 0 and line.strip() != "---":
            # No frontmatter
            if line.startswith("#"):
                return 0
            return -1  # insert at very beginning

    return len(lines) - 1


def apply_file(path: Path, bucket: str, parent: str | None, dry_run: bool) -> str:
    try:
        content = path.read_text(encoding="utf-8")
    except Exception as e:
        return f"ERROR reading: {e}"

    if NAV_BAR_PATTERN.search(content):
        return "SKIP (already has nav bar)"

    nav_bar = build_nav_bar(bucket, parent)
    lines = content.splitlines(keepends=True)

    insert_after = find_insert_position(lines)

    if insert_after < 0:
        new_lines = [nav_bar + "\n\n"] + lines
    else:
        new_lines = lines[: insert_after + 1] + ["\n" + nav_bar + "\n"] + lines[insert_after + 1 :]

    # Also set para_bucket in frontmatter if missing
    new_content = "".join(new_lines)
    if not PARA_BUCKET_PATTERN.search(new_content):
        new_content = re.sub(
            r"(^---\s*\n)(.*?)(^---\s*$)",
            lambda m: m.group(1) + m.group(2) + f"para_bucket: {bucket}\n" + m.group(3),
            new_content,
            count=1,
            flags=re.MULTILINE | re.DOTALL,
        )

    if not dry_run:
        path.write_text(new_content, encoding="utf-8")

    return f"EDITED → {bucket}" + (f" | parent: {parent}" if parent else "")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=0, help="Process at most N files (0 = all)")
    args = parser.parse_args()

    log_path = Path(__file__).parent / "para_nav_apply_log.txt"
    log_lines = []

    edited = skipped = errors = 0
    processed = 0

    for md_file in sorted(SECOND_BRAIN.rglob("*.md")):
        if should_skip(md_file):
            continue
        rel = str(md_file.relative_to(VAULT_ROOT))
        classification = classify(rel)
        if not classification:
            continue
        bucket, parent = classification

        result = apply_file(md_file, bucket, parent, args.dry_run)
        log_lines.append(f"{rel}: {result}")

        if result.startswith("SKIP"):
            skipped += 1
        elif result.startswith("ERROR"):
            errors += 1
            print(f"  ERROR: {rel}")
        else:
            edited += 1
            if args.dry_run:
                print(f"  [DRY] {md_file.name} → {bucket}")

        processed += 1
        if args.limit and processed >= args.limit:
            break

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    summary = f"\n[{mode}] Edited: {edited} | Skipped (already done): {skipped} | Errors: {errors} | Unmatched: skipped by classifier"
    print(summary)
    log_lines.append(summary)

    log_path.write_text("\n".join(log_lines), encoding="utf-8")
    print(f"Log: {log_path}")


if __name__ == "__main__":
    main()
