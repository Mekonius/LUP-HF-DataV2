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

## User decisions — 11 September 2026

- Intended use: school year 2026/27 and onwards, including existing cohorts. The user identifies their existing framework as `10.41`; its exact official title, effective date and relation to a regulation/education order remain unverified. Do not silently equate a school year with a new legal curriculum or replace existing subject numbers.
- Preserve all existing H1–H6 placements and splits because they are tied to staffing/schedules. Alternative proposals belong ONLY in `redaktion/FORSLAG-fagopdeling.md` until separately approved.
- The user authorizes specific drafts for missing assessment basis, criteria, feedback, 12/02 descriptors and percentage weights. Preserve sourced weights; new proposed sets must total 100 %. Do not infer official assessment forms or examination rules.
- The user also authorizes inspirational LOCAL learning-goal drafts for the three H1 subjects whose formal goals are missing (17678, 16853, 16471). Use the visible label `AI INDHOLD – forslag til lokale læringsmål (inspiration)`, retain the missing-formal-goals warning, and explicitly distinguish proposals from official target points. Do not invent official target-point numbers or mark the formal-source task complete because a draft exists.
- The user has no H6 project/examination documentation. H6 additions are local teaching/project drafts only, not official examination requirements or invented examination weightings.
- USER CORRECTION: Visible AI labels are ONLY for new proposals filling concrete gaps, including local-goal inspiration, and explicit new replacements for defective source text. Do NOT retroactively label all existing purpose/didactic descriptions or blanket-classify the book. The previous 143 broad wrappers were an overreach and have been removed without changing their text. Never reintroduce this rule or the former audit requirement to label every purpose/didactic section.
- Each in-scope NEW proposal must be visibly delimited in Markdown, HTML, PDF and DOCX. Use `::: {.ai-indhold}`, a bold `AI INDHOLD – forslag til faglig godkendelse` start label (or the local-goal inspiration label) and a bold `AI INDHOLD – SLUT` end label. Keep existing content and shared standards outside the block. Never rely on a hidden comment or colour alone. Unmarked baseline text is not proof of human authorship or approval; labels are a targeted review aid, not a complete authorship history.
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

All 73 subject placements identified in the 77-page source have individual `.md` fragments and are included in both the subject overview and chapter 5. Their placement, titles, anchors and official assessment fields have been preserved. Every subject has the fixed heading structure, purpose and local didactic description. Existing purpose/didactic content is NOT blanket-labelled; only new gap-filling proposals and replacements are labelled, per the user's correction. Formal target alignment remains unverified.

The backlog is maintained in `00-redaktionel-prioriteringsliste.md`. On 11 September 2026 the user authorized clearly marked AI proposals. There are now new assessment/feedback/weight drafts in 32 placements: 22 previously empty bases received drafts; 7 existing unweighted bases received separate proposed weight tables; 11 criteria sections and 11 feedback sections received new/replacement drafts. All 71 explicit weight sets sum to 100 percent (44 existing sets and 27 AI-proposed sets). The two H6 project drafts intentionally contain no proposed official examination weights. Nine assessment forms remain unknown and three retain ambiguous combined labels. None of this is a human approval.

Cloud 12/02 text about Packet Tracer and H3 GUI database criteria have been moved into source-archive HTML comments and replaced in the reader view with visibly marked subject-relevant AI proposals. Keep those archives for human comparison. Other possible source mismatches, including H1 Clientside's JavaScript/DOM assessment and H3 GUI feedback, remain on the backlog. There are currently 94 targeted AI blocks and 109 editorial comments in the subject files; 143 retroactive wrappers were removed without changing their content.

Run `python3 scripts/audit_content.py` for a read-only content/provenance check. After narrowing AI labels, expect 94 visible start/end pairs, 73 subject anchors and 7 HTML pages. Full visual PDF/DOCX QA remains pending. On this macOS host, rendering inside the sandbox can fail because Quarto's Sass cache is in the user's Library/Caches; a normally authorized render succeeded without changing project settings or repurposing HOME.

The three H1 subjects 17678, 16853 and 16471 now have visibly marked inspirational local learning-goal drafts and a short didactic progression. They still retain an explicit missing-formal-objectives notice pending verification of the applicable education order; drafting local goals does not resolve the official source gap. The school year and inclusion of existing cohorts are decided, but the `10.41` reference is unresolved. Cybersecurity is already included in regulation 177/2025, not newly added by 182/2026. This book still covers ITS/DTI/DTP and their Cybersecurity Operations placements, not a newly created full cybersecurity-specialisation curriculum.
