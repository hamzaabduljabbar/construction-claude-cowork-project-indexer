# project-indexer

A Co-work skill that runs once on any new construction project and builds the full 3-layer context system. After it runs, every chat in that project uses 20–40x fewer tokens and gets consistent, accurate answers.

Built for construction firms using Claude Co-work. Pairs with the [setup guide](docs/co-work-setup-guide.pdf) which covers the full 3-layer system, business context setup, prompting rules, and model selection.

---

## What it does

Points Claude at a project folder. Claude reads every document — drawings, contract, specification, programme, BOQ — and builds four lightweight index files that every future chat reads instead of the raw PDFs.

```
YourProject/
└── 0.ai-context/              ← created by this skill
    ├── claude.md              ← rules and architecture, read every chat
    ├── project.md             ← full project snapshot: contract, parties, dates
    ├── drawings.md            ← master drawing register and symbol library
    ├── memory.md              ← running project log, updated each chat
    └── processed/
        ├── SHEET-001.txt      ← text layer extracted from each drawing sheet
        ├── SHEET-001.png      ← rendered image of each sheet
        └── ...
```

A raw construction drawing set costs 60,000–70,000 tokens every time Claude reads it. After this runs, the same drawing question costs 5,000–8,000 tokens because Claude reads `drawings.md` and one specific sheet file rather than the full PDF.

---

## Repo structure

```
project-indexer/
├── SKILL.md                          # The full skill — 9-phase process + query protocol
├── scripts/
│   └── process_drawings.py           # Splits PDFs, extracts text layer, renders PNGs
├── templates/
│   ├── claude-md-template.md         # Template for the claude.md context file
│   └── project-md-template.md        # Template for the project.md snapshot file
├── references/
│   └── document-types.md             # What to extract from each construction doc type
└── docs/
    └── co-work-setup-guide.pdf        # Full setup guide (optional — add your copy here)
```

---

## The 9 phases

| Phase | What happens |
|---|---|
| 1 | Connect to business context (Notion / Google Drive / GitHub) and pull company rules, rates, contract positions |
| 2 | Scan and classify all documents in the project folder |
| 3 | Run `process_drawings.py` on all drawing PDFs — split sheets, extract text, render PNGs |
| 4 | Build `drawings.md` — sheet register, symbol library, cross-reference matrix |
| 5 | Extract structured data from contract, specification, programme, BOQ |
| 6 | Build `project.md` — full project snapshot with tables for parties, contract terms, milestones |
| 7 | Build `claude.md` — master instruction file Claude reads on every chat |
| 8 | Create `memory.md` — initialise the running project log |
| 9 | Deliver completion report — files created, drawings processed, flags found, suggested first prompts |

---

## How to install

1. Download this repo as a `.zip` or clone it
2. Open the Claude desktop app
3. Go to **Settings → Skills**
4. Install `SKILL.md` as a new skill

---

## How to run

1. Set up your business context in Notion, Google Drive, or GitHub (see the setup guide)
2. Connect the relevant MCP connector: **Co-work → Customize → Connectors**
3. Open Co-work, go to the **Projects tab**, create a new project pointing at your project folder
4. Start a new chat and type:

```
run project indexer on this project
```

Claude runs all 9 phases. First run takes 15–60 minutes depending on project size. Every query after that is 20–40x cheaper.

---

## process_drawings.py

The drawing processing script runs as part of Phase 3. You can also run it standalone:

```bash
python scripts/process_drawings.py path/to/drawings.pdf
```

Optional second argument to set output directory (defaults to `0.ai-context/processed`):

```bash
python scripts/process_drawings.py path/to/drawings.pdf path/to/output
```

**Dependencies** (auto-installed on first run):
- `pypdf` — PDF splitting and text extraction
- `PyMuPDF` — image rendering

**What it produces per sheet:**
- `SHEET-001.pdf` — individual sheet extracted from merged PDF
- `SHEET-001.txt` — text layer if CAD-exported; scanned flag if image-only
- `SHEET-001.png` — rendered at 2x resolution for Claude vision

---

## Business context (Layer 1)

The indexer pulls company-level rules from your connected data source in Phase 1. This is what makes every project use your rates, your contract positions, and your writing standards rather than generic defaults.

**What to store in business context:**

| Category | What to include |
|---|---|
| Company background | Types of work, typical project size, states you operate in, your role (head contractor / sub / consultant) |
| Standard contract positions | DLP max, retention cap, payment terms max, clauses you never accept |
| Cost library | Rates by trade and activity — labour, plant, material separately |
| Production rate library | Output per day for key activities — used for programmes and labour estimates |
| Markup ranges | By project type, minimum acceptable margin, how to apply contingency |
| Writing standards | Concise, no waffle, tables for structured data, formal tone for correspondence |
| Decision rules | When to proceed vs when to ask — especially: always ask before sending anything externally |

**Where to store it:**

| Tool | MCP connector |
|---|---|
| Notion | Connect via Co-work → Customize → Connectors → Notion |
| Google Drive | Connect via Co-work → Customize → Connectors → Google Drive |
| GitHub | Best option if you use Claude Code for automations |

---

## Prompting after setup

After the indexer runs, always tell Claude where to find the information:

| Instead of | Say |
|---|---|
| `Review the contract` | `Review the contract against my standard terms in Notion` |
| `Prepare an estimate` | `Prepare a conceptual estimate using my cost library in Notion` |
| `What's on the structural drawings?` | `Check drawings.md for the structural sheets, then read those specific sheets` |
| `What are the payment terms?` | `Check project.md for the payment terms` |

---

## Update memory at end of each chat

At the end of any chat where decisions were made or actions agreed:

```
Update memory.md with any key decisions, open items, or important context from this chat. Be concise. One line per item.
```

---

## Model selection

| Task | Model |
|---|---|
| Pulling data from documents, extracting text, populating registers | Haiku |
| Contract reviews, estimates, RFI drafts, variation claims, daily work | Sonnet |
| Complex legal analysis, high-stakes decisions, situations where Sonnet gave wrong answer | Opus |

---

## Reusable skills worth building

Once this runs, you can build lightweight skills for repeating workflows. Each skill just says what information to pull and what to produce.

| Skill | Input | Output |
|---|---|---|
| Contract review | Contract PDF + Notion standard positions | Flagged clauses table with recommended responses |
| Conceptual estimate | Scope description + Notion cost library | Estimate by trade with confidence tags |
| RFI draft | Question + drawings.md + project.md | Formal RFI letter referencing correct drawing and clause |
| Variation claim | Change description + contract + correspondence | Claim letter with entitlement argument |
| Weekly site report | Site diary entries + programme + memory.md | Progress report for client |
| Subcontractor scope check | Sub quote + drawings + specification | Gap analysis between quote and required scope |

---

## About

Built by [Hamza Jabbar](https://hamzajabbar.online) for construction firms using Claude Co-work.

Questions about setting this up for your business — reach out directly.
