# CMR Research Audit Toolkit

## Purpose

This toolkit standardises structured source recording and repeatable checks for AML category research. It complements manual source investigation and the Markdown quality checker. It does not automate discovery or certify evidence.

The shared engine and CLI use Python's standard library. No third-party package is required. The AML scope is held in the versioned profile at [aml.json](../../config/audit/profiles/aml.json).

## Register

Start from [the AML register template](../../data/research/aml-register.template.json). Maintain one focused register per category. The first populated register is [emergency and safety](../../data/research/aml-emergency-safety-register.json). Add reviewed category records to their matching register and submit them with the relevant audit documentation.

The register contains sources, one record per exact source, and assessments, one record per municipality and category. Canonical municipality and category lists must remain consistent.

Required source fields: id, title, publisher, url, municipalities, categories, source_type and checked_on.

Record exact resource/layer ID, licence name/version/URL, format, CRS, spatial coverage, feature dates, metadata update date, document date, operational state and validity dates whenever available. Unknown values stay unknown.

Required assessment fields: municipality, category, evidence, source_ids, reviewed_on and search_scope. The evidence field is a list of one or more codes, such as [P, H], because a municipality/category can have multiple evidence types. The '-' code must appear alone.

Evidence codes:
- R: exact dataset record identified.
- S: public GIS service or relevant map layer identified or inspected.
- P: official portal/category evidence, without an exact reusable dataset/layer.
- H: historical, planning or secondary evidence.
- -: no category-specific evidence recorded after a documented search.

A missing assessment means Not assessed. It must never be converted automatically to -.

## Commands

Run from the repository root:

```bash
python -m cmr_audit --help
python -m cmr_audit research validate --profile aml --register data/research/aml-register.template.json --format json
python -m cmr_audit research coverage --profile aml --register data/research/aml-register.template.json
python scripts/validate_sources.py --register data/research/aml-register.template.json
python scripts/check_coverage.py --register data/research/aml-register.template.json
python scripts/generate_matrix.py --register data/research/aml-register.template.json --output /tmp/aml-matrix-draft.md
python scripts/generate_audit_report.py --register data/research/aml-register.template.json --output /tmp/aml-audit-report.md
python -m unittest discover -s tests -p "test_research_audit.py" -v
```

The shared command supports stable JSON output with `--format json` and concise human-readable output by default. The four legacy wrapper scripts remain supported and retain their existing arguments and output behaviour during migration.

The template intentionally contains no evidence. Coverage reports all 198 municipality/category pairs as unassessed. The emergency and safety register contains 18 reviewed municipality/category assessments. Other existing narrative audits are not silently converted into structured records. Add them only after extracting and checking each source and assessment.

## Checks

The validator checks canonical lists, unique IDs, required fields, HTTP(S) URLs, ISO dates, source types, licence states, operational states, municipality/category references and assessment-to-source consistency. Missing resource IDs, exact licence details, feature dates on dataset/service records or CRS values produce warnings. Non-geospatial documents and directories do not require feature dates.

The coverage command lists unassessed pairs. The matrix generator labels these cells Not assessed. The report summarises evidence codes, unassessed areas and metadata warnings.

## Boundaries

The toolkit does not crawl websites, scrape portals, call APIs, download datasets, contact providers or use credentials. It does not decide source authority, completeness, freshness, legal reuse, facility operation, accessibility or product readiness. It never upgrades evidence codes automatically.

A passing validation means the register is structurally consistent, not that its claims are true. Acquisition, caching, transformation, integration, redistribution, publication and deployment retain separate approval gates.

## Maintenance

Update the versioned region profile and its register template together. Add tests for each new validation rule. The shared engine reads administrative units, category IDs and legacy field mappings from the selected profile. New profiles can use generic `administrative_units` and `administrative_unit` fields without editing engine code. Keep scripts/check_docs.py as the Markdown integrity checker; this toolkit validates research records and category coverage separately.
