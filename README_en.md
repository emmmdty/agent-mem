<div align="center">

# agent-mem

### Learn Agent Memory from Scratch

**A hands-on, honest, and checkable Chinese open tutorial on memory for LLM agents.** Starting from a tiny preference ("please don't put cilantro in my noodles") and a from-scratch memory system called **MiniMem**, the book walks through vector retrieval, graph memory, bi-temporal facts, layered scheduling, skill memory, and evaluation/security.

[![CI](https://github.com/emmmdty/agent-mem/actions/workflows/ci.yml/badge.svg)](https://github.com/emmmdty/agent-mem/actions/workflows/ci.yml)
[![Docs](https://img.shields.io/badge/Read%20online-GitHub%20Pages-3f7ef0.svg)](https://emmmdty.github.io/agent-mem/)
[![Exercises](https://img.shields.io/badge/Exercises-12%20graded-orange.svg)](./exercises/README.md)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-lightgrey.svg)](./LICENSE.txt)
[![Code License: MIT](https://img.shields.io/badge/code-MIT-green.svg)](./LICENSE-CODE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)

[Read online](https://emmmdty.github.io/agent-mem/) · [30-min route](./docs/入门路线.md) · [Interactive labs](./docs/interactive/retrieval.html) · [Exercises](./exercises/README.md) · [简体中文](./README.md)

</div>

> **Note**: the tutorial body is written in Simplified Chinese. This page is an English overview.

## What this is

`agent-mem` is an engineering-first, beginner-accessible tutorial on **LLM agent memory**. Rather than cataloguing frameworks, it asks you to answer three questions by the end:

1. Which **representations** and **operations** make up a memory system — and why is that decomposition more useful for writing code than the working/episodic/semantic/procedural split borrowed from cognitive psychology?
2. For the design you picked: how many tokens, milliseconds, and dollars does one write and one retrieval cost?
3. If someone poisons your memory store, what happens — and how would your tests catch it?

The book is built around **MiniMem**, a memory system written from scratch across the chapters: from a naive conversation buffer to vector retrieval, an entity graph, bi-temporal facts, self-organizing notes, layered paging, a skill library, and an evaluation harness. Chapters 1–8 implement the same `MemoryStore` interface. Chapter 9 explores model editing separately, and chapter 10 evaluates the stores.

## What you get

- **10 chapters + 4 appendices** ([online docs](https://emmmdty.github.io/agent-mem/)) with hands-on scripts and honest cost accounting
- **6 self-contained interactive HTML labs** in [`docs/interactive/`](./docs/interactive/retrieval.html) — open offline in any browser, zero dependencies
- **12 graded offline exercises** in [`exercises/`](./exercises/README.md) with starter, solution, auto-checks and explanations (no API key needed)
- **24 illustrated Xiaohongshu posts** in [`xiaohongshu/`](./xiaohongshu/README.md) and **16 long-form WeChat/GitHub articles** in [`wechat/`](./wechat/README.md)
- **Research notes** on the 2026 agent-memory landscape in [`research/`](./research/2026-12-agent-memory-landscape.md)

## Framework: representation × operation × substrate

```
Representation              Operation                 Substrate
├─ Parametric               ├─ Encoding               ├─ Memory / files
│  (in weights, ch.9)       ├─ Consolidation          ├─ Vector store
├─ Contextual-unstructured  ├─ Indexing               ├─ Graph store
│  (raw text / summaries)   ├─ Retrieval              ├─ Relational store
└─ Contextual-structured    ├─ Updating               └─ Model weights
   (graphs / skills)        ├─ Forgetting
                            ├─ Compression
                            └─ Reflection
```

## Chapters

| # | Topic | MiniMem module | Compute |
| :-- | :--- | :--- | :--- |
| 1 | Why agents need memory | `MemoryStore`, `BufferMemory` | CPU |
| 2 | Context & long-context memory | `WindowMemory` | CPU (optional single-GPU extension) |
| 3 | Retrieval-augmented memory | `VectorMemory` | CPU |
| 4 | Structured & graph memory | `GraphMemory` | CPU |
| 5 | Temporal awareness & knowledge evolution | `TemporalGraphMemory` | CPU |
| 6 | Agentic & self-organizing memory | `AgenticMemory` | CPU + API |
| 7 | OS-style layered memory & scheduling | `LayeredMemory` | CPU + API |
| 8 | Experience & skill memory | `SkillMemory` | CPU + API |
| 9 | Parametric memory & continual learning | (comparison only) | CPU demo, GPU for model editing |
| 10 | Evaluation, security, and deployment | `EvalHarness` | CPU + API |

Every chapter offers an offline CPU experiment. Chapters marked "CPU + API" can optionally use an OpenAI-compatible endpoint. The chapter 9 model-editing experiments require a separate GPU environment. Of the eight MiniMem implementations, five core stores share the uniform `ALL_STORES` contract tests and the other three have chapter-specific tests.

## Quick start

Requires Python 3.10+. Recommended: [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/emmmdty/agent-mem.git
cd agent-mem

uv sync --extra graph --extra dev
export AGENT_MEM_EMBED_MODEL=fake
uv run --no-sync python docs/chapter1/code/01_goldfish_agent.py   # first offline experiment
uv run --no-sync python exercises/run_all.py           # run all 12 reference exercises
```

No uv? `python -m venv .venv && source .venv/bin/activate && pip install -e ".[graph,dev]"` works too.

Open any file in [`docs/interactive/`](./docs/interactive/retrieval.html) directly in a browser for the interactive lessons — no build step, no network.

## On the numbers you'll read elsewhere

Vendor-reported scores on LoCoMo / LongMemEval contradict each other and are hard to reproduce; an independent audit of LoCoMo has documented answer-key errors and lenient LLM judging. This tutorial tags every third-party number with its provenance (📄 paper / 🏢 vendor claim / ⚠️ disputed / 🕐 time-sensitive) and never uses a disputed number as a conclusion. See chapter 10.

## License

Content: [CC BY-NC-SA 4.0](./LICENSE.txt). Code: [MIT](./LICENSE-CODE).
