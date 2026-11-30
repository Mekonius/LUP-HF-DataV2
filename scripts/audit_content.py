#!/usr/bin/env python3
"""Read-only checks of subject structure, AI provenance and proposed weights."""
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = sorted(ROOT.glob('H[1-6]/*.md'))
errors = []
counts = Counter(subjects=len(FILES))
anchors = []
variables = set(re.findall(r'^([\w-]+):', (ROOT / '_variables.yml').read_text(), re.M))

def visible(text):
    return re.sub(r'<!--.*?-->', '', text, flags=re.S)

def body(text, heading):
    found = re.search(r'^' + re.escape(heading) + r'\n(.*?)(?=^#{3,5} |\Z)', text, re.M | re.S)
    return found.group(1) if found else ''

for path in FILES:
    rel = path.relative_to(ROOT).as_posix()
    source = path.read_text()
    text = visible(source)
    counts['editorial_notes'] += source.count('<!-- REDAKTION:')
    headings = re.findall(r'^(#{1,6}) (.+)$', text, re.M)
    if not headings or headings[0][0] != '###' or sum(level == '###' for level, _ in headings) != 1:
        errors.append(f'{rel}: skal have én indledende ###-fagtitel')
    if any(len(level) not in (3, 4, 5) for level, _ in headings):
        errors.append(f'{rel}: forkert overskriftsniveau')
    anchors.extend(re.findall(r'\{#([\w-]+)\}', text))
    for name in re.findall(r'\{\{< var ([\w-]+) >\}\}', text):
        if name not in variables: errors.append(f'{rel}: ukendt variabel {name}')
    for heading in [
        '#### Konkretisering af formål og indhold i undervisningen',
        '#### Læringsmål og didaktisk opbygning',
        '#### Løbende evaluering og feedback i undervisningen',
        '##### Bedømmelsesgrundlag', '##### Bedømmelseskriterier',
        '##### Væsentlige og uvæsentlige mangler',
    ]:
        if not body(text, heading).strip(): errors.append(f'{rel}: mangler {heading}')
    blocks = re.findall(r'^::: \{\.ai-indhold\}\n(.*?)^:::\s*$', text, re.M | re.S)
    starts = text.count('::: {.ai-indhold}')
    counts['ai_blocks'] += starts
    if len(blocks) != starts or text.count('**AI INDHOLD – SLUT**') != starts:
        errors.append(f'{rel}: ubalancerede AI-markeringer')
    for block in blocks:
        if not block.startswith('**AI INDHOLD – ') or not block.rstrip().endswith('**AI INDHOLD – SLUT**'):
            errors.append(f'{rel}: AI-blok mangler synlig start/slut')
        if re.search(r'^#{1,6} ', block, re.M): errors.append(f'{rel}: overskrift inde i AI-blok')
    for label in ['AI INDHOLD – tidligere udkast', 'AI INDHOLD – bearbejdning af vejledning og lokal opdeling']:
        if label in text:
            errors.append(f'{rel}: bred eftermarkering af eksisterende indhold skal fjernes')
    assessment = text.split('#### Løbende evaluering og feedback', 1)[-1]
    if 'AI INDHOLD – forslag til faglig godkendelse' in assessment: counts['assessment_draft_files'] += 1
    for key, heading in [('basis', '##### Bedømmelsesgrundlag'), ('criteria', '##### Bedømmelseskriterier'), ('feedback', '#### Løbende evaluering og feedback i undervisningen')]:
        if 'AI INDHOLD – forslag til faglig godkendelse' in body(text, heading): counts['draft_' + key] += 1
    basis = body(text, '##### Bedømmelsesgrundlag')
    weights = [float(n.replace(',', '.')) for line in basis.splitlines() if line.startswith(('- ', '|')) for n in re.findall(r'(\d+(?:[.,]\d+)?)\s*%', line)]
    if weights:
        counts['weight_sets'] += 1
        if abs(sum(weights) - 100) > .001: errors.append(f'{rel}: vægte summerer til {sum(weights)}')
    elif path.name.startswith(('6259-', '6279-')):
        counts['h6_without_exam_weights'] += 1
        if 'ikke et officielt prøvegrundlag' not in basis: errors.append(f'{rel}: mangler H6-afgrænsning')
    else: errors.append(f'{rel}: intet vægtsæt eller begrundet undtagelse')
    if 'DER MANGLER BEDØMMELSESGRUNDLAG' in text: counts['missing_basis'] += 1
    if 'Afventer faglig kontrol' in text: counts['unknown_form'] += 1
    if 'Delkarakter/standpunktskarakter' in text: counts['combined_form'] += 1
    if 'Formelle læringsmål afventer kildekontrol' in text: counts['explicit_missing_formal_goals'] += 1
    goals = body(text, '#### Læringsmål og didaktisk opbygning')
    if 'AI INDHOLD – forslag til lokale læringsmål (inspiration)' in goals:
        counts['local_goal_inspiration_files'] += 1
        if 'Formelle læringsmål afventer kildekontrol' not in goals:
            errors.append(f'{rel}: inspirationsmål mangler varsel om formel kildekontrol')
        if 'ikke officielle' not in goals.lower():
            errors.append(f'{rel}: inspirationsmål skal skelnes tydeligt fra officielle mål')

if len(anchors) != len(set(anchors)) or len(anchors) != len(FILES):
    errors.append('Fagankre er ikke entydige eller der mangler ankermål')
chapter = (ROOT / '05-laeringsmaal-og-bedoemmelse.md').read_text()
includes = re.findall(r'\{\{< include\s+(H[1-6]/[^\s>]+)', chapter)
if Counter(includes) != Counter(p.relative_to(ROOT).as_posix() for p in FILES):
    errors.append('Kapitel 5 inkluderer ikke præcis de eksisterende fagfiler én gang')
overview = (ROOT / '02-opbygning-fagstruktur.md').read_text()
targets = re.findall(r'05-laeringsmaal-og-bedoemmelse\.md#([\w-]+)', overview)
if Counter(targets) != Counter(anchors): errors.append('Fagoversigten matcher ikke fagankrene')

print('INDHOLDSKONTROL (ikke en faglig godkendelse)')
for key, value in sorted(counts.items()): print(f'{key}: {value}')
for error in errors: print('FEJL:', error)
print('OK' if not errors else f'{len(errors)} fejl')
sys.exit(bool(errors))
