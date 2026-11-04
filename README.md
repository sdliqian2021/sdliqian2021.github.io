# Qian Li's Technical Blog

This public repository is the umbrella GitHub Pages site for Qian Li's
technical blogs.

- Technical essays are published directly from this repository. Every essay is
  written in Chinese first and published as a bilingual pair: the Chinese page
  under `/zh/posts/` and the English page under `/posts/`. Each page links to
  its companion through the language switch.
- Tire & Rubber Intelligence remains a separate project site at
  `/tire-and-rubber-weekly-intelligence-report/`.
- Engineering AI Intelligence remains a separate project site at
  `/engineering-ai-monthly-intelligence/`.
- Shared navigation and visual styling connect the three sites without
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

One local server previews all three repositories:

- Technical Thoughts: `http://127.0.0.1:4000/`
- Tire & Rubber Intelligence:
  `http://127.0.0.1:4000/tire-and-rubber-weekly-intelligence-report/`
- Engineering AI Intelligence:
  `http://127.0.0.1:4000/engineering-ai-monthly-intelligence/`

The navigation stays local. Save a homepage, article, report, layout, or CSS
change and refresh the browser. Press `Ctrl+C` to stop. No commit, push, deploy,
or story-index change occurs.

## To do List

- 在每篇信息文章的前面加入一些自己的讨论
