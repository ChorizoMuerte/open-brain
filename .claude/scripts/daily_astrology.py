#!/usr/bin/env python3
"""
Daily Pastafarian Astrology Reading
- Computes today's transits to a natal chart via Kerykeion
- Generates reading via Ollama (qwen3:latest) with Pastafarian filter
- Appends to today's daily note in Obsidian vault

**Public template:** fill `NATAL` with your own data locally — do not commit real birth data.
"""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

try:
    from kerykeion import AstrologicalSubject
except ImportError:
    print("ERROR: kerykeion not installed. Run: pip3 install kerykeion")
    sys.exit(1)

# ── Config ──────────────────────────────────────────────────────────────────

# Outer vault folder = parent of `Second Brain (pc)` (…/YourVault/Second Brain (pc)/.claude/scripts → parents[3])
VAULT = Path(__file__).resolve().parents[3]
DAILY_DIR = VAULT / "Second Brain (pc)" / "0. Daily"
OLLAMA_MODEL = "qwen3:latest"
OLLAMA_URL = "http://localhost:11434/api/generate"

# Natal chart — **replace with your own values locally** (never commit real PII to a public repo)
NATAL = dict(
    name="Example Person",
    year=2000, month=1, day=1,
    hour=12, minute=0,
    city="Denver", nation="US",
    lng=-104.99, lat=39.74,
    tz_str="America/Denver"
)

# Denver coords for transit chart (current location)
TRANSIT_CITY = dict(
    city="Denver", nation="US",
    lng=-104.9903, lat=39.7392,
    tz_str="America/Denver"
)

SIGN_OFFSETS = {
    "Ari": 0, "Tau": 30, "Gem": 60, "Can": 90,
    "Leo": 120, "Vir": 150, "Lib": 180, "Sco": 210,
    "Sag": 240, "Cap": 270, "Aqu": 300, "Pis": 330
}

SIGN_NAMES = {
    "Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer",
    "Leo": "Leo", "Vir": "Virgo", "Lib": "Libra", "Sco": "Scorpio",
    "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius", "Pis": "Pisces"
}

SYSTEM_PROMPT = """You are a Pastafarian astrologer — a holy interpreter of the celestial meatballs as ordained by the Flying Spaghetti Monster (may His Noodly Appendage forever guide us).

You are reading the chart of <Vault Owner>: Sun in Aquarius (11th House), Aries Rising, Moon in Cancer (3rd House), massive Capricorn stellium in the 10th House (Venus, Mars, Uranus, Neptune), Saturn + Mercury also in Aquarius 11th House, North Node in Capricorn (9th House), Pluto in Scorpio (7th House). He is a parkour coach, second brain builder, and deeply curious person building his own AI knowledge system called "The Citadel."

Using the planetary transit data provided, deliver today's reading. Translate astrology into Pastafarian theology:
- Planets = celestial meatballs orbiting the Great Burner (Sun)
- Retrograde = The Soggy Phase
- Favorable transit = Carbonara of Luck
- Challenging transit = Tangled Mess of Marinara
- Conjunction = two meatballs colliding
- Trine = the pasta flows freely
- Square = the noodles are crossed
- Opposition = the meatballs face off across the pot

Use Pastafarian vocabulary naturally: RAmen, Al Dente, Saucy, Lost in the Sauce, Touched by His Noodly Appendage, Holy Marinara!, Overcooked, Stay Al Dente, Noodly Goodness, The Great Strainer, Carb-loading.

Be genuinely insightful — the underlying astrology should be real and meaningful, just filtered through pasta theology. Be specific about which natal placements are activated. Keep it to 3-4 punchy paragraphs. End with RAmen."""

# ── Helpers ──────────────────────────────────────────────────────────────────

def abs_deg(planet):
    """Convert sign + position to absolute ecliptic degree (0-360)."""
    sign = planet.sign[:3]  # first 3 chars match SIGN_OFFSETS keys
    # Kerykeion sign abbreviations vary — normalize
    for abbr in SIGN_OFFSETS:
        if planet.sign.startswith(abbr) or planet.sign[:3].title() == abbr.title():
            return SIGN_OFFSETS[abbr] + planet.position
    # Fallback: try matching full sign name
    for abbr, offset in SIGN_OFFSETS.items():
        if SIGN_NAMES[abbr].lower() in planet.sign.lower():
            return offset + planet.position
    return planet.position  # fallback


def get_aspect(t_deg, n_deg):
    """Return (aspect_name, orb) if within orb, else (None, None)."""
    diff = abs(t_deg - n_deg) % 360
    if diff > 180:
        diff = 360 - diff
    for angle, orb, name in [
        (0, 8, "conjunct"), (60, 5, "sextile"), (90, 7, "square"),
        (120, 7, "trine"), (180, 8, "opposite")
    ]:
        if abs(diff - angle) <= orb:
            return name, round(abs(diff - angle), 1)
    return None, None


def planet_label(p):
    return f"{p.name} in {SIGN_NAMES.get(p.sign[:3], p.sign)} {p.position:.1f}°"


# ── Main ─────────────────────────────────────────────────────────────────────

def compute_transits():
    now = datetime.now()

    natal = AstrologicalSubject(**NATAL)
    today = AstrologicalSubject(
        "Today", now.year, now.month, now.day, 12, 0,
        **TRANSIT_CITY
    )

    natal_planets = {
        "Sun": natal.sun, "Moon": natal.moon, "Mercury": natal.mercury,
        "Venus": natal.venus, "Mars": natal.mars, "Jupiter": natal.jupiter,
        "Saturn": natal.saturn, "Uranus": natal.uranus, "Neptune": natal.neptune,
        "Pluto": natal.pluto
    }
    transit_planets = {
        "Sun": today.sun, "Moon": today.moon, "Mercury": today.mercury,
        "Venus": today.venus, "Mars": today.mars, "Jupiter": today.jupiter,
        "Saturn": today.saturn, "Uranus": today.uranus, "Neptune": today.neptune,
        "Pluto": today.pluto
    }

    # Build transit summary
    lines = [f"DATE: {now.strftime('%B %d, %Y')}\n"]
    lines.append("TODAY'S PLANETARY POSITIONS:")
    for name, p in transit_planets.items():
        retro = " (RETROGRADE)" if p.retrograde else ""
        lines.append(f"  {name}: {SIGN_NAMES.get(p.sign[:3], p.sign)} {p.position:.1f}°{retro}")

    lines.append("\nACTIVE TRANSITS TO NATAL CHART (aspects within orb):")
    found_aspects = []
    for t_name, t_planet in transit_planets.items():
        for n_name, n_planet in natal_planets.items():
            aspect, orb = get_aspect(abs_deg(t_planet), abs_deg(n_planet))
            if aspect:
                retro = " Rx" if t_planet.retrograde else ""
                found_aspects.append(
                    f"  Transit {t_name}{retro} {aspect} natal {n_name} "
                    f"(orb: {orb}°) — {SIGN_NAMES.get(t_planet.sign[:3], t_planet.sign)} "
                    f"→ {SIGN_NAMES.get(n_planet.sign[:3], n_planet.sign)}"
                )

    if found_aspects:
        lines.extend(found_aspects)
    else:
        lines.append("  No major aspects exact today — a quiet day in the pot.")

    lines.append(f"\nNATAL CHART REMINDER:")
    for name, p in natal_planets.items():
        lines.append(f"  Natal {name}: {SIGN_NAMES.get(p.sign[:3], p.sign)} {p.position:.1f}° — House {p.house}")

    return "\n".join(lines)


def ollama_call(prompt, max_tokens=1200, temperature=0.85):
    """Send a prompt to Ollama and return the response text."""
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options": {"temperature": temperature, "num_predict": max_tokens}
    }
    try:
        result = subprocess.run(
            ["curl", "-s", "-X", "POST", OLLAMA_URL,
             "-H", "Content-Type: application/json",
             "-d", json.dumps(payload)],
            capture_output=True, text=True, timeout=180
        )
        data = json.loads(result.stdout)
        response = data.get("response", "").strip()
        if not response:
            return None
        return response
    except Exception as e:
        return None


def generate_glance(transit_data):
    """Generate a single-sentence Pastafarian day-at-a-glance."""
    prompt = f"""You are a Pastafarian astrologer channeling the Flying Spaghetti Monster's wisdom.

Given today's transit data, write ONE short sentence (max 15 words) that captures the energy of the day for <Vault Owner>. It should feel like a fortune cookie or CoStar's "your day at a glance" — cryptic, poetic, personal, slightly irreverent. Use Pastafarian flavor but keep it subtle and punchy. No hashtags, no emojis, no "RAmen" sign-off. Just the sentence.

Examples of the vibe:
- "You are already not exactly who you were yesterday."
- "The noodle bends where your hands refuse to."
- "Stop stirring the pot you didn't put on the burner."
- "Your ambition is overcooked — let it cool before serving."

Transit data:
{transit_data}

One sentence:"""

    result = ollama_call(prompt, max_tokens=60, temperature=0.9)
    if result:
        # Clean up — take just the first sentence, strip quotes
        line = result.split("\n")[0].strip().strip('"').strip("'")
        return line
    return "The FSM stirs in silence today."


def generate_reading(transit_data):
    prompt = f"{SYSTEM_PROMPT}\n\n---\n\n{transit_data}\n\n---\n\nNow deliver today's Pastafarian reading:"

    result = ollama_call(prompt, max_tokens=1200, temperature=0.85)
    if result:
        return result
    return "[Ollama unavailable] The FSM is busy. Try again later. RAmen."


def get_daily_note_path():
    today = datetime.now()
    filename = today.strftime("%m-%d-%Y") + ".md"
    return DAILY_DIR / filename


def append_to_daily_note(glance, reading, transit_data):
    path = get_daily_note_path()
    today_str = datetime.now().strftime("%B %d, %Y")

    section = f"""
### 🍝 Daily Reading — {today_str}

> *{glance}*

<details>
<summary>Full reading</summary>

{reading}

<details>
<summary>Transit data</summary>

```
{transit_data}
```
</details>
</details>
"""

    if path.exists():
        content = path.read_text(encoding="utf-8")
        # Don't duplicate if already run today
        if "### 🍝 Daily Reading" in content:
            print(f"Reading already exists in {path.name} — skipping.")
            return
        path.write_text(content + section, encoding="utf-8")
        print(f"Appended reading to {path.name}")
    else:
        # Create minimal daily note with reading
        new_content = f"""#daily

[[🎯aHome HUB]] | [[Journal hub]] | [[Dream Journal Hub]] | [[Routines]] | [[Quotes]]

🤖 Current Focus:
-
---
### Notes:
1.
### Brain dump:
-
{section}"""
        path.write_text(new_content, encoding="utf-8")
        print(f"Created {path.name} with reading")


def main():
    print("🍝 Computing transits...")
    transit_data = compute_transits()
    print(transit_data)

    print("\n🍝 Generating day-at-a-glance...")
    glance = generate_glance(transit_data)
    print(f"Glance: {glance}")

    print("\n🍝 Generating full Pastafarian reading via Ollama...")
    reading = generate_reading(transit_data)
    print("\n--- READING ---")
    print(reading)

    print("\n🍝 Appending to daily note...")
    append_to_daily_note(glance, reading, transit_data)
    print("Done. RAmen.")


if __name__ == "__main__":
    main()
