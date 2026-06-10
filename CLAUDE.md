# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **World Cup 2026 betting pool simulator** (Bolão Copa do Mundo 2026) — a web application where users fill out predictions for the tournament bracket, including group stage results, third-place qualifiers, and the knockout phase.

This project is part of a larger initiative called **Projeto Bolao Jornada**.

## Current State

The project is in the **planning/conceptual phase**. No source code has been written yet. The repository contains:

- `.llm/prd.md` — product requirements document (currently empty, to be filled in)
- `pictures/tela_de_captura.pdf` — reference design: Globo's Copa do Mundo 2026 simulator, showing the intended UX with 12 groups (A–L), group-stage pickers, third-place qualifier selection, and a knockout bracket

## Intended Features (from reference design)

- Group stage: 12 groups (A–L), user selects 1st and 2nd place per group
- Third-place selection: user picks 8 teams that advance from third place
- Knockout bracket (mata-mata): interactive elimination bracket through to the final
