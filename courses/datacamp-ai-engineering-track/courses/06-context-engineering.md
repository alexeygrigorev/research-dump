# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners inspect the inputs a speaker assistant receives on each turn. They diagnose wrong deadlines and lost follow-up details, then use a prompt, history window, and compact summary to keep the assistant accurate within a token budget.

## Learning objectives

- Inspect instructions, conversation turns, tool results, and retrieved passages in a recorded model request
- Identify missing evidence, outdated facts, and conflicting instructions in failed runs
- Preserve instructions, recent turns, and source references when trimming history
- Summarize older turns while preserving user corrections and unresolved requests
- Compare context strategies on the same conversations using answer accuracy, citation accuracy, and input tokens

## Why here

Learners have a working retrieval baseline and an agent with connected tools. They can now diagnose what reached the model before comparing multiple agents.

## Transformation

From "I rewrite the prompt when an answer goes wrong" to "I can locate the missing or stale context and measure whether the fix works."

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

System messages, request and tool-event inspection, input token counts, message trimming, structured conversation summaries, stable citation IDs, and retrieval with the index from course 2.

### How it's used in the exercises

Supply the speaker assistant and recorded conversations with known answers. One case retrieves the draft-slide deadline when asked about final slides. Another loses a speaker's correction as the conversation grows. Learners diagnose each case, then implement a context builder that keeps current instructions, recent turns, and the relevant handbook sections. They compare full conversation history, a bounded window, and a window with a summary on the same cases.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the agent courses. Supply recorded model responses and token counts for grading. Use one available model for the live comparison.

### Source material

- DataCamp's V2 outline proposes context diagnosis, trimming, and summaries.
- [Course 2](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook, queries, and stable source IDs.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Reading a Model Request | Course 3 tool loop and recorded requests |
| 6.2 | Finding the Cause of a Wrong Answer | Course 2 handbook and citation checks |
| 6.3 | Writing Instructions for the Assistant | DataCamp V2 context exercise |
| 6.4 | Trimming Conversation History | DataCamp V2 context exercise |
| 6.5 | Summarizing Earlier Turns | DataCamp V2 context exercise |
| 6.6 | Comparing Context Strategies | Course 2 retrieval baseline and recorded conversations |

## Detailed lesson outline

### 6.1 Reading a Model Request

Open a recorded follow-up about a speaker's rehearsal. Identify the system instructions, latest user turn, earlier turns, and tool results. Record the input token count for each supplied run.

**Check.** Locate the exact tool result containing the rehearsal time and the user turn that changed which session the assistant should look up.

### 6.2 Finding the Cause of a Wrong Answer

Compare two wrong deadline answers with their recorded requests. The first request contains only the draft-slide section. The second contains the final-slide section and an outdated fact from conversation history. Rerun the handbook search and inspect the source IDs returned for each query.

**Check.** Identify the first step to fix in each case and cite the input that supports the diagnosis.

### 6.3 Writing Instructions for the Assistant

Update the instructions so the assistant uses the current handbook as evidence for policy claims, cites its source, and asks for clarification when the speaker or deliverable is ambiguous. Run the same prompt with relevant and missing evidence.

**Check.** Verify that the grounded answer cites the final-slide section and that the second response leaves an unsupported deadline open.

### 6.4 Trimming Conversation History

Implement a message window under a supplied token budget. Retain the system instructions and latest request, and keep tool calls paired with their results. Inspect what gets removed before sending the shorter request.

**Check.** Fit a recorded conversation within budget and verify that the latest request and its relevant tool evidence are present.

### 6.5 Summarizing Earlier Turns

Replace older turns with a structured summary containing the speaker's latest correction, open questions, and references that still matter. Give the assistant a follow-up that depends on a correction made before the window begins.

**Check.** Verify that the summary preserves the corrected session and distinguishes an unresolved deadline from a confirmed one.

### 6.6 Comparing Context Strategies

Run full history, the trimmed window, and the window with a summary on the same recorded conversations. Compare input tokens, correct answers, and supported citations. Inspect one failure that changes between variants.

**Check.** Choose a strategy for the supplied budget and explain the choice using one observed quality difference and the measured token counts.
