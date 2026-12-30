<div align="center">
  <a href="https://skribly.pl"><picture><source media="(prefers-color-scheme: dark)" srcset="art/header-dark.svg"><img src="art/header-light.svg" width="100%" alt="Skribly, an open ecosystem around AI agents: Skribly Agent, agent-skills, Tracker, Hub, Skribly ID, Feedback, Newsletter and Docs"></picture></a>
</div>

<br>

<p align="center">
  Coding agents side by side · Local-first, your own models · Integrations over MCP
</p>

<div align="center">
  <a href="https://skribly.pl"><img src="https://img.shields.io/badge/Website-C25B00?style=flat&logo=googlechrome&logoColor=white&labelColor=2A1602" alt="Website"></a>
  <a href="https://docs.skribly.pl"><img src="https://img.shields.io/badge/Documentation-C25B00?style=flat&logo=readthedocs&logoColor=white&labelColor=2A1602" alt="Documentation"></a>
  <a href="https://dc.skribly.pl"><img src="https://img.shields.io/badge/Discord-C25B00?style=flat&logo=discord&logoColor=white&labelColor=2A1602" alt="Discord"></a>
  <a href="https://newsletter.skribly.pl"><img src="https://img.shields.io/badge/Newsletter-C25B00?style=flat&logo=substack&logoColor=white&labelColor=2A1602" alt="Newsletter"></a>
  <a href="https://blog.skribly.pl"><img src="https://img.shields.io/badge/Blog-C25B00?style=flat&logo=rss&logoColor=white&labelColor=2A1602" alt="Blog"></a>
  <a href="mailto:contact@skribly.pl"><img src="https://img.shields.io/badge/contact%40skribly.pl-C25B00?style=flat&logo=maildotru&logoColor=white&labelColor=2A1602" alt="contact@skribly.pl"></a>
</div>

---

## About Skribly

**Skribly** is an open ecosystem of tools, integrations and apps for people who build software with AI coding agents. The agents run on your computer, on your own logins and keys; the tasks, the rules and the documentation around them live in one family of tools on shared foundations.

It is a private, non-commercial project of five co-authors. **Skribly Agent** and **agent-skills** are open source under the MIT licence, and the other repositories open step by step.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="art/flow-dark.svg"><img src="art/flow-light.svg" width="100%" alt="How work goes in Skribly: a task, an agent session on its own branch, work with skills, and a reviewed commit approved by a person"></picture>
</p>

---

## Open source, ready to use

<table>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://agent.skribly.pl"><img src="screen-agent.webp" alt="agent.skribly.pl: every coding agent, one local IDE" width="100%"></a><br><br>
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/agent-mark-dark.svg"><img src="marks/agent-mark-light.svg" width="60" alt=""></picture><br>
      <h3><a href="https://github.com/skribly/agent">Skribly Agent</a></h3>
      <p align="left">The desktop workbench for coding agents: Claude Code, Codex, Cursor Agent, Gemini CLI and nine more side by side, each in its own Git worktree, with tasks, diffs and review in one window. No account and no telemetry.</p>
      <a href="https://github.com/skribly/agent/releases/latest"><img src="https://img.shields.io/github/v/release/skribly/agent?style=flat&label=release&labelColor=2A1602&color=C25B00" alt="Latest release of agent"></a>
      <img src="https://img.shields.io/badge/Electron-47848F?style=flat&logo=electron&logoColor=white" alt="Electron">
      <img src="https://img.shields.io/badge/macOS%20%C2%B7%20Windows%20%C2%B7%20Linux-2A1602?style=flat" alt="macOS · Windows · Linux">
      <a href="https://agent.skribly.pl"><img src="https://img.shields.io/badge/agent.skribly.pl-C25B00?style=flat" alt="agent.skribly.pl"></a>
    </td>
    <td width="50%" valign="top" align="center">
      <a href="https://skills.skribly.pl"><img src="screen-skills.webp" alt="skills.skribly.pl: skills that make coding agents work your way" width="100%"></a><br><br>
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/skills-mark-dark.svg"><img src="marks/skills-mark-light.svg" width="60" alt=""></picture><br>
      <h3><a href="https://github.com/skribly/agent-skills">agent-skills</a></h3>
      <p align="left">60 short, tested procedures for 15 coding agents. They take a task from a ticket to a reviewed, tested commit with the commands and conventions of your own project, and need no runtime dependencies.</p>
      <a href="https://github.com/skribly/agent-skills/releases/latest"><img src="https://img.shields.io/github/v/release/skribly/agent-skills?style=flat&label=release&labelColor=2A1602&color=C25B00" alt="Latest release of agent-skills"></a>
      <img src="https://img.shields.io/badge/60%20skills-2A1602?style=flat" alt="60 skills">
      <img src="https://img.shields.io/badge/15%20agents-2A1602?style=flat" alt="15 agents">
      <a href="https://skills.skribly.pl"><img src="https://img.shields.io/badge/skills.skribly.pl-C25B00?style=flat" alt="skills.skribly.pl"></a>
    </td>
  </tr>
</table>

```bash
# Skribly Agent on macOS
brew install --cask skribly/tap/skribly-agent

# Skribly Agent on Windows
scoop bucket add skribly https://github.com/skribly/scoop-bucket
scoop install skribly/skribly-agent

# agent-skills for every agent on this computer
npx github:skribly/agent-skills install --target all
```

Linux packages (AppImage, deb and rpm) and every other installer are on the [releases page](https://github.com/skribly/agent/releases/latest).

---

## Apps and foundations

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://skribly.pl/apps/skribly-tracker/"><img src="screen-tracker.webp" alt="Skribly Tracker: tasks that people and agents read the same way" width="100%"></a></td>
    <td width="50%" valign="top"><a href="https://docs.skribly.pl"><img src="screen-docs.webp" alt="Skribly documentation with search and the latest changes" width="100%"></a></td>
  </tr>
</table>

<table>
  <tr>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/tracker-mark-dark.svg"><img src="marks/tracker-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Tracker</h3>
      <p align="left">Issues for people and agents: Kanban boards, a Gantt chart, a calendar, time logs, signed webhooks, a REST API of 116 operations and MCP tools. Version 0.7.0.</p>
      <img src="https://img.shields.io/badge/Next.js-14171D?style=flat&logo=nextdotjs&logoColor=white" alt="Next.js">
      <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white" alt="PostgreSQL">
      <a href="https://tracker.skribly.pl"><img src="https://img.shields.io/badge/tracker.skribly.pl-C25B00?style=flat" alt="tracker.skribly.pl"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/hub-mark-dark.svg"><img src="marks/hub-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Hub</h3>
      <p align="left">The home of an organisation: members, roles and the audit of who has access to what.</p>
      <a href="https://hub.skribly.pl"><img src="https://img.shields.io/badge/hub.skribly.pl-C25B00?style=flat" alt="hub.skribly.pl"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/id-mark-dark.svg"><img src="marks/id-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly ID</h3>
      <p align="left">One sign-in for every Skribly app: OpenID with passkeys, organisations and scoped tokens.</p>
      <a href="https://id.skribly.pl"><img src="https://img.shields.io/badge/id.skribly.pl-C25B00?style=flat" alt="id.skribly.pl"></a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/feedback-mark-dark.svg"><img src="marks/feedback-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Feedback</h3>
      <p align="left">The public roadmap of every app, with votes on ideas, comments and a changelog.</p>
      <a href="https://feedback.skribly.pl"><img src="https://img.shields.io/badge/feedback.skribly.pl-C25B00?style=flat" alt="feedback.skribly.pl"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/newsletter-mark-dark.svg"><img src="marks/newsletter-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Newsletter</h3>
      <p align="left">AI news every morning and a weekly issue checked by a person. A source under every item, free and without ads.</p>
      <a href="https://newsletter.skribly.pl"><img src="https://img.shields.io/badge/newsletter.skribly.pl-C25B00?style=flat" alt="newsletter.skribly.pl"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/docs-mark-dark.svg"><img src="marks/docs-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Docs</h3>
      <p align="left">Guides and reference for every part, in English and Polish, from the first agent session to the Tracker API.</p>
      <a href="https://docs.skribly.pl"><img src="https://img.shields.io/badge/docs.skribly.pl-C25B00?style=flat" alt="docs.skribly.pl"></a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/ui-mark-dark.svg"><img src="marks/ui-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly UI</h3>
      <p align="left">The design system under every screen: tokens, plain CSS and 275 components on React Aria, in light, dark and high contrast.</p>
      <img src="https://img.shields.io/badge/React%20Aria-14171D?style=flat&logo=react&logoColor=white" alt="React Aria">
      <a href="https://ui.skribly.pl"><img src="https://img.shields.io/badge/ui.skribly.pl-C25B00?style=flat" alt="ui.skribly.pl"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/core-mark-dark.svg"><img src="marks/core-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly Core</h3>
      <p align="left">Shared contracts of the apps: identity, events, webhooks, API errors and typed API access. Version 0.3.0.</p>
      <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white" alt="TypeScript">
      <a href="https://docs.skribly.pl/core/"><img src="https://img.shields.io/badge/documentation-C25B00?style=flat" alt="documentation"></a>
    </td>
    <td width="33%" valign="top" align="center">
      <picture><source media="(prefers-color-scheme: dark)" srcset="marks/api-mark-dark.svg"><img src="marks/api-mark-light.svg" width="60" alt=""></picture><br>
      <h3>Skribly API</h3>
      <p align="left">The public API host of the ecosystem: one address that lists the apps and where their APIs and MCP servers are.</p>
      <a href="https://api.skribly.pl"><img src="https://img.shields.io/badge/api.skribly.pl-C25B00?style=flat" alt="api.skribly.pl"></a>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://skribly.pl"><picture><source media="(prefers-color-scheme: dark)" srcset="art/ecosystem-dark.svg"><img src="art/ecosystem-light.svg" width="100%" alt="The Skribly ecosystem: Skribly Tracker, Skribly Agent and agent-skills, the platform and foundations under them, and the five people who build it"></picture></a>
</p>

---

## Projects built on it

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://lex.skribly.pl/en"><img src="screen-lex.webp" alt="Skribly Lex: a question about an appeal, the answer and the highlighted provision of the Labour Code" width="100%"></a>
      <h3><img src="marks/lex.png" alt="" width="26" height="26" align="top"> Lex</h3>
      <p>Questions about Polish labour law, answered together with the exact provision they come from. Legal information, not legal advice.</p>
      <a href="https://lex.skribly.pl/en">lex.skribly.pl</a>
    </td>
    <td width="33%" valign="top">
      <a href="https://recruitscout.skribly.pl/en"><img src="screen-recruitscout.webp" alt="RecruitScout: sample job offers with a score and what fits and what is missing" width="100%"></a>
      <h3><img src="marks/recruitscout.png" alt="" width="26" height="26" align="top"> RecruitScout</h3>
      <p>Public job offers ranked against your CV, with the reasons for every score, and CVs without invented facts.</p>
      <a href="https://recruitscout.skribly.pl/en">recruitscout.skribly.pl</a>
    </td>
    <td width="33%" valign="top">
      <a href="https://venue.skribly.pl/en"><img src="screen-venue.webp" alt="Skribly Venue: an example wedding with guests and tables" width="100%"></a>
      <h3><img src="marks/venue.png" alt="" width="26" height="26" align="top"> Venue</h3>
      <p>The back office of a wedding hall: guests, tables, diets and a sheet for the kitchen, with a portal for the couple.</p>
      <a href="https://venue.skribly.pl/en">About</a> · <a href="https://venue-app.skribly.pl">Demo without an account</a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <a href="https://som.skribly.pl/en"><img src="screen-som.webp" alt="Skribly SOM: an example staff list with what each person still has to sign" width="100%"></a>
      <h3><img src="marks/som.png" alt="" width="26" height="26" align="top"> SOM</h3>
      <p>The child-protection standards of a school, club or kindergarten, kept as a working system.</p>
      <a href="https://som.skribly.pl/en">About</a> · <a href="https://som-app.skribly.pl">Demo without an account</a>
    </td>
    <td width="33%" valign="top">
      <a href="https://archive.skribly.pl/en"><img src="screen-archive.webp" alt="Skribly Archive: a line of a handwritten register beside its reading" width="100%"></a>
      <h3><img src="marks/archive.png" alt="" width="26" height="26" align="top"> Archive</h3>
      <p>Handwritten registers turned into data, line by line beside the scan. A person verifies every entry.</p>
      <a href="https://archive.skribly.pl/en">About</a> · <a href="https://archive-app.skribly.pl">Demo without an account</a>
    </td>
    <td width="33%" valign="top">
      <h3>In development</h3>
      <ul>
        <li><b>Skribly Extension</b>, WCAG 2.2 checks in the browser, done on your computer</li>
        <li><b>MCP gateway</b>, one MCP address for the Skribly apps</li>
        <li><b>Skribly Bot</b>, answers from the docs on our Discord</li>
      </ul>
      <p>Lex, Venue, SOM and Archive are showcases; their demos run on made-up data.</p>
      <a href="https://projects.skribly.pl">Every project and its state</a>
    </td>
  </tr>
</table>

---

## Open repositories

The repositories named after an address hold the published files of that site, served by GitHub Pages.

| Repository | What it is | Live |
| --- | --- | --- |
| [agent](https://github.com/skribly/agent) | The desktop workbench for AI coding agents | [agent.skribly.pl](https://agent.skribly.pl) |
| [agent-skills](https://github.com/skribly/agent-skills) | Skills, rules and hooks for every AI coding agent | [skills.skribly.pl](https://skills.skribly.pl) |
| [homebrew-tap](https://github.com/skribly/homebrew-tap) | Homebrew cask of Skribly Agent |  |
| [scoop-bucket](https://github.com/skribly/scoop-bucket) | Scoop bucket of Skribly Agent |  |
| [skribly.pl](https://github.com/skribly/skribly.pl) | The main site | [skribly.pl](https://skribly.pl) |
| [agent.skribly.pl](https://github.com/skribly/agent.skribly.pl) | Site of Skribly Agent | [agent.skribly.pl](https://agent.skribly.pl) |
| [skills.skribly.pl](https://github.com/skribly/skills.skribly.pl) | Catalogue of the skills | [skills.skribly.pl](https://skills.skribly.pl) |
| [docs.skribly.pl](https://github.com/skribly/docs.skribly.pl) | Documentation | [docs.skribly.pl](https://docs.skribly.pl) |
| [projects.skribly.pl](https://github.com/skribly/projects.skribly.pl) | Every project and how far it is | [projects.skribly.pl](https://projects.skribly.pl) |
| [newsletter.skribly.pl](https://github.com/skribly/newsletter.skribly.pl) | Page of the newsletter | [newsletter.skribly.pl](https://newsletter.skribly.pl) |
| [ui.skribly.pl](https://github.com/skribly/ui.skribly.pl) | Gallery of the design system | [ui.skribly.pl](https://ui.skribly.pl) |
| [tools.skribly.pl](https://github.com/skribly/tools.skribly.pl) | List of what is live today | [tools.skribly.pl](https://tools.skribly.pl) |
| [status.skribly.pl](https://github.com/skribly/status.skribly.pl) | Status of the services | [status.skribly.pl](https://status.skribly.pl) |
| [trust.skribly.pl](https://github.com/skribly/trust.skribly.pl) | Security, privacy and accessibility | [trust.skribly.pl](https://trust.skribly.pl) |
| [dc.skribly.pl](https://github.com/skribly/dc.skribly.pl) | Invite to the Discord community | [dc.skribly.pl](https://dc.skribly.pl) |

---

## The people

<p align="center">
  <a href="https://github.com/dawidolko"><b>Dawid Olko</b></a> · <a href="https://github.com/PiotrSmola"><b>Piotr Smoła</b></a> · <a href="https://github.com/Prawy126"><b>Michał Pilecki</b></a> · <a href="https://github.com/g00staw"><b>Konrad Pluta</b></a> · <a href="https://github.com/OlkoMateusz"><b>Mateusz Olko</b></a>
</p>

<p align="center">
  Questions and ideas: <a href="https://dc.skribly.pl">Discord</a> · <a href="https://feedback.skribly.pl">the public roadmap</a> · <a href="mailto:contact@skribly.pl">contact@skribly.pl</a>
</p>

<div align="center">
  <a href="https://skribly.pl"><picture><source media="(prefers-color-scheme: dark)" srcset="art/footer-dark.svg"><img src="art/footer-light.svg" width="100%" alt="The agents write, and you decide what stays. skribly.pl"></picture></a>
</div>

<br>

<p align="center">Site by <a href="https://dawidolko.pl">Dawid Olko</a> and the Skribly co-authors</p>
