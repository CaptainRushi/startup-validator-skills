# Startup Validator Skills

Ten evidence-driven startup validation skills for coding agents. Start with an idea, check whether buyers struggle with the problem, and build toward a **BUILD**, **PIVOT**, or **KILL** decision. You can also run any stage on its own, from competitor research to a 12-month cash-flow model.

The skills use Agent Reach for live research and save reports with direct source links and a JSON audit trail. When evidence is missing, the reports show the gap and the decision that still depends on it.

## Install

From the project where you want to work, run the command below and select your skills and agent. The Skills CLI requires Node.js 22.20 or later. [Skills CLI documentation](https://github.com/vercel-labs/skills)

```sh
npx skills add CaptainRushi/startup-validator-skills
```

| To install | Command |
| --- | --- |
| All ten skills with automatic project-wide agent selection | `npx skills add CaptainRushi/startup-validator-skills --all` |
| All ten across projects, with interactive agent selection | `npx skills add CaptainRushi/startup-validator-skills -g` |
| One skill for Codex and Claude Code in this project | `npx skills add CaptainRushi/startup-validator-skills --skill idea-validator --agent codex claude-code -y` |
| See the available skills first | `npx skills add CaptainRushi/startup-validator-skills --list` |

The pack uses the open Agent Skills format. The CLI supports Codex, Claude Code, Cursor, OpenCode, Gemini CLI, GitHub Copilot, and other Agent Skills clients. A skill-compatible client needs shell and network access for live research. [Agent Skills specification](https://agentskills.io/specification) · [Supported clients](https://github.com/vercel-labs/skills)

Project-wide installation uses the shared skills directory for compatible clients and may skip an agent whose project directory does not exist yet. Select that agent explicitly with `--agent <agent-id>` to install to it.

### Set up live research

Install **Panniantong/Agent-Reach 1.6+** from its official GitHub release. Follow the setup guide for your operating system and use GitHub as the package source. [Agent Reach setup guide](https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md)

```sh
agent-reach version
agent-reach doctor
agent-reach channels
```

Start with public Web and GitHub research. Social channels vary by installation and may require setup or a dedicated browser session. Review the upstream session behavior before using signed-in channels. [Agent Reach channels](https://github.com/Panniantong/Agent-Reach) · [Session guide](https://github.com/Panniantong/Agent-Reach/blob/main/agent_reach/skill/references/sessions.md)

## Run your first validation

Open the target project in your agent and start a fresh session after installing. The plain-language prompt works across clients that load Agent Skills.

> Use the idea-validator skill to validate an AI schema drift monitor for Supabase teams. Use the slug `ai-schema-drift-monitor`. Look for current alternatives, verified buyer pain, and willingness-to-pay evidence. Save the report and the evidence log.

Use `$idea-validator` in Codex or `/idea-validator` in Claude Code to select the skill explicitly. Other clients may expose skills through a picker or another syntax. [Codex skills](https://developers.openai.com/codex/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

This run writes `validation/ai-schema-drift-monitor/01-idea-validation.md` and its evidence log. For later stages, give the agent the existing slug to reuse reports and audited sources. To run all stages, follow the order below.

## The ten skills

| Stage | Skill | What you get |
| --- | --- | --- |
| 01 | [`idea-validator`](skills/idea-validator/SKILL.md) | `01-idea-validation.md` · Alternatives, buyer quotes, and a viability score. |
| 02 | [`ideal-customer-finder`](skills/ideal-customer-finder/SKILL.md) | `02-icp.md` · The strongest buyer segment, triggers, and verified communities. |
| 03 | [`competitor-spy`](skills/competitor-spy/SKILL.md) | `03-competitors.md` · Competitor strengths, switching friction, and product gaps. |
| 04 | [`offer-builder`](skills/offer-builder/SKILL.md) | `04-offer.md` · Positioning, MVP scope, proof, and landing-page copy. |
| 05 | [`pricing-strategist`](skills/pricing-strategist/SKILL.md) | `05-pricing.md` · Current prices, proposed tiers, and a pricing experiment. |
| 06 | [`cash-flow-check`](skills/cash-flow-check/SKILL.md) | `06-cash-flow.md` · Unit economics, break-even, and three 12-month scenarios. |
| 07 | [`launch-plan-90d`](skills/launch-plan-90d/SKILL.md) | `07-launch-plan-90d.md` · Weekly milestones, verified channels, and phase gates. |
| 08 | [`content-engine`](skills/content-engine/SKILL.md) | `08-content-engine.md` · A 30-day calendar and five original drafts. |
| 09 | [`cold-outreach-writer`](skills/cold-outreach-writer/SKILL.md) | `09-cold-outreach.md` · Verified buying triggers and outreach drafts for review. |
| 10 | [`decision-maker`](skills/decision-maker/SKILL.md) | `10-final-verdict.md` · A weighted decision and the next validation action. |

### Read the evidence

Each report is saved under `validation/<idea-slug>/`. The matching JSON file under `evidence/` records sanitized commands, source URLs, short excerpts, and gaps. Audit IDs in the report point to the corresponding source entries.

Treat **UNVERIFIED** as a gap. A score summarizes the evidence collected. The confidence figure measures coverage. Proposed prices, forecasts, and launch targets are hypotheses to test. The final skill can return **INSUFFICIENT EVIDENCE** when the remaining gaps affect the verdict. [Evidence protocol](_shared/evidence-protocol.md)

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

## License

Created by Rushikesh Anil Bodakhe. Released under the [MIT License](LICENSE).
