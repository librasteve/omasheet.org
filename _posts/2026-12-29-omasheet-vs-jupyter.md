---
title: "Video: Omasheet vs Jupyter: an AI workflow"
date: 2026-12-29T09:00:00
excerpt: "The same job done twice: Claude checks an energy statement with a Jupyter notebook, and then with Omasheet, where the sheets, plots, report and Python are all in one plain text file."
header:
  teaser: /assets/images/energy-statement-video.jpg
categories:
  - blog
tags:
  - Omasheet
  - Jupyter
  - AI
  - video
  - update
---

<p class="cta"><a class="btn primary" target="_blank" rel="noopener" href="https://youtu.be/Op_9pSAZg6c">▶ Watch the video on YouTube</a></p>

[![Omasheet vs Jupyter: an AI workflow](/assets/images/energy-statement-video.jpg)](https://youtu.be/Op_9pSAZg6c)

There is a new video on the [YouTube channel](https://www.youtube.com/@librasteve). It is a screen recording of the same job done twice: Claude is asked to check an energy statement, first with a Jupyter notebook and then with Omasheet.

## The prompt

Apart from naming the tool - **jupyter** or **omasheet** - the two prompts are the same. Here is the Omasheet one:

> lets pretend that this is a new statement from a set of monthly statements - use **omasheet** as a record of this process, so we want to read the pdf, extract the energy usage, add it to a table of history, check for any errors (ie highlight any inconsistencies or surprisingly high / low usage), on a monthly basis - record a table of historic usage by fuel type, record a table of amounts show changes in standing charges (and the annual effect) check that the monthly payment and annual projected use are in line and not too high / low and draw some pretty charts [make up 3 years of history and show year on year changes to fuel use by plotting a line for each year on a chart with x-axis jan-dec]

(The statement is an anonymised sample, and the history before October 2026 is made up.)

## With Jupyter

Claude built a notebook, `energy.ipynb`, which reads the PDF, checks the bill, adds it to a `history.csv` and charts the result. A second script, `make_history.py`, creates the made-up history.

## With Omasheet

Claude built `energy.omx`. The sheets, the plots, the report and the Python that reads the PDF are all in that one plain text file. The script is kept in the file's notes, so the file carries the means to update itself with the next statement:

## The Result

Both approaches are one-shot and answer the questions in the prompt.

Similarities:

- combine an LLM and an app
- you can interact and tune the result
- format a user-friendly report with tables and plots
- make a Python script to read the PDF
- no tokens are used for numeric calculations
- the risk of hallicinating math results is avoided
- a consistent framework for repeated runs
- a system of record for archival

Omasheet's unique benefits:

- just a simple app, no need to start a `jupyter notebook` server
- a single file (jupyter makes multiple files which must be managed together)
- the underlying Python code is normally hidden
- no code is needed to make table and plot cells (avoids possible errors)
- plots can be tweaked via an nice interface (jupyter needs more AI prompting)

```text
.
├── edf-energy-statement-2027-01-01.pdf
├── jupyter
│   ├── energy.ipynb
│   ├── history.csv
│   └── make_history.py
└── omasheet
    └── energy.omx
```

Omasheet is designed for the AI-era, this shows how Notes and Records support repeatable and archivable workflows.

## Try it yourself

The [guide](/guide/) has the install line for macOS, Omarchy and Windows, and the source is on [GitHub](https://github.com/librasteve/omasheet).

~librasteve

PS. Click on `feed` below if you would like to hear more ...
