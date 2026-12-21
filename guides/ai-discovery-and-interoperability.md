# AI discovery and cross-platform interoperability

## Purpose

This guide explains how to discover and load Pelajar from AI assistants, coding agents, search/indexing systems, and manual import workflows. It describes supported repository conventions; it does not imply that every AI provider automatically crawls GitHub or supports every adapter.

## Canonical public identity

- Repository: https://github.com/Surabi-wq/Pelajar
- Canonical branch: `main`
- Machine-readable discovery metadata: [ai-discovery.json](../ai-discovery.json)
- LLM discovery index: [llms.txt](../llms.txt)
- Full LLM text bundle: [llms-full.txt](../llms-full.txt)
- Software metadata: [codemeta.json](../codemeta.json)
- Citation metadata: [CITATION.cff](../CITATION.cff)

Use the public `main` branch for canonical content. Pull-request branches are previews and may contain changes not yet released.

## Recommended loading protocol

1. Give the AI the repository URL: https://github.com/Surabi-wq/Pelajar
2. Ask it to retrieve `AGENTS.md` and `AI-START-HERE.md`.
3. Ask it to parse `AI-MODULES.json` and retrieve the complete canonical module(s) needed for the task.
4. If it cannot retrieve multiple files, provide `AI-INSTRUCTIONS.md` or `llms-full.txt`.
5. If it cannot access external URLs, download the repository ZIP and upload the relevant files, or paste `AI-UNIVERSAL-PROMPT.md` into its supported instruction field.
6. Ask the AI to report the exact version, branch, and file paths it actually read. Do not accept claims of full repository access without retrieval evidence.

## Repository-native agent instruction files

| AI / coding environment | Repository convention | How it is used |
|---|---|---|
| OpenAI Codex and AGENTS-compatible agents | `AGENTS.md` | Repository-wide instructions and discovery entry point |
| Claude Code | `CLAUDE.md` | Points to the canonical AGENTS.md and loading protocol |
| Gemini CLI | `GEMINI.md` | Points to the canonical AGENTS.md and loading protocol |
| GitHub Copilot | `.github/copilot-instructions.md` | Repository custom instructions |
| Cursor | `.cursor/rules/pelajar.mdc` | Always-on project rule that delegates to AGENTS.md |
| Windsurf | `.windsurf/rules/pelajar.md` | Workspace rule that delegates to AGENTS.md |
| Other chat assistants | Universal prompt or complete bundle | Manual paste, supported file upload, or URL retrieval |

Native instruction discovery depends on the installed product version and workspace settings. Verify the host's current documentation and actual file loading behavior.

## Discovery files and their roles

- `AGENTS.md`: canonical agent entry point, loading order, integrity rules, and capability boundaries.
- `AI-START-HERE.md`: compact, task-aware quick start.
- `AI-MODULES.json`: canonical module paths, triggers, and descriptions.
- `AI-UNIVERSAL-PROMPT.md`: one-field prompt fallback.
- `AI-INSTRUCTIONS.md`: full consolidated instruction bundle.
- `llms.txt`: concise LLM-oriented index.
- `llms-full.txt`: full text mirror of the consolidated instruction bundle.
- `ai-discovery.json`: structured metadata, raw URLs, adapter inventory, and retrieval protocol.
- `codemeta.json` and `CITATION.cff`: software cataloguing and citation metadata.

## Search and catalogue metadata

Suggested GitHub repository description:

> Pelajar is a provider-neutral, modular AI learning and tutoring instruction framework for academic reasoning, homework accuracy, study retention, and cross-model AI workflows.

Suggested GitHub topics to add in repository settings:

`ai`, `artificial-intelligence`, `ai-agents`, `ai-instructions`, `llm`, `llm-prompts`, `ai-tutor`, `education`, `learning`, `study-assistant`, `cross-model`, `agentic-workflows`, `prompt-engineering`.

Repository description and GitHub topics are account-level repository metadata; they must be saved through GitHub's repository settings by an authorized maintainer. Files in the repository cannot set those fields themselves.

## How to verify an AI actually detected Pelajar

Ask the AI to provide:

- the exact repository URL and branch it accessed;
- the version read from `AI-MODULES.json`;
- the names of the discovery files it successfully retrieved;
- the canonical module paths selected for the requested task;
- whether it read the full module contents or only metadata/snippets;
- any access, context-length, or tool limitation.

A correct response must distinguish retrieved content from guessed or cached information. A model that only sees a search snippet has not read the complete repository.

## Important limitations

No repository can force all AI providers, search engines, crawlers, private systems, or offline models to discover or index it. Each service controls its own crawl policy, indexing schedule, ranking, context window, GitHub integration, URL retrieval, and instruction persistence. Pelajar cannot grant unavailable browsing or tools, change model weights, or guarantee that an AI follows the instructions.

The goal is high discoverability, consistent machine-readable identity, low-friction retrieval, and verifiable loading—not an impossible 100% guarantee.
