---
title: "Omasheet vs Jupyter: an AI workflow"
date: 2026-12-29T09:00:00
excerpt: "I have fallen in love with AI. I used to love Jupyter, but now that affair is cooling. Which is odd..."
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

## The Love Affair

I have fallen in love with AI. I used to love Jupyter, but now that affair is cooling. Which is odd, because I would have thought that a threesome with Claude and Jupyter would be lovely [Ed - ffs cut out the innuendos].

So why did I think that AI+Jupyter would be awesone, and what went wrong?

Let's use the example of handling an energy statement, which goes something like:

1. Read the numbers from a PDF
2. Append them to a persistent record
3. Visualize trends 
4. Highlight any issues

Now OpenAI, Anthropic, Google and so on would have you think that the best way to do this is to upload the PDF to AI every month, and have AI be the persistent record keeper and create the plots as AI assets for view or download. I can see why they think that - let all your base belong to me.

Not me. I think that the best partitioning of this workflow is:

* Have your AI write a Python script to read the PDF
* Keep the persistent record in your own files (as CSV, .xlsx or similar)
* Use a plotting tool to visualize data and see trends
* Use AI to check for any issues and to write a fancy report

Why my way? It employs the best tool for each task; I can change AI vendor anytime; it saves a lot of tokens ($$$); and it avoids feeding tables of numbers to AI with the risk of numeric errors. And, with plots and graphs, I find it super useful / a necessity to be able to quickly iterate and polish the view.

If you agree that this makes sense, read on. If not, well maybe you love AI even more than me.

## The Doubts

I've been frequent user of Jupyter over the years, running many jobs this way with Python as the scripting language and Jupyter notebooks to hold the code, sequence the steps, store intermediate data, make nice plots and provide an interactive proving ground before sending off a final report for less technical users as a PDF. And that has worked fine.

Or has it?

Well I had some nagging doubts that this was the most elegant and effective tool for the job. In developing Omasheet, I had at the back of my mind that maybe an AI oriented spreadsheet with plots and reports _could_ be better. Now it is time to out Jupter and Omasheet to the test.

## The Prompt

Turns out that this prompt works fine for both approaches - just swap the word **jupyter** > **omasheet***, check that the AI skill is loaded and repeat.

> lets pretend that this is a new statement from a set of monthly statements - use **jupyter** as a record of this process, so we want to read the pdf, extract the energy usage, add it to a table of history, check for any errors (ie highlight any inconsistencies or surprisingly high / low usage), on a monthly basis - record a table of historic usage by fuel type, record a table of amounts show changes in standing charges (and the annual effect) check that the monthly payment and annual projected use are in line and not too high / low and draw some pretty charts [make up 3 years of history and show year on year changes to fuel use by plotting a line for each year on a chart with x-axis jan-dec]

(The PDF statement is an anonymised sample, and the history before October 2026 is made up.)

## With Jupyter

Claude built a notebook, `energy.ipynb`, which has code cells that run to read the PDF, check the bill, add it to a `history.csv` and plot the trends.

## With Omasheet

Claude built `energy.omx`. The sheets, the plots, the report and the Python that reads the PDF are all in a single plain-text file.

## The Result

Both approaches are one-shot and answer the questions in the prompt.

Similarities:

- combine an LLM and an app
- interact and tune the result
- a user-friendly report with tables and plots
- Python script to read the PDF
- no tokens are used for numeric calculations
- a consistent framework for repeated runs
- a system of record for archival

Omasheet's unique benefits:

- just a simple app, no need to start a `jupyter notebook` server
- a single file (Jupyter makes a `.csv` and an `.ipynb`)
- the Python code is hidden (nicer for non-tech users)
- tables and plots need no code (avoids possible errors)
- plots can be tweaked in a GUI (no need to AI prompt every time)

So, if Jupyter is creaking a little for your workflow(s), then give Omasheet a try... its designed for the AI-era.

## Try it yourself

The [guide](/guide/) has the install line for macOS, Omarchy and Windows, and the source is on [GitHub](https://github.com/librasteve/omasheet).

~librasteve

PS. Click on `feed` below if you would like to hear more ...
