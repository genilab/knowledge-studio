# Field Notes example

This fictional local project has two public requests, no remote repository and no maintenance actions. The same request appears in two forms below. Getting Started explains why someone would use it. Available Actions gives the full syntax and result. Use the target’s own capabilities and setup when adapting this example.

```markdown
<h1 align="center">Field Notes</h1>

<p align="center">A field journal to track how places change over time.</p>

## Overview

Field Notes keeps observations from each site visit together. Each entry links a place and a date to your original notes.

Our vision is to help field teams decide where to look more closely on their next visit. You choose which observations to compare. The agent points out differences and shows you the notes behind them.

The operating cycle follows the sequence below.

**Record a visit → Compare observations → Plan the next visit**

- **Record a visit.** You describe what you saw so someone returning to the site knows what to look for.
- **Compare observations.** The agent links each difference to the entries you can check.
- **Plan the next visit.** You decide which changes deserve a closer look.

### Why do we need this?

There is a growing need for a shared record of observations when working with teams that visit the same sites at different times. In this context, this project delivers three benefits.

- **Keep visits distinct.** Each entry records where and when someone made an observation.
- **Check a difference.** Read both entries to see whether the visitors observed the same part of the site.
- **Choose what to revisit.** Identify an observation that needs a second look before drawing a conclusion.

## Getting Started

You can use Field Notes **(1) to keep a field journal** of your observations, or **(2) to compare site visits** and decide what to inspect next.

### How do I start a field journal?

Open the local `field-notes` folder in your AI coding agent. Start with the first request in the [skills catalog](skills/INDEX.md).

1. `Record visit {site}` — This process lets you keep observations from one visit together. Give the agent the site name, date and your notes. The agent creates a dated entry so you can find it the next time you visit.

### How do I start a comparison of site visits?

Open the local `field-notes` folder in your AI coding agent. Choose a site with at least two dated entries.

1. `Compare visits {site}` — This process helps you decide what to inspect on your next visit. The agent compares the two most recent entries unless you choose other dates. You can follow the links to both notes to check each difference.

## Available Actions

- `Record visit {site}` saves a dated entry with the original notes.
- `Compare visits {site} [on {date1} and {date2}]` lists differences between two visits and links to both entries.
```
