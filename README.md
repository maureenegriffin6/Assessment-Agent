# Compliance Questionnaires

A lightweight web app for completing compliance and risk questionnaires. Answers are saved in the browser, scored on completion, and can be exported as JSON or CSV.

## Templates

| Template | Focus |
|---|---|
| ABAC risk | Anti-bribery and anti-corruption governance, third parties, controls |
| Supply chain and ESG risk | Supplier visibility, human rights, environmental and governance risk |
| Company data and BIS 50% rule | Corporate profile, ownership transparency, BIS Affiliates Rule screening, export controls |

## Common sections

Every template begins with two shared sections:

- **Company information:** legal and trading names, addresses, registration number, tax number, D-U-N-S, LEI, parent company, year established, headcount, contact.
- **Beneficial owners:** a repeatable table of name, country, nationality and ownership percentage, with a running total.

## Run locally

No build step. Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000.

## How scoring works

- Control questions: Yes = full credit, Partial = half, No = none.
- Flag questions (for example listed-party ownership): Yes counts as a red flag.
- N/A and unanswered items are excluded.
- Rating bands: 80% and above is low risk, 55-79% medium, below 55% high.

## Project status and roadmap

- [x] Three questionnaire templates
- [x] Browser-side progress saving, scoring, JSON/CSV export
- [ ] Review and approve question wording with compliance owners
- [ ] Split templates into separate data files
- [ ] Shared backend for central response collection
- [ ] User accounts and reviewer workflow

## Disclaimer

Question content is a first draft and not legal advice.
