# Apple Foundation Models Skill

A Swift development workflow for **Codex** and **Claude Code**. Build an on-device feature for iOS, macOS or another supported Apple platform, then check what it can access, how often it gets the right answer and what it costs to run.

Built by [Phong Ngo](https://github.com/phongngo511). Free to use, modify and distribute under the [MIT license](LICENSE).

[App workflow](skills/apple-foundation-models/references/workflow.md) · [20-topic map](skills/apple-foundation-models/references/coverage.md) · [22 WWDC sessions](skills/apple-foundation-models/references/wwdc.md) · [Apple API index](skills/apple-foundation-models/references/apple-index.md) · [9 Swift examples](skills/apple-foundation-models/examples)

## Start with one feature

After [installation](#install), open your app project, select the skill and give it a task like this one.

> Add a local-only reader that answers a question from the current document. Show the quoted passage. Keep keyword search available if the model is unavailable. Test a workspace switch during generation and show me how to measure answer quality and time to first result.

The [skill](skills/apple-foundation-models/SKILL.md) guides the coding agent through six steps. For a focused bug, code review or performance investigation, it starts at the relevant step.

| Step | What you should get |
| --- | --- |
| 1. Inspect the app | Supported targets, allowed data, model route and a clear user outcome |
| 2. Set a baseline | Existing behavior, synthetic fixtures, expected fallback and failure cases |
| 3. Implement | A working path from authorized input through a Swift session to a validated result |
| 4. Test boundaries | Regressions for stale output, injected instructions and access changes |
| 5. Measure | A scorecard and a profiling plan, with actual results where a device is available |
| 6. Deliver | Changed files, checks, remaining risks and a way to roll back |

## Install

Choose one installation method per client. Both plugins load the same `apple-foundation-models` skill. It bundles the workflow, guides, Swift examples and an optional offline Python script. It adds no runtime dependency to your app and runs no hooks.

### Codex

With a Codex CLI that supports plugin marketplaces, run in your terminal.

```sh
codex plugin marketplace add phongngo511/apple-foundation-models-skill
codex plugin add apple-foundation-models@phongngo511-skills
```

In a new session, type `$apple-foundation-models` or find the skill in `/skills`.

### Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add phongngo511/apple-foundation-models-skill
/plugin install apple-foundation-models@phongngo511-skills
```

Open a new session and select the skill in the slash menu. The plugin-qualified name is `/apple-foundation-models:apple-foundation-models`.

<details>
<summary>Install the standalone skill or use a specific Git revision</summary>

Clone the repo and review the files. To pin a version, check out a reviewed commit before copying. Run the block for your client from the repository root. The commands below stop if a destination already exists.

```sh
git clone https://github.com/phongngo511/apple-foundation-models-skill.git
cd apple-foundation-models-skill
```

For Codex, use the personal skills directory.

```sh
dest="$HOME/.agents/skills/apple-foundation-models"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp -R skills/apple-foundation-models/. "$dest/"
```

For Claude Code, use the personal skills directory. Invoke it as `/apple-foundation-models`.

```sh
dest="$HOME/.claude/skills/apple-foundation-models"
mkdir -p "$(dirname "$dest")" && mkdir "$dest" && cp -R skills/apple-foundation-models/. "$dest/"
```

For a project-only install, put the complete skill directory under that project's `.agents/skills/` or `.claude/skills/`. A copied skill stays on that revision until you update the copy. Restart your client if discovery is stale.

[Codex skills](https://developers.openai.com/codex/skills/) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Claude marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
</details>

## Find the right guide

| I want to… | Read |
| --- | --- |
| Integrate an on-device LLM | [SystemLanguageModel, device availability and OS versions](skills/apple-foundation-models/references/platform.md) · [SwiftUI, UIKit, AppKit and isolation](skills/apple-foundation-models/references/integration.md) |
| Manage a conversation | [LanguageModelSession, lifecycle, history and transcripts](skills/apple-foundation-models/references/sessions.md) · [Context and token budgets](skills/apple-foundation-models/references/context.md) |
| Get structured Swift output | [Prompt design, instructions, guided generation and decoding](skills/apple-foundation-models/references/generation.md) · [Localization and multilingual inputs](skills/apple-foundation-models/references/localization.md) |
| Give the model tools | [Tool calling](skills/apple-foundation-models/references/tools.md) · [DynamicInstructions, profiles and handoffs](skills/apple-foundation-models/references/profiles.md) |
| Ground answers and choose a model | [RAG, OCR, images and tagging](skills/apple-foundation-models/references/retrieval.md) · [On-device, Private Cloud Compute, MLX, Core AI and orchestration](skills/apple-foundation-models/references/orchestration.md) |
| Protect a shared workspace | [Safety, guardrails and prompt injection](skills/apple-foundation-models/references/security.md) · [Privacy, recovery and rollout](skills/apple-foundation-models/references/reliability.md) |
| Compare prompts or releases | [Probabilistic testing](skills/apple-foundation-models/references/evaluation.md) · [Metrics, score dimensions, tool trajectories and model judges](skills/apple-foundation-models/references/judging.md) |
| Debug or optimize a feature | [Instruments walkthrough](skills/apple-foundation-models/references/diagnostics.md) · [Token caching, latency, memory and energy](skills/apple-foundation-models/references/performance.md) |

The examples distinguish OS 26 features, 26.4 token counting and OS 27 APIs. Verify the specific symbol, device, language and entitlement for your target. Installing the skill adds no in-app connection to a coding assistant.

## Follow the library example

A reader asks how long they can borrow a map. The policy includes both a three-day pickup deadline and a fourteen-day loan. A generated integer can be perfectly valid Swift and still answer the wrong question.

1. [Retrieve](skills/apple-foundation-models/examples/Evidence.swift) only current, authorized passages. [Extract](skills/apple-foundation-models/examples/Extract.swift) an optional quote and ID. The [reader](skills/apple-foundation-models/examples/ReaderWorkflow.swift) checks the source and scope before presenting the passage for review.
2. For a shelf request, follow the [read-only tool](skills/apple-foundation-models/examples/CatalogueTool.swift) and the [profile switch](skills/apple-foundation-models/examples/Profiles.swift) from lookup to answer. Try cancelling a [stream](skills/apple-foundation-models/examples/Stream.swift) while changing documents.
3. Score [loan accuracy](skills/apple-foundation-models/examples/LoanEvaluation.swift), [tool use](skills/apple-foundation-models/examples/ShelfEvaluation.swift) and [clarity and meaning](skills/apple-foundation-models/examples/JudgeEvaluation.swift) separately. Add the evaluation files and their dependencies to a supported OS 27 Swift Testing target. Use a separate held-out benchmark for product decisions.

[Try eight practice cases](skills/apple-foundation-models/references/practice.md) or [inspect the API hierarchy](skills/apple-foundation-models/references/coverage.md).

## Run the checks

Run from a repository checkout. Use Python 3.9+ for the offline checks and Xcode 27 on Apple silicon for the Swift examples.

| Command | What it checks |
| --- | --- |
| `python3 -m unittest discover -s tests -v` | Packaging, links, source refresh, measurement math and invalid data |
| `sh scripts/check-swift.sh` | Swift 6 type checking for iOS and macOS 26 and 27, plus deterministic retrieval, tool and reader tests on macOS 26+ |
| `sh scripts/smoke-model.sh` | Optional real on-device extraction and lookup on an eligible macOS 27 Mac with Apple Intelligence enabled |

Try the offline analyser with the included **synthetic** measurements.

```sh
python3 skills/apple-foundation-models/scripts/measure.py skills/apple-foundation-models/examples/trials.csv
```

The warm sample has four completed trials and one failure. The completions show 75% token reuse and a median time to first token of 190 ms. These numbers demonstrate the calculations. Use the [performance lab](skills/apple-foundation-models/references/performance.md) to capture results for your app.

## Refresh the Apple index

The index was refreshed on **30 December 2026** from **76 Apple Developer pages** across [Foundation Models](https://developer.apple.com/documentation/foundationmodels) and [Evaluations](https://developer.apple.com/documentation/evaluations). The [source list](scripts/sources.txt) selects public Markdown pages. The [refresh script](scripts/refresh.py) extracts symbol names, platform availability and related documentation links. It does not mirror Apple's article text or execute downloaded code.

```sh
python3 scripts/refresh.py --check
python3 scripts/refresh.py
git diff -- skills/apple-foundation-models/references/apple-index.md
```

`--check` returns 0 for a match, 1 for a changed index and 2 on a fetch or format error. A failed refresh leaves the previous file in place. Review added or removed links, add new pages to the source list and check affected examples against the SDK. The index detects changes to linked APIs and metadata. Prose-only changes still need review. The guides are curated separately. Bump both plugin versions together when shipping a new version.
