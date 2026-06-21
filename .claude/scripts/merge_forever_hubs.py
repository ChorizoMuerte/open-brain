#!/usr/bin/env python3
"""
Merge ✱ Forever Notes hub notes into existing monthly/quarterly notes,
fix nav bars, remove duplicate day entries, then delete the ✱ source files.
"""

import os
import re
from pathlib import Path

SB = str(Path(__file__).resolve().parents[2] / "1. 🎯 Second Brain🧠")

NAV_BAR = """[[🎯aHome HUB]] ✱ [[Journal hub]]
[[Q1]] | [[Q2]] | [[Q3]] | [[Q4]]

---
"""

# Goals/content extracted from ✱ month notes (only ones with real content)
MONTH_GOALS = {
    'Feb': """
### 2025 Goals (from Apple Notes)
- Birthday
""",
    'Mar': """
### 2025 Goals (from Apple Notes)
- Started using notes and reminders for the second brain
- Finish a general structure for reminders
- Have a clean room, car, office, and headspace
- Feel on top of meetings
- Progression in the website and Zen Planner
""",
    'Apr': """
### 2025 Goals (from Apple Notes)
- Meeting notes
- Create template
- Website
- Learn to a wheelie
- Jump uni
- Skate backwards and grind
""",
    'May': """
### 2025 Summary (from Apple Notes)
- Did not set month goals
- This month was stacked
- Chase tag prep — sprained a rib
- Chase tag comp in Cali
- Competition at Apex Denver
- Fundraiser
- Jackie and I split things off
- Bought the Frontier pass
- Bought a helmet for EUC
- Planted my garden for the summer
- I love my life and I want to continue grinding to create the life I can only dream of
""",
    'Jun': """
### 2025 Goals (from Apple Notes)
- **Body**: Flexibility (start stretching daily), Strength (morning lift routine)
- **Wheels**: Ride any wheel device — unicycle, minibike, kick bike, rollerblading
- **Music**: Learn the harmonica
- **Productivity**: Clean calendar, functional email
- **Nutrition**: Kale in as many meals as possible, smoothies
""",
}

Q_GOALS = {
    'Q2': """
### 2025 Goals (from Apple Notes)
**Personal**
- Get health insurance figured out
- Taxes feel complete
- Start the garden

**Apex**
- Website functional
- Start marketing intro
- Client experience feels good for youth

**Health**
- Wake up at 8:00

**Skills**
- Poi (two poi one hand), get closer to juggling
- Parkour: roll, chase egg, prep flips for summer
- Conditioning: assault bike 20 min, weights back on rack
""",
}

def ensure_nav_bar(filepath, content):
    """Add nav bar if the file doesn't have one."""
    if '[[🎯aHome HUB]]' in content or '[[Journal hub]]' in content:
        return content
    return NAV_BAR + "\n" + content

def remove_duplicate_days(content):
    """Remove duplicate Day entries — keep first occurrence only."""
    lines = content.split('\n')
    seen_days = {}
    new_lines = []
    for line in lines:
        match = re.match(r'^- \*\*Day (\d+)\*\*:', line)
        if match:
            day = match.group(1)
            line_content = line.strip()
            if day in seen_days:
                # Check if it's an exact duplicate
                if seen_days[day] == line_content:
                    continue  # skip duplicate
                # Different content for same day — keep it but mark
                # Actually just skip exact duplicates, keep different ones
                if line_content in seen_days.get(day + '_all', []):
                    continue
                seen_days.setdefault(day + '_all', []).append(line_content)
            else:
                seen_days[day] = line_content
                seen_days.setdefault(day + '_all', []).append(line_content)
        new_lines.append(line)
    return '\n'.join(new_lines)

def clean_location_boilerplate(content):
    """Strip address/weather/time boilerplate from inline entries."""
    # Pattern: "2015 S Irving St Denver CO 80219 United States 85°F and Sunny 11:05 AM"
    # or similar location + weather + time strings
    content = re.sub(
        r'\d+.*?(?:United States|Canada)\s*\d*°?F?\s*(?:and\s+)?(?:Sunny|Cloudy|Mostly Sunny|Mostly Cloudy|Partly Cloudy|Clear|Rainy|Overcast)?\s*\d*:?\d*\s*(?:AM|PM)?\s*',
        '', content
    )
    # Clean up resulting double spaces and empty label sequences
    content = re.sub(r'(Notes|Dump|Todo|Journal|Dream Journal)\s*-?\s*', '', content)
    # Clean remaining " - " sequences
    content = re.sub(r'\s*-\s*-\s*', ' ', content)
    return content

def process_monthly_note(month_abbrev):
    filepath = os.path.join(SB, f"{month_abbrev}.md")
    if not os.path.exists(filepath):
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # Ensure nav bar
    content = ensure_nav_bar(filepath, content)

    # Remove duplicate day entries
    content = remove_duplicate_days(content)

    # Clean location boilerplate from inline entries
    content = clean_location_boilerplate(content)

    # Add goals if available
    if month_abbrev in MONTH_GOALS:
        goals = MONTH_GOALS[month_abbrev]
        if goals.strip() not in content:
            # Add goals under the 2025 heading
            if '# 2025' in content:
                content = content.replace('# 2025', f'# 2025\n{goals}', 1)
            else:
                content += f"\n# 2025\n{goals}\n"

    # Clean up excessive whitespace
    content = re.sub(r'\n{4,}', '\n\n\n', content)
    content = re.sub(r'^\s+$', '', content, flags=re.MULTILINE)

    # Remove empty day entries (lines where content is all whitespace after Day XX:)
    content = re.sub(r'^- \*\*Day \d+\*\*:\s*$\n?', '', content, flags=re.MULTILINE)

    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def process_quarterly_note(q_name):
    filepath = os.path.join(SB, f"{q_name}.md")
    if not os.path.exists(filepath):
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    if q_name in Q_GOALS:
        goals = Q_GOALS[q_name]
        if goals.strip() not in content:
            if '# 2025' in content:
                content = content.replace('# 2025', f'# 2025\n{goals}', 1)
            elif '# 2026' in content:
                content = content.replace('# 2026', f'# 2025\n{goals}\n\n# 2026', 1)
            else:
                content += f"\n# 2025\n{goals}\n"
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
    return False

def delete_source_files():
    """Delete all ✱ Forever Notes hub files that have been merged."""
    files_to_delete = [
        '✱ January.md', '✱ February.md', '✱ March.md', '✱ April.md',
        '✱ May.md', '✱ June.md', '✱ July.md', '✱ August.md',
        '✱ September.md', '✱ October.md', '✱ November.md', '✱ December.md',
        '✱ Q1.md', '✱ Q2.md', '✱ Q3.md', '✱ Q4.md',
        '✱ Years.md', '✱ Home.md',
    ]
    deleted = 0
    for f in files_to_delete:
        filepath = os.path.join(SB, f)
        if os.path.exists(filepath):
            os.remove(filepath)
            deleted += 1
            print(f"  Deleted: {f}")
    return deleted

def main():
    print("=== Merging ✱ hub notes into existing monthly/quarterly notes ===\n")

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    for m in months:
        changed = process_monthly_note(m)
        status = "✓ updated" if changed else "  no changes"
        print(f"  {status}: {m}.md")

    quarters = ['Q1', 'Q2', 'Q3', 'Q4']
    for q in quarters:
        changed = process_quarterly_note(q)
        status = "✓ updated" if changed else "  no changes"
        print(f"  {status}: {q}.md")

    print(f"\n=== Deleting merged ✱ source files ===")
    deleted = delete_source_files()
    print(f"\nDone: {deleted} source files deleted")

if __name__ == "__main__":
    main()
