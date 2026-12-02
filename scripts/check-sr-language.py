#!/usr/bin/env python3
"""
Checks SR (Serbian ekavica) text in recipes-data.js and translations.js
for Croatian/ijekavica forms. Run as pre-commit hook or standalone.
"""
import re, sys, os

CROATIAN_PATTERNS = [
    (r'grižnja',    'griža'),
    (r'provjeri',   'proveri'),
    (r'provjeriti', 'proveriti'),
    (r'uvijek',     'uvek'),
    (r'ovdje',      'ovde'),
    (r'odavdje',    'odavde'),
    (r'nigdje',     'nigde'),
    (r'svugdje',    'svugde'),
    (r'bijel',      'beo/bela'),
    (r'lijepo?\b',  'lepo'),
    (r'savjest',    'savest'),
    (r'osjećaj',    'osećaj'),
    (r'sjećan',     'sećan'),
    (r'htjeti',     'hteti'),
    (r'vidjeti',    'videti'),
    (r'sjediti',    'sedeti'),
    (r'mlijeko',    'mleko'),
    (r'cvijet',     'cvet'),
    (r'vjetar',     'vetar'),
    (r'djeca\b',    'deca'),
    (r'djelo\b',    'delo'),
    (r'donijeti',   'doneti'),
    (r'iznijeti',   'izneti'),
    (r'prenijeti',  'preneti'),
    (r'snijeg',     'sneg'),
    (r'grije\b',    'greje'),
    (r'vrijedi',    'vredi'),
    (r'kruh\b',     'hleb'),
    (r'netko\b',    'neko'),
    (r'nitko\b',    'niko'),
    (r'štogod\b',   'štagod'),
    (r'crijevo',    'crevo'),
    (r'posjet',     'poseta'),
    (r'riječima',   'rečima'),
    (r'brijem\b',   'brijem (ok?)'),
]

TARGET_FILES = [
    'js/recipes-data.js',
    'js/translations.js',
]

errors = []

for rel_path in TARGET_FILES:
    path = os.path.join(os.path.dirname(__file__), '..', rel_path)
    if not os.path.exists(path):
        continue
    with open(path, encoding='utf-8') as f:
        lines = f.readlines()
    for i, line in enumerate(lines, 1):
        for pattern, correct in CROATIAN_PATTERNS:
            if re.search(pattern, line, re.IGNORECASE):
                errors.append(f"  {rel_path}:{i}: '{pattern}' → treba '{correct}'\n    {line.strip()[:100]}")

if errors:
    print("❌ Pronađene hrvatske/ijekavičke reči u srpskom tekstu:\n")
    for e in errors:
        print(e)
    print(f"\nUkupno: {len(errors)} problem(a). Ispravi pre commita.")
    sys.exit(1)
else:
    print("✅ Srpski tekst je čist — nema kroatizama.")
    sys.exit(0)
