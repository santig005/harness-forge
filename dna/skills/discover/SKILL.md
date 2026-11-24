---
name: discover
description: Research whether an idea is worth building before building it - prior art, saturation, demand signals and who already won with it - with every claim backed by a link or a number and kill criteria set before looking. Use when choosing between ideas, validating a product, channel or video theme, or doing competitive or market research for any project.
argument-hint: <idea or list of ideas> [time budget]
---

# Discover

Answer three questions per idea, with evidence: **does it already exist, how crowded is it, and is
there pull for it?** The output is a verdict (continue, adjust, kill), not a report to admire.

## 1. Pre-register (before any search)

Write at the top of `DISCOVERY.md`:

- The ideas, one line each.
- The time budget. Default: 45 min for an hours-long project, half a day for weeks, two days for
  months. Stop at the budget and decide with what you have.
- **Kill and adjust criteria**, decided now. Examples: "kill if three funded products already do
  exactly this for the same user", "adjust if the theme holds more than 20% of past entries".
- Where you will look. The active pack lists its sources; otherwise pick from the table below.

## 2. Search

| Question | Where to look |
|---|---|
| Does it exist? | Product Hunt, app stores, GitHub, YouTube/TikTok search, past event galleries |
| How crowded? | Count matches in a defined window (repos created during past events, channels in a niche, apps in a category) and report the share |
| Is there pull? | Google Trends, search volume, app reviews (1–2 star reviews are unmet needs), forums, view-to-subscriber ratios |
| Who won with it? | Past winners, top channels, top-grossing apps, and what they did differently |

Rules:

- Every claim gets a link or a number. "Popular" without a figure is not a finding.
- Prefer data you can count (an API, a search with a date filter) over a model's impression.
- Reading competitors' public work is fair; copying it is not.
- When a source is unreachable, say so; do not fill the gap from memory.

## 3. Verdict

For each idea, in `DISCOVERY.md`:

```markdown
### <idea>
- Exists: <yes/partly/no> — <links>
- Crowding: <share or count, with method>
- Pull: <signal, with number>
- Who won with it and why: <one line>
- Verdict: continue | adjust (<the twist that escapes the crowd>) | kill — against the criteria in section 1
```

Close with the open lanes you found: themes with pull and little crowding. Hand the result to
`/dna:decide`.
