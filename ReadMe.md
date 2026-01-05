# Photo Collage Generator

## Overview

This project explores **photo collage generation**, with a focus on dynamically assembling layouts that can gracefully handle pictures with **different sizes and aspect ratios**.

Beyond experimentation, the long-term target use case is to power a **digital picture frame** (e.g. an OLED screen driven by a single-board computer) that displays **collages dynamically generated** from a source of photos.

The project is intentionally modular, allowing different data sources, layout strategies, and rendering backends to be combined and tested easily.

## Goals

* Experiment with dynamic photo layout algorithms
* Handle heterogeneous image sizes and aspect ratios
* Keep components loosely coupled and composable
* Support multiple rendering targets (image, web, 3D)
* Provide a simple CLI to assemble and run pipelines

## High-Level Architecture

The system is composed of **three main components**, orchestrated via a **command-line interface**.

```
Data Loader  →  Layout Generator  →  Renderer
```

### 1. Data Loader

Responsible for retrieving pictures from various sources.

Supported / planned loaders:

* Local folder
* Network share
* HTTP API

Each loader produces a uniform internal representation of images, independent of their source.

### 2. Layout Generator

Responsible for assembling pictures into a coherent layout.

Current and planned approaches:

* Bin Packing–based algorithms
* Exploration of alternative layout strategies

The layout generator focuses purely on **geometry and placement**, without concern for how the result is rendered.

### 3. Renderer

Responsible for turning a layout into a visible output.

Supported / planned renderers:

* Single raster image
* HTML page
* 3D rendition

Each renderer consumes the same layout description and produces a different type of output.

## Command Line Interface

A command-line interface (CLI) is used to:

* Select a data loader
* Choose a layout generator
* Choose a renderer
* Run the full pipeline end-to-end

This makes it easy to experiment with different combinations without changing code.


## Building & Development

### Requirements

* Python 3.x
* `pip`
* `virtualenv` (or equivalent)

### Setup

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```


## Testing

* Tests are written using **pytest**
* Run the test suite with:

  ```bash
  pytest
  ```

## Status

This is an **experimental project**.
APIs, internal structure, and approaches are expected to evolve as new layout strategies and renderers are explored.


## Future Ideas

* Smarter aesthetic heuristics for layouts
* Time-based or event-based photo rotation
* Hardware-specific optimizations for SBC-driven displays
* Interactive or animated collages
