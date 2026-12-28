# Week 8 · AI agent from scratch

This project pairs a FastAPI server with a React chat page. Gemini selects tools in a bounded loop, receives their results, and streams its answer. The browser sends conversation history with later messages. The server clears older tool results and summarizes older chat messages when their estimated size crosses the context budget.

## Run locally

Use Python 3.14 or newer, [uv](https://docs.astral.sh/uv/), and Node.js 22.12 or newer. From the repository root, copy `.env.example` to `.env` and set `GEMINI_API_KEY`. Set `FIRECRAWL_API_KEY` to enable live web tools. `LMNR_PROJECT_API_KEY` is optional and enables Laminar tracing and eval reporting.

```bash
cd my-agent
uv sync --locked
npm ci
npm run dev
```

Open [localhost:5173](http://localhost:5173). Workspace tools operate on the sample files in [workspace/](workspace/). The chat shows the tool name and proposed arguments before a write, append, or delete. An unanswered request expires after five minutes. Approval state is held in memory for this local demo.

## Try the agent

| Prompt | What to observe |
| --- | --- |
| “What’s on my to-do list?” | The agent explores the workspace, reads the list, and streams the answer. |
| “My name is Sana.” Then ask “What’s my name?” | The next message uses earlier chat history. Refreshing resets it. |
| “Open https://www.python.org/downloads/ and summarize what the page offers.” | The agent uses the supplied address and cites it. This needs a Firecrawl key. |
| “Create `notes/demo.txt` with the text `Hello`.” | Deny the request to leave the workspace untouched, or allow it to create the demo file. |

## Verify

```bash
uv run pytest
npm run build
npm run eval
```

Unit tests use temporary workspaces and fake web responses. Evals call Gemini with tool definitions or mocked tool results. The single-turn suites grade tool selection, and the multi-turn suite checks tool order, restraint, and final answers.
