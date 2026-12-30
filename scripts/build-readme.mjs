/*
 * Writes profile/README.md of the Skribly organisation: the same shape as github.com/dawidolko, with cards generated
 * from the lists below, so a new product or release is one changed line. Run: node scripts/build-readme.mjs
 * Rules: only products named on skribly.pl and projects.skribly.pl, only repositories that open for everybody.
 */
import { writeFile } from "node:fs/promises";

const picture = (name, alt, attrs = 'width="100%"') =>
  `<picture><source media="(prefers-color-scheme: dark)" srcset="${name}-dark.svg"><img src="${name}-light.svg" ${attrs} alt="${alt}"></picture>`;
const badge = (label, colour, href, extra = "") => {
  const image = `<img src="https://img.shields.io/badge/${encodeURIComponent(label.replaceAll("-", "--"))}-${colour}?style=flat${extra}" alt="${label}">`;
  return href ? `<a href="${href}">${image}</a>` : image;
};
const release = (repo) =>
  `<a href="https://github.com/skribly/${repo}/releases/latest"><img src="https://img.shields.io/github/v/release/skribly/${repo}?style=flat&label=release&labelColor=2A1602&color=C25B00" alt="Latest release of ${repo}"></a>`;
const site = (host) => badge(host, "C25B00", `https://${host}`);
const logo = (name) => `&logo=${name}&logoColor=white`;
const DARK = "2A1602";

const top = [
  ["Website", "https://skribly.pl", "googlechrome"], ["Documentation", "https://docs.skribly.pl", "readthedocs"], ["Discord", "https://dc.skribly.pl", "discord"],
  ["Newsletter", "https://newsletter.skribly.pl", "substack"], ["Blog", "https://blog.skribly.pl", "rss"], ["contact@skribly.pl", "mailto:contact@skribly.pl", "maildotru"],
].map(([label, href, icon]) => badge(label, "C25B00", href, `${logo(icon)}&labelColor=${DARK}`));

const card = ({ mark, title, text, badges }, share) => `    <td width="${share}%" valign="top" align="center">
      ${picture(`marks/${mark}-mark`, "", 'width="60"')}<br>
      <h3>${title}</h3>
      <p align="left">${text}</p>
      ${badges.join("\n      ")}
    </td>`;
const rows = (cells, count) => {
  const out = [];
  for (let i = 0; i < cells.length; i += count) out.push(`  <tr>\n${cells.slice(i, i + count).join("\n")}\n  </tr>`);
  return `<table>\n${out.join("\n")}\n</table>`;
};

const live = [
  { mark: "tracker", title: "Skribly Tracker", text: "Issues for people and agents: Kanban boards, a Gantt chart, a calendar, time logs, signed webhooks, a REST API of 116 operations and MCP tools. Version 0.7.0.", badges: [badge("Next.js", "14171D", "", logo("nextdotjs")), badge("PostgreSQL", "4169E1", "", logo("postgresql")), site("tracker.skribly.pl")] },
  { mark: "hub", title: "Skribly Hub", text: "The home of an organisation: members, roles and the audit of who has access to what.", badges: [site("hub.skribly.pl")] },
  { mark: "id", title: "Skribly ID", text: "One sign-in for every Skribly app: OpenID with passkeys, organisations and scoped tokens.", badges: [site("id.skribly.pl")] },
  { mark: "feedback", title: "Skribly Feedback", text: "The public roadmap of every app, with votes on ideas, comments and a changelog.", badges: [site("feedback.skribly.pl")] },
  { mark: "newsletter", title: "Skribly Newsletter", text: "AI news every morning and a weekly issue checked by a person. A source under every item, free and without ads.", badges: [site("newsletter.skribly.pl")] },
  { mark: "docs", title: "Skribly Docs", text: "Guides and reference for every part, in English and Polish, from the first agent session to the Tracker API.", badges: [site("docs.skribly.pl")] },
  { mark: "ui", title: "Skribly UI", text: "The design system under every screen: tokens, plain CSS and 275 components on React Aria, in light, dark and high contrast.", badges: [badge("React Aria", "14171D", "", logo("react")), site("ui.skribly.pl")] },
  { mark: "core", title: "Skribly Core", text: "Shared contracts of the apps: identity, events, webhooks, API errors and typed API access. Version 0.3.0.", badges: [badge("TypeScript", "3178C6", "", logo("typescript")), badge("documentation", "C25B00", "https://docs.skribly.pl/core/")] },
  { mark: "api", title: "Skribly API", text: "The public API host of the ecosystem: one address that lists the apps and where their APIs and MCP servers are.", badges: [site("api.skribly.pl")] },
];

const project = (slug, title, text, links, alt) => `    <td width="33%" valign="top">
      <a href="${links[0][1]}"><img src="screen-${slug}.webp" alt="${alt}" width="100%"></a>
      <h3><img src="marks/${slug}.png" alt="" width="26" height="26" align="top"> ${title}</h3>
      <p>${text}</p>
      ${links.map(([label, href]) => `<a href="${href}">${label}</a>`).join(" · ")}
    </td>`;
const projects = [
  project("lex", "Lex", "Questions about Polish labour law, answered together with the exact provision they come from. Legal information, not legal advice.", [["lex.skribly.pl", "https://lex.skribly.pl/en"]], "Skribly Lex: a question about an appeal, the answer and the highlighted provision of the Labour Code"),
  project("recruitscout", "RecruitScout", "Public job offers ranked against your CV, with the reasons for every score, and CVs without invented facts.", [["recruitscout.skribly.pl", "https://recruitscout.skribly.pl/en"]], "RecruitScout: sample job offers with a score and what fits and what is missing"),
  project("venue", "Venue", "The back office of a wedding hall: guests, tables, diets and a sheet for the kitchen, with a portal for the couple.", [["About", "https://venue.skribly.pl/en"], ["Demo without an account", "https://venue-app.skribly.pl"]], "Skribly Venue: an example wedding with guests and tables"),
  project("som", "SOM", "The child-protection standards of a school, club or kindergarten, kept as a working system.", [["About", "https://som.skribly.pl/en"], ["Demo without an account", "https://som-app.skribly.pl"]], "Skribly SOM: an example staff list with what each person still has to sign"),
  project("archive", "Archive", "Handwritten registers turned into data, line by line beside the scan. A person verifies every entry.", [["About", "https://archive.skribly.pl/en"], ["Demo without an account", "https://archive-app.skribly.pl"]], "Skribly Archive: a line of a handwritten register beside its reading"),
];
projects.push(`    <td width="33%" valign="top">
      <h3>In development</h3>
      <ul>
        <li><b>Skribly Extension</b>, WCAG 2.2 checks in the browser, done on your computer</li>
        <li><b>MCP gateway</b>, one MCP address for the Skribly apps</li>
        <li><b>Skribly Bot</b>, answers from the docs on our Discord</li>
      </ul>
      <p>Lex, Venue, SOM and Archive are showcases; their demos run on made-up data.</p>
      <a href="https://projects.skribly.pl">Every project and its state</a>
    </td>`);

const repositories = [
  ["agent", "The desktop workbench for AI coding agents", "agent.skribly.pl"], ["agent-skills", "Skills, rules and hooks for every AI coding agent", "skills.skribly.pl"],
  ["homebrew-tap", "Homebrew cask of Skribly Agent"], ["scoop-bucket", "Scoop bucket of Skribly Agent"],
  ["skribly.pl", "The main site", "skribly.pl"], ["agent.skribly.pl", "Site of Skribly Agent", "agent.skribly.pl"], ["skills.skribly.pl", "Catalogue of the skills", "skills.skribly.pl"],
  ["docs.skribly.pl", "Documentation", "docs.skribly.pl"], ["projects.skribly.pl", "Every project and how far it is", "projects.skribly.pl"], ["newsletter.skribly.pl", "Page of the newsletter", "newsletter.skribly.pl"],
  ["ui.skribly.pl", "Gallery of the design system", "ui.skribly.pl"], ["tools.skribly.pl", "List of what is live today", "tools.skribly.pl"], ["status.skribly.pl", "Status of the services", "status.skribly.pl"],
  ["trust.skribly.pl", "Security, privacy and accessibility", "trust.skribly.pl"], ["dc.skribly.pl", "Invite to the Discord community", "dc.skribly.pl"],
].map(([name, what, host]) => `| [${name}](https://github.com/skribly/${name}) | ${what} | ${host ? `[${host}](https://${host})` : ""} |`);

const people = [["Dawid Olko", "dawidolko"], ["Piotr Smoła", "PiotrSmola"], ["Michał Pilecki", "Prawy126"], ["Konrad Pluta", "g00staw"], ["Mateusz Olko", "OlkoMateusz"]];

const readme = `<div align="center">
  <a href="https://skribly.pl">${picture("art/header", "Skribly, an open ecosystem around AI agents: Skribly Agent, agent-skills, Tracker, Hub, Skribly ID, Feedback, Newsletter and Docs")}</a>
</div>

<br>

<p align="center">
  Coding agents side by side · Local-first, your own models · Integrations over MCP
</p>

<div align="center">
  ${top.join("\n  ")}
</div>

---

## About Skribly

**Skribly** is an open ecosystem of tools, integrations and apps for people who build software with AI coding agents. The agents run on your computer, on your own logins and keys; the tasks, the rules and the documentation around them live in one family of tools on shared foundations.

It is a private, non-commercial project of five co-authors. **Skribly Agent** and **agent-skills** are open source under the MIT licence, and the other repositories open step by step.

<p align="center">
  ${picture("art/flow", "How work goes in Skribly: a task, an agent session on its own branch, work with skills, and a reviewed commit approved by a person")}
</p>

---

## Open source, ready to use

<table>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://agent.skribly.pl"><img src="screen-agent.webp" alt="agent.skribly.pl: every coding agent, one local IDE" width="100%"></a><br><br>
      ${picture("marks/agent-mark", "", 'width="60"')}<br>
      <h3><a href="https://github.com/skribly/agent">Skribly Agent</a></h3>
      <p align="left">The desktop workbench for coding agents: Claude Code, Codex, Cursor Agent, Gemini CLI and nine more side by side, each in its own Git worktree, with tasks, diffs and review in one window. No account and no telemetry.</p>
      ${[release("agent"), badge("Electron", "47848F", "", logo("electron")), badge("macOS · Windows · Linux", DARK), site("agent.skribly.pl")].join("\n      ")}
    </td>
    <td width="50%" valign="top" align="center">
      <a href="https://skills.skribly.pl"><img src="screen-skills.webp" alt="skills.skribly.pl: skills that make coding agents work your way" width="100%"></a><br><br>
      ${picture("marks/skills-mark", "", 'width="60"')}<br>
      <h3><a href="https://github.com/skribly/agent-skills">agent-skills</a></h3>
      <p align="left">60 short, tested procedures for 15 coding agents. They take a task from a ticket to a reviewed, tested commit with the commands and conventions of your own project, and need no runtime dependencies.</p>
      ${[release("agent-skills"), badge("60 skills", DARK), badge("15 agents", DARK), site("skills.skribly.pl")].join("\n      ")}
    </td>
  </tr>
</table>

\`\`\`bash
# Skribly Agent on macOS
brew install --cask skribly/tap/skribly-agent

# Skribly Agent on Windows
scoop bucket add skribly https://github.com/skribly/scoop-bucket
scoop install skribly/skribly-agent

# agent-skills for every agent on this computer
npx github:skribly/agent-skills install --target all
\`\`\`

Linux packages (AppImage, deb and rpm) and every other installer are on the [releases page](https://github.com/skribly/agent/releases/latest).

---

## Apps and foundations

<table>
  <tr>
    <td width="50%" valign="top"><a href="https://skribly.pl/apps/skribly-tracker/"><img src="screen-tracker.webp" alt="Skribly Tracker: tasks that people and agents read the same way" width="100%"></a></td>
    <td width="50%" valign="top"><a href="https://docs.skribly.pl"><img src="screen-docs.webp" alt="Skribly documentation with search and the latest changes" width="100%"></a></td>
  </tr>
</table>

${rows(live.map((item) => card(item, 33)), 3)}

<p align="center">
  <a href="https://skribly.pl">${picture("art/ecosystem", "The Skribly ecosystem: Skribly Tracker, Skribly Agent and agent-skills, the platform and foundations under them, and the five people who build it")}</a>
</p>

---

## Projects built on it

${rows(projects, 3)}

---

## Open repositories

The repositories named after an address hold the published files of that site, served by GitHub Pages.

| Repository | What it is | Live |
| --- | --- | --- |
${repositories.join("\n")}

---

## The people

<p align="center">
  ${people.map(([name, login]) => `<a href="https://github.com/${login}"><b>${name}</b></a>`).join(" · ")}
</p>

<p align="center">
  Questions and ideas: <a href="https://dc.skribly.pl">Discord</a> · <a href="https://feedback.skribly.pl">the public roadmap</a> · <a href="mailto:contact@skribly.pl">contact@skribly.pl</a>
</p>

<div align="center">
  <a href="https://skribly.pl">${picture("art/footer", "The agents write, and you decide what stays. skribly.pl")}</a>
</div>

<br>

<p align="center">Site by <a href="https://dawidolko.pl">Dawid Olko</a> and the Skribly co-authors</p>
`;
await writeFile(new URL("../profile/README.md", import.meta.url), readme);
