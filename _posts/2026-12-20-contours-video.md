---
title: "Video: Contour Maps from Six Million GPS points"
date: 2026-12-20T12:00:00
excerpt: "A screen recording of GeoPolars and Omasheet together: open six million places from GeoParquet, ask where it is busiest and where the next pharmacy is a long way off, then draw London as a contour map."
header:
  teaser: /assets/images/contours-video.jpg
categories:
  - blog
tags:
  - Omasheet
  - GeoPolars
  - maps
  - video
  - update
---

[![Omasheet 0.1.15: GPS points, maps and contours](/assets/images/contours-video.jpg)](https://youtu.be/VIDEO_ID)

Today marks the release of Omasheet v0.1.15 and the theme is GPS support. This is timely since [GeoPolars](https://github.com/pola-rs/geopolars) was announced last week, coincidentally in time for this GPS support to be aligned and tested in a GeoPolars workflow setting.

I have made a new video on the [YouTube channel](https://www.youtube.com/@librasteve). It is a screen recording of an AI authored demo workflow, using the Omasheet AI skill... here's the prompt sequence (which was pretty much right first time):

```text
make a demo for Omasheet GPS features - maybe take overture_places.parquet make a new script proposal and make the GeoPolars run be fairly hardcore

i would like places.omx to have a view on the source file and a richly worded comments to describe what is going on

wrap the comment please

at the bottom state how many lines of OMX in the .omx
```

Why GeoPolars - well, if you have been following along, you will already know that Omasheet is built on the Rust Polars platform which in turn uses the Apache Arrow columnar data file engine. So lightning fast dataframe queries and transformations in a fast pure Rust spreadsheet. It has the latest Polars 2.2 streaming support so can open, show and query a `.parquet` file much larger than the DRAM size. 

## GeoParquet places source

The places come as a GeoParquet file of about 800 MB. Omasheet opens it in place, with no export and no CSV, and only loads what you scroll to. A point is still a point: the geometry column arrives as type `GPS`.

## Python GeoPolars Script for heavy lifting

The counting and measuring is a short [GeoPolars](https://github.com/geopolars/geopolars) script. It keeps the places with a confidence over 0.7 that are not permanently closed (about 3.6 million of them), moves every point from degrees onto Europe's equal-area grid in metres, and asks three questions:

1. **Where is it busiest?** Cut the map into squares 1 km on a side and keep the 500 fullest. The top one is in Soho, with 9,524 places of 205 kinds. Paris first appears in fourth place.
1. **Where is it a long way to the next pharmacy?** A spatial join of the pharmacies with themselves. The loneliest are in Spain and southern France, led by one in Canal de Berdún, in the Spanish Pyrenees, nearly 25 km in a straight line from its nearest neighbour.
1. **What does London look like up close?** Every square kilometre within 10 km of Charing Cross, with how many places it holds.

The Python script is [`geopolars_places_demo.py`](https://github.com/librasteve/omasheet/blob/main/examples/showcase/scripts/geopolars_places_demo.py), which writes the commented `places.omx` and counts its lines on each run.

In the recording the whole run takes about a second. The answers are written back as GeoParquet, ready to open in Omasheet.

## Omasheet for pretty pics

A contour plot joins points of equal value, as the lines on a walking map join points of equal height. Here the height is crowding, so the West End and the City stand up as two peaks.

![London places per square kilometre as a contour plot over a street map, beside the table it is drawn from](/assets/images/contours-london.jpg)

This is all it takes in the `.omx` file:

```
plot Density
type: contour
data: London
x: Place
y: Places
title: Places in each square kilometre of London
width: 720
height: 560
levels: 6
map: detail mono muted
```

## Plaintext file

The sheets, their column types and the plot are all in one plain-text file, which the AI authored script writes verbatim. It is 29 lines of OMX once you set aside the comments and blank lines, so you can read it, diff it and share it.

## Try it yourself

You will need Omasheet, [uv](https://docs.astral.sh/uv/) and a clone of the [repository](https://github.com/librasteve/omasheet). From its top folder:

```sh
demo_data/fetch.sh
uv run examples/showcase/scripts/geopolars_places_demo.py
omasheet target/geopolars-demo/places.omx
```

The first line downloads the demo data, which is large (it includes the taxi trip files used by other demos). Then press F7 to see the map. The [guide](/guide/) has the install line for macOS, Omarchy and Windows.

~librasteve

Map data © OpenStreetMap contributors. Places data from Overture Maps. Geopolars from https://github.com/pola-rs/geopolars.

PS. Click on `feed` below if you would like to hear more ...
