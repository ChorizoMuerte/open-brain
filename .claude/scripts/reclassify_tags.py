#!/usr/bin/env python3
"""
Reclassify #permanent tags on imported Apple Notes to match
your Obsidian tag system.

**Public template:** customize `PEOPLE_NAMES` locally — do not ship real names.
"""

import os
import re
from pathlib import Path

SB = str(Path(__file__).resolve().parents[2] / "1. 🎯 Second Brain🧠")

# Keywords for classification
PEOPLE_KEYWORDS = ['meeting with', 'call with', 'private', 'info\n', 'notes\n', 'meetings\n',
                   'gift ideas', 'job title', 'contact']
PEOPLE_NAMES = ['example contact one', 'example contact two']

RECIPE_KEYWORDS = ['recipe', 'ingredients', 'instructions', 'tablespoon', 'teaspoon',
                   'cups of', 'bake', 'oven', 'cook', 'stir', 'cheese bread',
                   'lasagna', 'tofu', 'bread recipe', 'rice pudding', 'shortbread',
                   'oat milk', 'mushroom', 'tomato', 'strawberr']

BOOK_KEYWORDS = ['by james clear', 'by tiago forte', 'by david butler',
                 'by dr gabor', 'by jesse danger', 'dungeon crawler',
                 'feynman lectu', 'atomic habits', 'building the second brain',
                 'exploring pain', 'myth of normal', 'blinks']

PROJECT_KEYWORDS = ['project', 'marketing', 'website', 'camp ad', 'fundraiser',
                    'pricing', 'onboarding', 'membership', 'coo dashboard',
                    'speed run', 'roadmap', 'event', 'comp notes',
                    'ardv', 'wct', 'apex denver', 'outrun']

MEETING_KEYWORDS = ['meeting', 'agenda', 'action items', 'discussion',
                    'owners meeting', 'admin meeting', 'coaching']

HUB_KEYWORDS = ['hub', 'HUB']

HEALTH_KEYWORDS = ['pain', 'injury', 'doctor', 'health insurance', 'hemeroid',
                   'concentra', 'wellbutrin', 'body check', 'stretches',
                   'back pain', 'knee pain', 'psychedelic', 'breath work']

LEARNING_KEYWORDS = ['how to', 'learn', 'lesson', 'tutorial', 'cheat sheet',
                     'ai', 'security', 'welding', 'harmonica']

def classify_note(title, body):
    """Determine the best tag based on title and content."""
    combined = (title + '\n' + body).lower()

    # Check specific categories in priority order
    for name in PEOPLE_NAMES:
        if name in combined:
            return '#reference/people'
    for kw in PEOPLE_KEYWORDS:
        if kw in combined and any(word in title.lower() for word in
            ['meeting', 'call', 'private', 'brett', 'jared', 'alex', 'karen',
             'felix', 'bethel', 'joey', 'julian', 'zach', 'ryan', 'chris',
             'delena', 'brody', 'bryan']):
            return '#reference/people'

    for kw in RECIPE_KEYWORDS:
        if kw in combined:
            return '#reference/recipe'

    for kw in BOOK_KEYWORDS:
        if kw in combined:
            return '#literature/books'

    for kw in HUB_KEYWORDS:
        if kw in title:
            return '#hub'

    for kw in MEETING_KEYWORDS:
        if kw in title.lower():
            return '#meeting'

    for kw in PROJECT_KEYWORDS:
        if kw in title.lower():
            return '#project'

    for kw in HEALTH_KEYWORDS:
        if kw in combined:
            return '#reference/health'

    for kw in LEARNING_KEYWORDS:
        if kw in combined:
            return '#reference/concept'

    # Default
    return '#reference/concept'

def reclassify_note(filepath):
    """Read a note, reclassify #permanent tag, write back."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    if '#permanent' not in content:
        return None, None

    # Only process imported notes (have Apple Notes origin)
    if 'Originated: Apple Notes/' not in content:
        return None, None

    title = os.path.splitext(os.path.basename(filepath))[0]
    new_tag = classify_note(title, content)

    if new_tag == '#permanent':
        return None, None

    # Replace the tag
    new_content = content.replace('#permanent', new_tag, 1)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

    return title, new_tag

def main():
    print("=== Reclassifying #permanent tags on imported notes ===\n")

    reclassified = {}
    unchanged = 0
    total_permanent = 0

    for filename in sorted(os.listdir(SB)):
        if not filename.endswith('.md'):
            continue
        filepath = os.path.join(SB, filename)
        title, new_tag = reclassify_note(filepath)
        if title:
            reclassified.setdefault(new_tag, []).append(title)
        elif new_tag is None:
            # Check if it had #permanent at all
            with open(filepath, 'r', encoding='utf-8') as f:
                if '#permanent' in f.read() and 'Originated: Apple Notes/' in open(filepath).read():
                    unchanged += 1

    total = sum(len(v) for v in reclassified.values())
    print(f"Reclassified: {total} notes\n")

    for tag, notes in sorted(reclassified.items()):
        print(f"  {tag} ({len(notes)} notes)")
        for n in notes[:10]:
            print(f"    - {n}")
        if len(notes) > 10:
            print(f"    ... and {len(notes) - 10} more")

    print(f"\n  Left as #permanent: {unchanged} (non-imported notes)")

if __name__ == "__main__":
    main()
