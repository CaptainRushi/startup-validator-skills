# Startup Validator Skills

Ten evidence-driven startup validation skills for coding agents. Use them to decide what to test, what to spend, and what to stop. Each stage works on its own. Run all ten for a decision memo backed by buyer research, competitive evidence, pricing, and a cash-flow model.

**See the full worked example.** A hypothetical Brooklyn bike-repair startup faces real pickup and fast-turnaround competition. All ten reports use live public sources, distinguish modeled costs from observations, and lead to a bounded pilot decision. [Example runs and audits](examples/brooklyn-bike-repair/README.md)

## Install

From the project where you want to work, run the command below and select your skills and agent. The Skills CLI requires Node.js 22.20 or later. [Skills CLI documentation](https://github.com/vercel-labs/skills)

```sh
npx skills add CaptainRushi/startup-validator-skills
```

On Windows, use `npx.cmd` if PowerShell blocks the `npx.ps1` launcher.

| To install | Command |
| --- | --- |
| All ten skills with automatic project-wide agent selection | `npx skills add CaptainRushi/startup-validator-skills --all` |
| All ten across projects, with interactive agent selection | `npx skills add CaptainRushi/startup-validator-skills -g` |
| One skill for Codex and Claude Code in this project | `npx skills add CaptainRushi/startup-validator-skills --skill idea-validator --agent codex claude-code -y` |
| See the available skills first | `npx skills add CaptainRushi/startup-validator-skills --list` |

The pack uses the open Agent Skills format. The CLI supports Codex, Claude Code, Cursor, OpenCode, Gemini CLI, GitHub Copilot, and other Agent Skills clients. A skill-compatible client needs shell and network access for live research. [Agent Skills specification](https://agentskills.io/specification) · [Supported clients](https://github.com/vercel-labs/skills)

Project-wide installation uses the shared skills directory for compatible clients and may skip an agent whose project directory does not exist yet. Select that agent explicitly with `--agent <agent-id>` to install to it.

### Set up live research

Use your agent's authorized Web search and source reader, or install **Panniantong/Agent-Reach 1.6+** from its official GitHub release for channel research. Follow the setup guide for your operating system. [Agent Reach setup guide](https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md)

```sh
agent-reach version
agent-reach doctor
agent-reach channels
```

Start with public Web and GitHub research. Social channels vary by installation and may require setup or a dedicated browser session. Review the upstream session behavior before using signed-in channels. [Agent Reach channels](https://github.com/Panniantong/Agent-Reach) · [Session guide](https://github.com/Panniantong/Agent-Reach/blob/main/agent_reach/skill/references/sessions.md)

## Run your first validation

Open the target project in your agent and start a fresh session after installing. The plain-language prompt works across clients that load Agent Skills.

> Use the idea-validator skill to validate an AI schema drift monitor for Supabase teams. Use the slug `ai-schema-drift-monitor`. Look for current alternatives, verified buyer pain, and willingness-to-pay evidence. Save the report and the evidence log.

Give the agent any constraints that affect the decision, such as market, buyer, stage, budget, or sales cycle. It can start from a one-line idea and label assumptions. The workflow adapts to enterprise software, consumer products, marketplaces, local services, hardware, and regulated buyers.

Use `$idea-validator` in Codex or `/idea-validator` in Claude Code to select the skill explicitly. Other clients may expose skills through a picker or another syntax. [Codex skills](https://developers.openai.com/codex/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

This run writes `validation/ai-schema-drift-monitor/01-idea-validation.md` and its evidence log. For later stages, give the agent the existing slug to reuse reports and audited sources. To run all stages, follow the order below.

You can run the complete pack in one agent request after installing all ten skills.

> Run all ten Startup Validator Skills in stage order for [your idea]. Create one 00-brief.md and reuse the same idea slug and channel preflight. Save each stage's Markdown report and evidence JSON. Run the audit verifier after each stage, and finish with the decision memo and next test.

## The ten skills

| Stage | Skill | What you get | Report format |
| --- | --- | --- | --- |
| 01 | [`idea-validator`](skills/idea-validator/SKILL.md) | `01-idea-validation.md` · Buyer behavior, alternatives, and the next proof test. | [Template](skills/idea-validator/references/report-template.md) |
| 02 | [`ideal-customer-finder`](skills/ideal-customer-finder/SKILL.md) | `02-icp.md` · Buyer ranking, buying process, and interview guide. | [Template](skills/ideal-customer-finder/references/report-template.md) |
| 03 | [`competitor-spy`](skills/competitor-spy/SKILL.md) | `03-competitors.md` · Strongest substitutes, switching friction, and a testable advantage. | [Template](skills/competitor-spy/references/report-template.md) |
| 04 | [`offer-builder`](skills/offer-builder/SKILL.md) | `04-offer.md` · Pilot offer, acceptance criteria, scope, and buyer-facing copy. | [Template](skills/offer-builder/references/report-template.md) |
| 05 | [`pricing-strategist`](skills/pricing-strategist/SKILL.md) | `05-pricing.md` · Comparable terms, price floor, and a paid offer test. | [Template](skills/pricing-strategist/references/report-template.md) |
| 06 | [`cash-flow-check`](skills/cash-flow-check/SKILL.md) | `06-cash-flow.md` · Unit economics, capacity-adjusted break-even, and 12-month cash scenarios. | [Template](skills/cash-flow-check/references/report-template.md) |
| 07 | [`launch-plan-90d`](skills/launch-plan-90d/SKILL.md) | `07-launch-plan-90d.md` · Channel evidence, an executable first week, and launch gates. | [Template](skills/launch-plan-90d/references/report-template.md) |
| 08 | [`content-engine`](skills/content-engine/SKILL.md) | `08-content-engine.md` · Buyer-led topics, complete drafts, and a measurement plan. | [Template](skills/content-engine/references/report-template.md) |
| 09 | [`cold-outreach-writer`](skills/cold-outreach-writer/SKILL.md) | `09-cold-outreach.md` · Verified triggers, outreach drafts, and stop rules. | [Template](skills/cold-outreach-writer/references/report-template.md) |
| 10 | [`decision-maker`](skills/decision-maker/SKILL.md) | `10-final-verdict.md` · Decision memo, strongest opposing case, and reversal criteria. | [Template](skills/decision-maker/references/report-template.md) |

## What the report contains

Every skill ships with a Markdown report template in its `references/` folder. Reports open with a recommendation, the decisive evidence, the strongest counterpoint, and one next action. They show what was searched, what each source supports, and where the conclusion could change. The final page gives a test with a measurable behavior, time and cost limits, and pass, fail, and inconclusive criteria.

Each report is saved under `validation/<idea-slug>/`. Its matching JSON audit in `evidence/` records tool actions, source URLs, short excerpts, and gaps. The research distinguishes purchases and repeat behavior from intent and attention. Where a score applies, its range shows uncertainty and its coverage shows how much of the rubric rests on usable evidence. **INSUFFICIENT EVIDENCE** is a valid verdict when a missing finding could change the decision. [Evidence protocol and methodology](_shared/evidence-protocol.md)

### Verify the output

Python 3.10+ runs the cash-flow calculator without extra packages. The audit verifier also uses `jsonschema`. From a clone of this repository, install it and verify the example report.

```sh
python -m pip install "jsonschema>=4.23,<5"
python scripts/verify-audit.py examples/brooklyn-bike-repair/10-final-verdict.md
```

Every installed skill includes its own verifier and schema. Use the verifier from its `scripts/` folder when working from an install. It checks missing or mismatched evidence IDs, template headings, audit shape, and score math. Review whether each quoted source actually supports the claim. [Audit schema](_shared/audit.schema.json) · [Cash-flow input reference](skills/cash-flow-check/references/cashflow-input.md)

## Local install and updates

Run these commands from the project that should receive the skills. The clone is the install source.

```sh
git clone https://github.com/CaptainRushi/startup-validator-skills.git
npx skills add ./startup-validator-skills
```

On macOS, Linux, or Git Bash, you can also run `./startup-validator-skills/install.sh` from that project. It uses the same Skills CLI and accepts its flags. For an Agent Skills client outside the installer's list, copy the entire desired skill folder into the client's documented skills directory, including its `references/` folder.

- Check installed skills with `npx skills list`. Add `-g` for user-level installs.
- Update the pack in the current project with `npx skills update --source CaptainRushi/startup-validator-skills -p`. Use `-g` for user-level installs.
- Remove a skill with `npx skills remove idea-validator`. Add `-g` if you installed it globally.
- If research fails, run `agent-reach doctor` and read the report's data gaps. Each skill can still save a partial result.

Version 2 adds report templates and expands the audit metadata. Existing report filenames and evidence IDs stay valid. Refresh a stage when you need the new report format or fresh evidence.

## Maintainer checks

Edit the shared files once and run `python scripts/sync-protocol.py` to refresh copies bundled with individual skills. GitHub Actions checks bundle parity, manifests and report templates, the worked example, and calculator regression tests. [Validation workflow](.github/workflows/validate.yml)

## License

Created by Rushikesh Anil Bodakhe. Released under the [MIT License](LICENSE).
