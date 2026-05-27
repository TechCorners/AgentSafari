# Agent Safari

Welcome to **Agent Safari**, the colorful Python-first adventure for enterprise teams who want their agent designs to feel like a game.


<p align="center">
  <img src="https://img.shields.io/badge/Google%20ADK-2.0-blue?style=for-the-badge&logo=google" alt="Google ADK Version">
  <img src="https://img.shields.io/badge/Gemini-2.5%20Pro%20%7C%20Flash-orange?style=for-the-badge&logo=google-gemini" alt="Gemini Models">
  <img src="https://img.shields.io/badge/Python-3.10%2B-green?style=for-the-badge&logo=python" alt="Python Version">
</p>

---

This repo is built around a playful animal-themed AI agent safari. It is designed to support multiple agents, starting with the Product Manager agent:

- **Product Octopus** — the Product Manager mascot for discovery, planning, prototyping, launch, and growth.
- More animal agents and mascots will be added later to expand the safari.

## 🌈 What is included

- `pyproject.toml` — Python packaging for the whole safari.
- `adk` — the core ADK orchestration package.
- `agents` — animal mascot agent definitions, each living in its own folder.
- `agents/product_manager/README.md` — agent-specific documentation for Product Octopus.
- `tools` — built-from-scratch tools for each product workflow.
- `skills` — skill definitions that shape agent decisions.
- `workflows` — seven vibrant product workflows from discovery to growth.


## 🛠️ Getting started

1. Install dependencies:

```bash
python3 -m pip install -e .
```

2. Run the demo agent:

```bash
python main.py
```

3. Or run via package entry point after install:

```bash
python -m main
```

## 🗣️ Conversational mode

When you run the app, AgentSafari will ask:

- which workflow you want to follow
- what you want to do
- why you want to do it

The system then uses your workflow choice and your goal/reason to automatically select the best agent or agent set. If multiple agents are equally suitable, it will ask you to choose.

This creates an interactive conversation that builds the prompt for the ADK engine.

## 🎨 Why the animal theme?

The animal mascots make the repo feel:

- playful
- memorable
- easy to expand
- inspiring as a product simulation game

Add more animal agents and workflows later, but for now, Product Octopus is leading the safari.

