# AI-Use Log & Lab 8 Homework

## H1 — Prove It, or Replace It
- **Function tested:** `parse_credits()` in `src/assistant_core/tools.py`
- **Tests added:** `tests/test_h1_ai_function.py` (5 edge cases: empty input, zero, very large values, Vietnamese text, wrong type `None`).
- **Result:** All 5 tests passed; `parse_credits` safely raises `InvalidRequest` on empty input, parses Vietnamese text containing digits, and fails fast on invalid types.

## H2 — OWASP Top 10 for LLM Applications (Prompt Injection)
An attack I had not thought of is **indirect prompt injection**, where malicious instructions are hidden inside an external document or retrieved knowledge-base chunk rather than typed directly by the user. In our assistant, the **"answer only from sources" prompt**, the **grounding check** (which rejects unretrieved/invented citations), and **deterministic code-only fee calculation** help stop injected instructions from producing fabricated answers or fake amounts.
