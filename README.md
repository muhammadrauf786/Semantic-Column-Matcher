# Semantic Column Matcher: Schema Matching, Honest Limits

A command line sketch that profiles two pandas tables, names, types and first five rows, asks a language model for a column mapping dictionary plus uncertain columns, and optionally renames the first table to match the second.

Write-up with honest limits: https://muhammadrauf.com/semantic-column-matcher-schema-matching-pandas/

## Honest scope

- Credit: symmetric profiles, sample data beside names, low temperature JSON mode, uncertain list requested, rename behind an opt in flag.
- Model replies are never validated: invented source and target columns, duplicate targets and self mapping accepted verbatim, verified. List mappings crash printing, string uncertain list prints per character, verified.
- Without a key, and on provider failure or bad JSON, mapping is empty and the unchanged file is still celebrated as aligned, verified. No mapping file is ever saved.
- Duplicate headers collapse in the profile, verified. Timestamp and bytes samples crash JSON serialisation, verified. Missing values emit bare NaN, not strict JSON.
- Raw first five rows of both files go to the model unredacted and uncapped, verified email in payload and a hundred thousand character cell carried whole.
- Uncertain columns are renamed in the same run that flags them. Unmatched and unclaimed columns never reported. Duplicate targets create duplicate output columns, verified.
- One test, profile only, mapper untested. README and licence were empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Semantic-Column-Matcher.git
cd Semantic-Column-Matcher
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.mapper_ai salesforce.csv hubspot.csv --apply-rename --output aligned_df1.csv
```

## Usage

Treat the printed dictionary as a draft. Check every pair against both schemas, resolve uncertain columns yourself, and save the mapping somewhere versioned before any warehouse load uses the renamed file.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Profile extractor executed directly with pandas covering duplicate headers, timestamp, missing value, bytes, integer and empty columns and a long cell; mapper executed with stubbed dependencies covering no key mode, provider failure, bad JSON, null content, missing keys, wrong reply shapes, invented columns and duplicate targets, plus rename behaviour. Existing test suite not run, pytest, click, the model library and dotenv are not installed. No live model called.

## Build order

1. Validate mappings against both real column lists, reject invented pairs.
2. Enforce one to one matching, report duplicate targets before renaming.
3. Gate rename on the uncertain list with explicit approval.
4. Save versioned mapping with confidence and reasons.
5. Report unmatched and unclaimed columns every run.
6. Masked profile shapes instead of raw rows.
7. Handle duplicate headers, safe serialisation for timestamps and missing values.
8. Fail loudly without a key, refuse overwriting inputs.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep validation and review gates explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
