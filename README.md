# Travel Planner Wiki

A personal travel knowledge base maintained by an LLM agent. Built on the [LLM Wiki pattern](https://github.com/). You add sources and ask questions; the agent writes and maintains all wiki content, generates itineraries, and emails them to your travel companions.

---

## How it works

| Layer | Directory | Who owns it |
|-------|-----------|-------------|
| Raw sources | `raw/` | You — drop files here, never edited by the agent |
| Knowledge wiki | `wiki/` | Agent — destination facts, concepts, logistics |
| Personal profiles | `profiles/` | Shared — you fill in preferences, agent updates on request |
| Trip itineraries | `trips/` | Agent — generated from wiki + profiles |

See `CLAUDE.md` for the full schema and workflow rules the agent follows.

---

## Prerequisites

- [Obsidian](https://obsidian.md/) — open this folder as a vault
- [Claude Code](https://claude.ai/code) — the LLM agent (run `claude` in this directory)
- Python 3.11+ — for the email send script
- [python-dotenv](https://pypi.org/project/python-dotenv/) — loaded by the send script

---

## Setup

### 1. Clone or initialise the repo

**If you're starting fresh from this directory:**

```bash
git init
git add .
git commit -m "Initial Travel Planner Wiki setup"
```

**If you're cloning an existing remote repo:**

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a remote repository (GitHub)

1. Go to [github.com/new](https://github.com/new)
2. Name it (e.g. `travel-planner`) — set it to **Private** (your wiki contains personal travel plans)
3. Do **not** initialise with a README, .gitignore, or licence — you already have those
4. Copy the remote URL shown on the next page, then run:

```bash
git remote add origin https://github.com/<your-username>/<your-repo>.git
git branch -M main
git push -u origin main
```

### 3. Install Python dependencies

```bash
pip install python-dotenv
```

Optionally install `markdown` for nicer HTML emails:

```bash
pip install markdown
```

### 4. Configure email credentials

Copy the example file and fill it in:

```bash
cp .env.example .env
```

Open `.env` and set:

```
SMTP_EMAIL=your_email@hotmail.com
SMTP_APP_PASSWORD=your_app_password_here
```

**To generate an app password:**
1. Go to [account.microsoft.com/security](https://account.microsoft.com/security)
2. Advanced security options → App passwords → New app password
3. Name it "Travel Planner" and copy the generated password into `.env`

> `.env` is listed in `.gitignore` and will never be committed. Never share it.

### 5. Fill in your travel profile

Open `profiles/me.md` in Obsidian and fill in your preferences — budget range, travel style, interests, dietary needs, and your email address. This is what the agent reads when generating itineraries.

### 6. Open Obsidian

Open this folder as a Vault in Obsidian. Recommended plugins:
- **Dataview** — query page frontmatter as dynamic tables
- **Marp Slides** — render itineraries as slide decks

### 7. Start the agent

In this directory, run:

```bash
claude
```

The agent reads `CLAUDE.md` at the start of every session and picks up where you left off.

---

## Workflow

### Add a source
Drop any article or clipped webpage (`.md`) into `raw/`, then tell the agent:
```
ingest tokyo-travel-guide.md
```

### Ask a question
```
What's the best time to visit Japan?
```
The agent checks the wiki first, researches online if needed, and files the answer back into the wiki.

### Plan a trip
```
Plan a 10-day trip to Japan in late March with Alice. Budget is mid-range.
```
The agent reads your profile, Alice's companion profile, checks seasonality, and generates `trips/japan-2026.md`.

### Send the itinerary
Once you've reviewed and approved the trip file:
```
Send it
```
The agent emails the itinerary to you and all companions listed in the trip file.

### Add a travel companion
```
Add Alice as a companion
```
The agent creates `profiles/companions/alice.md` from the companion template. Open it in Obsidian and fill in her email and preferences.

### Health-check the wiki
```
lint the wiki
```
The agent finds contradictions, orphan pages, missing cross-references, and data gaps.

---

## Project structure

```
Travel Planner/
├── .env                        ← your credentials (gitignored)
├── .env.example                ← credential template
├── .gitignore
├── CLAUDE.md                   ← agent schema & rules
├── README.md                   ← this file
│
├── raw/                        ← immutable source documents
│   └── assets/                 ← locally downloaded images
│
├── wiki/                       ← agent-maintained knowledge base
│   ├── index.md                ← content catalog
│   ├── log.md                  ← operation log
│   ├── overview.md             ← evolving synthesis
│   ├── destinations/           ← one page per place
│   ├── concepts/               ← visa types, transport, etc.
│   └── logistics/              ← budgets, health, packing, safety
│
├── profiles/                   ← personal travel profiles
│   ├── me.md                   ← your preferences
│   └── companions/             ← one file per travel companion
│
├── trips/                      ← generated itineraries
│
└── scripts/
    └── send_itinerary.py       ← emails a trip file to all companions
```

---

## Security notes

- `.env` is gitignored — credentials never leave your machine
- `raw/` contains your source documents — consider whether any are sensitive before pushing to a public repo
- Keep the GitHub repo **private**
