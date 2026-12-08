# Advanced Hub

Advanced English (B2 → C1) materials for Phil Young’s English School — courses, TOEFL
preparation, projects and C1 vocabulary. Live at
[arschul.github.io/advanced](https://arschul.github.io/advanced/), linked from the
[Classroom Hub](https://arschul.github.io/).

## What's here

| Page | What it is |
|---|---|
| [`adv4.html`](adv4.html) | Advanced 4 Booklet Companion — 25 sets, grammar, practice and writing drafts |
| [`intensive-b2-c1.html`](intensive-b2-c1.html) | 17-day B2 → C1 evening intensive with printable worksheets |
| [`essay-coach.html`](essay-coach.html) | Step-by-step essay lessons (A2–B2) and a TOEFL-style prompt bank |
| [`toefl/`](toefl/) | TOEFL ITP section — index with practice by section, the Arena, the mock test and a ten-week plan |
| [`toefl/mock.html`](toefl/mock.html) | Mock Test — all three sections in test order and timing, test book, answer sheet, rough score estimate |
| [`toefl/arena.html`](toefl/arena.html) | TOEFL Arena — projector team play in nine formats, from Grammar Practice and the ITP Listening and Reading data |
| [`toefl/listening.html`](toefl/listening.html) | ITP Listening — two full practice sections (data in `toefl/data/listening.js`, shared with the Arena) |
| [`toefl/reading.html`](toefl/reading.html) | ITP Reading — two full practice sections (data in `toefl/data/reading.js`, shared with the Arena) |
| [`toefl-itp.html`](toefl-itp.html) | TOEFL ITP Coach — Listening, Structure & Written Expression, Reading |
| [`grammar/`](grammar/) | Grammar Practice — 30 sessions, 11 error-correction sheets (in `toefl/`), and the test builder (`grammar/test.html`) |
| [`project-lab.html`](project-lab.html) | Project Lab — 12 multi-session team projects (data in `projects-data.js`, shared with the teacher dashboard) |
| [`vocab/`](vocab/) | C1 Vocabulary — 12 themes × 40 items (data in `vocab/data/`) |

## Adding content

Read **[CONTENT-STANDARDS.md](CONTENT-STANDARDS.md)** first. It says which family new
content belongs to, the page and data rules, and how to register it on the hub and in the
catalog (`arschul/arschul.github.io/data/catalog.json`).

Before every push (needs `node`):

```
python3 tools/check_content.py
python3 tools/check_balance.py
python3 tools/check_grammar.py
python3 tools/check_listening.py
python3 tools/check_reading.py
python3 tools/sync_grammar.py --check
```

The test builder reads every session and error-correction sheet live, so there is nothing
to sync after editing exercises.
