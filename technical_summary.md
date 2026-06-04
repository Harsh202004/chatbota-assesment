# Technical Summary — Upwork API Support Bot

## Difficulties Faced

- **Chunking code snippets:** Code blocks do not split naturally at character boundaries. A 500-character chunk can cut a code example mid-line, losing context. The 50-character overlap ensures the continuation of a snippet appears in the next chunk, preventing retrieval gaps.

- **Hallucination prevention:** Ensuring the LLM strictly stays within the retrieved context required a carefully worded system prompt. A vague instruction like "only use the docs" is insufficient — the prompt explicitly defines the fallback response word for word.

- **PDF text extraction:** `pdfplumber` was chosen over PyPDF2 because it handles multi-column layouts and preserves whitespace more accurately, which matters when the source document contains API endpoint tables and code samples.

- **First-run experience:** Running ingestion as a separate script creates friction. Solved by auto-detecting the absence of the ChromaDB folder on app startup and triggering ingestion transparently via a spinner.

- **Latency visibility:** API response times on hosted LLM endpoints can vary. Wrapping the API call with `time.time()` before and after gives the developer an immediate signal on performance without any external tooling.

## How I Used LLMs During Development

Claude (Anthropic) was used as a development assistant throughout this project. It helped reason through architectural decisions such as separating ingestion from retrieval into distinct modules, and validated the system prompt design for hallucination prevention. All code was reviewed, understood, and can be explained line by line.

## 3 Reasons I Am the Best Fit for the ProAnalyst AI Team

- **I build end to end, not just components.** This project covers ingestion, embedding, retrieval, prompting, API integration, and UI — I am comfortable owning the full pipeline, not just one layer.

- **I prioritize explainability over complexity.** Every architectural decision here — separate modules, named constants in config, a clean system prompt — was made so the code is readable and maintainable by a team, not just by me.

- **I learn fast and ship clean.** As a final-year CSE student who has built AI projects like LUMEN (a dual-domain mental health and legal chatbot), I bring both academic foundation and practical delivery experience to a fast-moving AI team.