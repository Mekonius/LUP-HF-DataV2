# Codex project guide

## Purpose

This project modernizes AARHUS TECH's local teaching plan for the Data and Communication programme. The public document must remain recognizably aligned with the structure used in the personvognsmekaniker LUP while the source is split into reusable Markdown files.

## Authoritative references

- Data LUP source: `/Users/mr.leafstick/Downloads/lup-hf-data.pdf` (77 pages, printed 25 April 2025).
- Older subject template: `/Users/mr.leafstick/Downloads/LUP2022 data 16471 - Grundlæggende_programmering.pdf`.
- Structural reference: `/Users/mr.leafstick/Downloads/2026 260903 LUP HF - Personvognsmekaniker - Igangværende skabelon.docx`.
- Supplementary subject guide: `https://iu.dk/media/cc1h4vhk/undervisningsvejledning-data-og-kommunikationsuddannelsen.pdf`.
- Official education-order selector: `https://hentdata.stil.dk/uddannelser` (education 1205; select the applicable effective date).
- Current regulation for starts/transfers from 1 August 2026: `https://www.retsinformation.dk/eli/lta/2026/182`.
- Regulation retained for starts/transfers before 1 August 2026: `https://www.retsinformation.dk/eli/lta/2025/177`, subject to any local transition arrangement.

Do not change the reference files. Do not invent formal learning objectives, official assessment forms, legal references, or subject placement. If a source value is missing or ambiguous, retain a `REDAKTION:` comment and a visible warning where it affects validity. User-authorized local assessment proposals are allowed under the provenance rules below; they are not official requirements.

## Scope decision — 1 December 2026

- The local teaching plan covers IT-supporter and the infrastructure and programming specialisations. Do not write or publish a local teaching plan for the cybersecurity specialisation: the school has not yet run that teaching, so there is no local practice to document. Its separate subject allocation is retained only in `arkiv/cybersikkerhed-fagfordeling.md` as planning material, outside the Quarto book.
- Keep subject 17509 Cybersecurity Operations in its existing DTI and DTP placements. It is an individual subject in those specialisations, not a local teaching plan for the cybersecurity specialisation.
- Treat Big Data subjects 20556 (H3) and 20555 (H4) as separate subjects, each with its own standpunktskarakter, according to the user's 1 December 2026 decision. Do not describe 20556 as a delkarakter for 20555.
- The user reports having reviewed the H3 and H5 subject files and directs removal of their visible AI labels. Preserve the subject text and record the label removal in the editorial workflow and Git history. Do not describe the resulting text as human-authored solely because a label was removed.
- The H3 Scrum proposal from the earlier branch has been integrated into `03-indhold-i-undervisningen-generelt.md` and the five existing H3 programming subjects without reintroducing AI labels. It remains a shared didactic framework, not an additional official subject.
- Use the same general H6 project structure in DTI and DTP, retaining each specialisation's subject numbers and technical examples. This does not establish official examination rules; both files still defer to the applicable official sources.

## Earlier user decisions — 11 September 2026

- Intended use: school year 2026/27 and onwards, including existing cohorts. The user identifies their existing framework as `10.41`; its exact official title, effective date and relation to a regulation/education order remain unverified. Do not silently equate a school year with a new legal curriculum or replace existing subject numbers.
- Preserve all existing H1–H6 placements and splits because they are tied to staffing/schedules. Alternative proposals belong ONLY in `redaktion/FORSLAG-fagopdeling.md` until separately approved.
- When the education order offers the same subject at several selectable levels, use the second-highest available level. For a 2/3/4 range this means level 3; for a 2/3 range it means level 2; and for a 3/4 range it means level 3. Record the chosen level in the subject facts table.
- The user authorizes specific drafts for missing assessment basis, criteria, feedback, 12/02 descriptors and percentage weights. Preserve sourced weights; new proposed sets must total 100 %. Do not infer official assessment forms or examination rules.
- The user also authorizes inspirational LOCAL learning-goal drafts for H1 subjects whose formal goals are missing. The former subject 16853 is now current subject 22248, whose official goals have been sourced from the 2026 education order. Use the visible label `AI INDHOLD – forslag til lokale læringsmål (inspiration)` only where formal goals remain missing, retain the missing-formal-goals warning, and explicitly distinguish proposals from official target points. Do not invent official target-point numbers or mark the formal-source task complete because a draft exists.
- The user has no H6 project/examination documentation. H6 additions are local teaching/project drafts only, not official examination requirements or invented examination weightings.
- USER CORRECTION: Visible AI labels are ONLY for new proposals filling concrete gaps, including local-goal inspiration, and explicit new replacements for defective source text. Do NOT retroactively label all existing purpose/didactic descriptions or blanket-classify the book. The previous 143 broad wrappers were an overreach and have been removed without changing their text. Never reintroduce this rule or the former audit requirement to label every purpose/didactic section.
- Each NEW proposal that still awaits review must be visibly delimited in Markdown, HTML, PDF and DOCX. Use `::: {.ai-indhold}`, a bold `AI INDHOLD – forslag til faglig godkendelse` start label (or the local-goal inspiration label) and a bold `AI INDHOLD – SLUT` end label. Keep existing content and shared standards outside the block. The user-reviewed H3 and H5 text is the explicit exception recorded above; do not reinsert its former labels. Never rely on a hidden comment or colour alone for new proposals. Unmarked baseline text is not proof of human authorship or approval; labels are a targeted review aid, not a complete authorship history.
- Human review does not erase AI provenance. Record reviewer/date/status separately; a human-written replacement may have `MENNESKESKREVET` provenance only when confirmed by that author.

## Required document structure

The official reader-facing order mirrors the personvognsmekaniker template:

1. Referencer og links.
2. Opbygning og fagstruktur.
3. Indhold i undervisningen generelt.
4. Evaluering og bedømmelse generelt.
5. Læringsmål, didaktisk opbygning samt evaluering og bedømmelse for samtlige fag.

Use Markdown heading levels consistently:

- `#` for main chapters.
- `##` for subsections and subject groups.
- `###` for each individual subject.
- `####` for the subject's fixed sections.
- `#####` for assessment basis, assessment criteria, and material or immaterial deficiencies.

Do not promote a subject to `#` or `##`. This keeps every subject at the same level as in the personvognsmekaniker LUP and makes the level-three table of contents useful.

If a subject has no actual points under `##### Bedømmelsesgrundlag`, insert a fenced div with the class `missing-bedoemmelsesgrundlag`, `custom-style="Heading 1"`, and the text `DER MANGLER BEDØMMELSESGRUNDLAG`. It must look like Heading 1 but must not be a literal `#` heading, because that would close the subject section and corrupt the document hierarchy.

## Subject file contract

Every subject placement has one plain `.md` file under `H1` through `H6`. If the same subject number occurs on several main courses, specialisations, or parts, create separate files and add a clear suffix such as `-dtp`, `-dti`, or `-del-2`.

Subject files are fragments included by `05-laeringsmaal-og-bedoemmelse.md`; they are not standalone Quarto chapters. Therefore:

- begin directly with `### Fagnummer Fagets navn {#entydigt-id}`;
- place the initial `###` at the beginning of the line with no leading spaces; four leading spaces turn the subject into a code block and prevent PDF anchors from being created;
- do not add YAML front matter or another `#` heading;
- use a short facts table immediately below the subject title;
- keep the fixed sections in this order:
  1. `#### Konkretisering af formål og indhold i undervisningen`
  2. `#### Læringsmål og didaktisk opbygning`
  3. `#### Løbende evaluering og feedback i undervisningen`
  4. `#### Afsluttende bedømmelse (bedømmelsesform)`
  5. `##### Bedømmelsesgrundlag`
  6. `##### Bedømmelseskriterier`
  7. `##### Væsentlige og uvæsentlige mangler`

Use stable, unique ASCII anchors. Prefix the main-course level when the same subject occurs more than once, for example `{#h3-6277-projektstyring-its}`.

## Shared text and variables

Reusable wording belongs in the project-root `_variables.yml`. The current shared variables are:

- `feedback-standard`
- `karakter-12-standard`
- `karakter-02-standard`

Use Quarto variable shortcodes inside subject fragments, for example:

```text
{{< var feedback-standard >}}
```

Do not use nested file includes for shared wording inside subject fragments. Quarto can resolve those paths differently while expanding the book. Global variables avoid that ambiguity.

## Main files

- `_quarto.yml` defines the book, output formats, chapter order, and table-of-contents depth.
- `index.md` is the unnumbered cover and prototype notice.
- `00-redaktionel-prioriteringsliste.md` is the visible, unnumbered internal backlog. Keep its counts synchronized with the subject files and remove it from the official publication after all blockers are resolved.
- `01-` through `05-` are the official main chapters.
- `05-laeringsmaal-og-bedoemmelse.md` includes every subject fragment in the intended reading order.
- `02-opbygning-fagstruktur.md` contains the reader-facing subject overview and links to the unique anchors in chapter 5.
- `redaktion/SKABELON-fag.md` is the copyable authoring template.
- `99-redaktoervejledning.md` and `README.md` are editor documentation, not official chapters.
- `_resources/reference.docx` controls Word styling.
- `styles.scss` controls the HTML presentation.

All editable content files use `.md`, not `.qmd`. YAML, SCSS, shell, Python, DOCX, HTML, PDF, and JavaScript keep their normal technical extensions.

## Editing principles

- Preserve the meaning and terminology of the source LUP.
- Use `lærling` consistently in reader-facing prose unless a quoted source requires otherwise.
- Preserve the abbreviations ITS, DTI, and DTP in compact tables; spell out specialisations in prose where clarity benefits.
- Keep weights exactly as sourced, even if they appear to total more than 100 percent; flag the issue with a `REDAKTION:` comment instead of silently correcting it.
- Normalize decimal weights by multiplying by 100: `0.3` becomes `30 %`, `0.25` becomes `25 %`, and so on. Do not alter values that are already written as percentages.
- Normalize obvious layout noise from PDF extraction, but do not silently correct a substantive ambiguity.
- Keep paragraphs readable and use bullets for actual lists, not for ordinary prose.
- Under `Bedømmelsesgrundlag`, use the assessment element and its weight as the top-level bullet. Indent explanatory sentences beneath it with two spaces and `-`. Keep independent assessment elements at the top level.
- Give each subject a concrete, reader-facing purpose paragraph followed by approximately three bold subject themes with indented explanations.
- Describe the didactic progression from introduction through practical work to testing, documentation, or presentation. Use bold top-level steps with indented explanations.
- Give every existing assessment-basis bullet at least one indented explanation when the source provides enough evidence. Where the source lacks a basis, insert a user-authorized, visibly marked AI draft. Remove the missing-basis marker only once concrete proposed products/activities exist; this does not count as human approval.
- Links in the subject overview must point to the unique subject anchor in chapter 5.

## Subjects divided across main courses

Keep each local part in its own subject file and show the part explicitly in both the `###` title and the facts table, for example `1 af 2`. Add the IU guide's suggested main-course placement, duration, target-point range, theme, and source link when the guide provides them.

The current documented divisions are:

- Databaseprogrammering: H1 target points 2-9, H2 target points 10-17, H3 target points 18-22.
- Clientsideprogrammering: H1 target points 2-9, H2 target points 10-19.
- GUI-programmering: H2 target points 2-10, H3 target points 11-17.
- Objektorienteret programmering: H1 target points 2-10, H2 target points 11-19. The local LUP number 17681 differs from guide number 16880-2 and requires subject-matter verification.
- Serversideprogrammering: the guide assigns target points 2-15 to H3 and repeats 14-15 on H5. The local non-overlapping presentation uses 2-13 in part 1 and 14-15 in part 2 and must remain marked for verification.
- IT Service Management II: the guide gives no H3/H4 split. The local thematic proposal uses 1-4 in part 1 and 5-8 in part 2 and must remain marked for verification.

Never invent a split silently. If the guide does not assign an overall or remaining target point to a part, document the ambiguity in a `REDAKTION:` comment and verify it against the current education order before publication.

## Current 2026 subject identifiers

The 2026 project uses the current STIL identifiers. The following former identifiers from the 2022 source LUP have been migrated without changing their H1–H6 placement:

- 16853 → 22248 IT-Service Management I.
- 16859 → 22249 Serverteknologi - Linux.
- 16860 → 22250 Serverteknologi - Sårbarhedsanalyse; this is a substantive replacement, not only a renumbering.
- 16877 → 22252 IT Service Management II.
- 6245 → 22255 Sikkerhed: Firewall; this is a substantive replacement, not only a renumbering.
- 6252 → 22251 Netværksdesign.
- DTI final project/exam codes: 6259/6495, not 6259/6295.
- DTP final project/exam codes: 6279/6621, not 6279/6221.

The official 2026 goals are inserted for the migrated subjects. The local assessment text for 22250 and 22255 is a visibly AI-labelled replacement proposal and still requires subject-matter approval. For selectable levels, apply the user's second-highest-level rule and record the result explicitly. Subjects 16856, 16857 and 16858 are therefore set to level 3 in their current placements.

## Building and generated files

The user runs the build with:

```bash
./scripts/build.sh
```

`scripts/preview.sh` starts an HTML preview. Quarto writes final output to `_site/` as HTML, PDF, and DOCX. Treat `_site/`, `.quarto/`, root-level `site_libs/`, and root-level generated `.html` files as generated content. Never hand-edit them or use them as the source of truth.

Before considering a structural change complete, check that:

- no editable `.qmd` files remain;
- all subject files start with exactly one `###` title;
- no subject title or complete subject file is indented as a Markdown code block;
- every subject include resolves;
- all anchors are unique;
- the subject inventory and chapter 5 include list contain the same set of files;
- shared variable names are valid;
- no visible placeholder text appears in publishable content.

## Current migration status

All 73 subject placements identified in the 77-page source have individual `.md` fragments and are included in both the subject overview and chapter 5. Their H1–H6 placement remains unchanged. The instructor-updated files replaced many earlier AI drafts in H2–H6; always audit the current files instead of relying on historical counts.

As of 22 September 2026, all 12 H1 subject placements contain visible content in the eight fixed subject fields. H1 contains 29 targeted AI blocks: 9 purpose drafts, 8 local-learning-goal drafts, 4 local progression drafts for subjects whose official 2026 goals are now sourced, 5 proposed weight tables, the H1 Clientside 02 draft, and the two Cloudteknologi 12/02 replacement drafts. Every AI block has a visible start and end. Existing unmarked content has not been blanket-labelled.

Eight H1 local-goal sections state that formal objectives await source verification and that the local proposals are not official objectives. The official 2026 goals are now inserted for 22248 IT-Service Management I, 16856 Serverteknologi - Databaseserver at level 3, 16858 Serveradministration og sikkerhed at level 3 and 16864 Kundeservice; only their proposed local progression remains AI-labelled. The five new proposed H1 weight sets total 100 percent. Existing H1 weights were preserved; the flat weighted lists in Databaseprogrammering, Clientsideprogrammering, Serverteknologi-Databaseserver, Kundeservice and Objektorienteret programmering were made clearer with top-level weighted elements and indented explanations. H1 Cloudteknologi's former Packet Tracer descriptors remain archived in HTML comments and have visible subject-relevant AI replacements.

The backlog is maintained in `00-redaktionel-prioriteringsliste.md`. H2–H6 still contain the instructor versions with many `REDAKTION:` gaps and must be handled in later passes. Nine assessment forms remain unknown. The two H6 projects still have no approved local examination documentation or official proposed examination weights.

Run `python3 scripts/audit_content.py` for a read-only content/provenance check. The whole-project audit will continue to fail until H2–H6 are completed, but it should report no `FEJL: H1/...` lines. Full visual PDF/DOCX QA remains pending. The school year and inclusion of existing cohorts are decided, but the `10.41` reference remains unresolved. The cybersecurity specialisation is outside this LUP; subject 17509 remains in DTI and DTP.
