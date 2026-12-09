---
title: "Video: Color and Omarchy Themes in Omasheet"
date: 2026-12-09T12:00:00
excerpt: "A short screen recording of the new Color type: pick a color from the screen, load your Omarchy theme as a sheet, and apply a sheet back as a new theme."
header:
  teaser: /assets/images/omarchy-color-video.jpg
categories:
  - blog
tags:
  - Omarchy
  - Omasheet
  - video
  - update
---

[![Omasheet: Color and Omarchy themes](/assets/images/omarchy-color-video.jpg)](https://youtu.be/1JDcXy2z_Es)

The new video is up on the [YouTube channel](https://www.youtube.com/@librasteve). It is a screen recording of the `Color` type that arrived in [Omasheet 0.1.14](/r/v0.1.14/), and of what it makes possible on Omarchy.

## Color is a type

A cell written as a CSS color is a `Color`: `#ff8800`, `rgb()`, `hsl()`, `oklab()`, `oklch()`, or a name in angle brackets. A `Color` cell shows a swatch beside its value. Colors add, subtract, scale and `mix` in OKLab, so `0.3*a + 0.7*b` is a blend, and `.lightness()`, `.chroma()`, `.hue()` and `.distance()` take one apart.

## An eyedropper on the style bar

On [Omarchy](https://omarchy.org/) the style bar has an eyedropper, and its menu does three things:

1. **Pick color** picks one from anywhere on the screen into the selected cells.
1. **Load theme** puts in a sheet of the colors of the theme in use, a row for each role of its `colors.toml`.
1. **Apply as theme** makes a new theme from the `Role` and `Tint` columns of the sheet and puts it in use.

Because a `Tint` is a `Color` cell, it may be a formula: derive every accent from one base color with `mix`, change the base, and apply. A stock theme is never changed, and to go back you `omarchy theme set` the theme you had.

## Why a spreadsheet?

A theme is a table of roles and colors, which is what a spreadsheet is for. The sheet gives you the swatches to see, the arithmetic to keep the colors in proportion, and undo for free. And since an Omasheet file is plain text, a theme you have made is something you can keep, diff and share.

Why not try it yourself? The [guide](/guide/) has the install line for macOS, Omarchy and Windows.

~librasteve

PS. Click on `feed` below if you would like to hear more ...
