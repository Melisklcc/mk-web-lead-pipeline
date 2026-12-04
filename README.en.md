# MK WEB · AI-Agent Web Design Sales Pipeline

🇹🇷 [Türkçe sürüm](README.md)

A semi-automated sales pipeline for a freelance web-design business, run by cooperating AI agents: lead finding, draft site, proposal, outreach draft and follow-up. A human approves every step. All real client data has been removed; the repository contains sample data only.

**Project page:** https://mkweb-portfolyo.meliskilic2828.workers.dev

![Sample draft site](docs/badem-evi.png)

## What it does
1. **Lead Generation:** Finds businesses in two cities that have no website of their own, and verifies this against several sources.
2. **Web Designer:** Extracts colours and concept from the business's Instagram look and builds a one-page TR/EN draft site.
3. **Quality gate:** `tools/kalite-kontrol.py` and `tools/mobil-kontrol.js` check each draft automatically. A draft with errors is not published.
4. **Sales Executive:** Prepares proposal and contract files from templates.
5. **Outreach and Follow-up:** Writes the first message and the day-3 and day-7 reminders as drafts only. A human always sends the message.
6. **Office dashboard:** `dashboard/ofis.html` shows the lead pipeline as a kanban board and a 3D office. Approvals and triggers happen here.

Details: [docs/architecture.md](docs/architecture.md) (in Turkish)

## Folders
| Path | Contents |
|---|---|
| `agents/` | Markdown system prompt for each agent (rules, state machine, writing guidelines), in Turkish |
| `tools/` | Draft quality checker (Python, standard library only) and mobile overflow test (Node and Playwright) |
| `dashboard/` | Office dashboard (single-file HTML and Three.js) |
| `examples/` | Fictional "Badem Evi" draft site that passes the quality gate |

## Try it
```bash
python3 -I tools/kalite-kontrol.py examples/ornek-kafe-taslak.html
npm i playwright && node tools/mobil-kontrol.js examples/ornek-kafe-taslak.html
```

## Design principles
- Agents never send messages; they only write drafts. Human approval is required at every stage.
- No personal data (phone numbers, owner names) is stored; only public business information is used.
- No made-up facts: a field that cannot be found is left empty and the reason is written down.
- An automated quality gate runs before publishing: broken links, placeholder text, fake form success, TR/EN pairing and mobile overflow.

## Notes
- In the original setup `dashboard/ofis.html` runs as a Claude Artifact with a shared database. Opened on its own it shows no data. The repository is meant to show the architecture and the agent design.
- The agent prompts are plain Markdown and can run in any agent environment that has access to a shared datastore.
- The prices and business rules in `agents/` are examples.

## How it was built
The code and agent prompts were developed together with Claude (Anthropic). The owner designed the workflow, set the business rules, and reviewed and approved the outputs.

## License
MIT © Melis Kılıç
