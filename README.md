# Qian Li's Technical Blog

This public repository is the umbrella GitHub Pages site for Qian Li's
technical blogs.

The public architecture has four sections, shared by the navigation of all
three repositories:

- Technical thoughts (技术随想) are published directly from this repository and
  gather all of the author's analysis — standalone essays as well as pieces
  that grew out of the opening commentary in the intelligence reports. Every
  essay is written in Chinese first and published as a bilingual pair: the
  Chinese page under `/zh/posts/` and the English page under `/posts/`. Each
  page links to its companion through the language switch.
- Reading language: the site opens in English. The root homepage (`/`) and
  every listing show the English card of each pair with an `English | 中文`
  link row, and the language switch at the top of every page leads to the
  Chinese companion. The Chinese homepage lives at `/zh/` and lists the same
  essays in Chinese. Authoring order is unchanged: Chinese is always written
  and reviewed first, and the English page is derived from it.
- Tire & Rubber Intelligence remains a separate project site at
  `/tire-and-rubber-weekly-intelligence-report/`. Its home page first gathers
  all tire-related technical thoughts (driven by that repository's
  `_data/related_essays.json`) and then lists the weekly reports.
- Engineering AI Intelligence remains a separate project site at
  `/engineering-ai-monthly-intelligence/`. Its home page likewise gathers all
  Industrial-AI-related technical thoughts (its own
  `_data/related_essays.json`) before the monthly reports.
- Open projects (开源项目) is a bilingual page pair (`/projects.html`,
  `/zh/projects.html`) in this repository that records open-source side
  projects the author wants to build in the open (expressive AI robotic lamp,
  personal digital twin for short videos). The homepage lists them in a
  dedicated section.

Shared navigation and visual styling connect the three sites without
combining their private editorial workflows.

Only publication-ready files belong here. Working notes and private assets are
maintained in the separate Industrial AI workspace. A single named essay pair is
copied into this repository whenever the author chooses to publish or update
it.

The human author reviews the local Git changes, commits, and pushes them. GitHub
Pages then publishes from the `main` branch and repository root.

## Preview all three public sites locally

From PowerShell in this repository, run:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\start_preview.ps1
```

The relative command works only after PowerShell has been changed into this
repository. Alternatively, open the repository's `tools` folder in File
Explorer and double-click `start_preview.cmd`.

One local server previews all three repositories (append `zh/` to any of
these for the Chinese homepage):

- Technical Thoughts: `http://127.0.0.1:4000/`
- Tire & Rubber Intelligence:
  `http://127.0.0.1:4000/tire-and-rubber-weekly-intelligence-report/`
- Engineering AI Intelligence:
  `http://127.0.0.1:4000/engineering-ai-monthly-intelligence/`

The navigation stays local. Save a homepage, article, report, layout, or CSS
change and refresh the browser. Press `Ctrl+C` to stop. No commit, push, deploy,
or story-index change occurs.

## Related technical thoughts convention

Technical thoughts (essays) are always published in this repository. Each
intelligence repository keeps a curated list of the essays related to its
domain in `_data/related_essays.json`; its homepage renders that list as a
"技术随想" section above the report list. When a new tire-related or
Industrial-AI-related essay is published here, add a matching entry to the
corresponding intelligence repository's data file. Each entry carries `date`,
`title_zh`, `url_zh`, `description_zh`, and the English companion's
`title_en`, `url_en`, and `description_en`; every listed essay is a
Chinese-first bilingual pair. The English homepage of each intelligence site
renders the `*_en` fields and its `/zh/` homepage renders the `*_zh` fields.
URLs are root-relative main-site paths such as `/zh/posts/example.html`; the
templates prefix them with `site.primary_site_url`.
