# Private project example

This fictional private project maintains one registered report and a visit register declared by its visit-recording skill. It has one indexed topic and three public actions. Its owner skipped the infographic. The report destination in its master index is `../assets/reports/spring-count.md`.

```markdown
<h1 align="center">Field Notes</h1>

<p align="center">A field journal for tracking changes between site visits.</p>

## Maintained Documents

- [Spring bird count at Alder Marsh](assets/reports/spring-count.md) summarizes sightings by species across the spring visits.
- [Site visit register](assets/registers/site-visits.md) records the date, location and observer for each visit.

## Available Knowledge

- [Alder Marsh](knowledge/alder-marsh/info.md) covers monthly bird sightings and the survey notes behind them.

## Available Actions

- `Show status` summarizes topics, reports and available skills by default when you open the project.
- `Record visit {site}` saves a dated entry with the original notes.
- `Compare visits {site} [on {date1} and {date2}]` lists differences between two visits.
```
