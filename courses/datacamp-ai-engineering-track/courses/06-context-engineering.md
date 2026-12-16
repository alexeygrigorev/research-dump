# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners decide what information a speaker assistant needs for the current turn as its conversation grows. They diagnose missing handbook evidence and lost corrections, then compare full history, a recent-message window, and a window with a structured summary.

A speaker says, “I meant the Friday rehearsal,” then ten turns later asks, “Can I move it?” Full history carries the correction along with superseded details and uses more tokens. A short window can drop the correction altogether. The assistant needs the intended session to look up the current booking and find the policy in the course 2 handbook index. It can then answer with the relevant section ID and leave the requested change open until it is confirmed.

## Learning objectives

- Inspect instructions, conversation turns, tool results, and retrieved passages in a recorded model request
- Diagnose missing handbook evidence and lost or stale conversation details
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

Use the Friday rehearsal conversation throughout the course. Supply the speaker assistant, a booking fixture, the course 2 handbook index, and recorded requests. Include a second case where a final-slides question retrieves the draft-slides section, so learners can diagnose a retrieval error alongside a lost correction. Learners build the context for each turn and compare full history, a bounded window, and a window with a structured summary on the same cases.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the agent courses. Supply recorded model responses and token counts for grading. Use one available model for the live comparison.

### Source material

- DataCamp's V2 outline proposes context diagnosis, trimming, and summaries.
- [Course 2](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook, queries, and stable source IDs.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Inspecting Model Inputs | Course 3 tool loop and recorded requests |
| 6.2 | Debugging Retrieval and Chat History | Course 2 handbook and citation checks |
| 6.3 | Prompting for Grounded Answers | DataCamp V2 context exercise |
| 6.4 | Token Budgets and History Windows | DataCamp V2 context exercise |
| 6.5 | Preserving Corrections in Summaries | DataCamp V2 context exercise |
| 6.6 | Measuring Accuracy and Token Use | Course 2 retrieval baseline and recorded conversations |

## Detailed lesson outline

### 6.1 Inspecting Model Inputs

Open the recorded request for “Can I move it?” Identify the instructions, earlier Friday correction, latest user turn, and tool results. Record the input token count for the full-history run.

**Check.** Locate the earlier turn that identifies Friday, the tool result for the current booking, and the handbook section that supports the rescheduling answer.

### 6.2 Debugging Retrieval and Chat History

Compare two failed runs. In the first, the final-slides question sends only the draft-slides section to the model. In the second, the history window drops the Friday correction, so the assistant looks up the wrong rehearsal. Rerun the first handbook query and inspect the second run's retained history and booking tool arguments.

**Check.** Identify where each run first goes wrong. Show the retrieved section ID in the first case and the missing correction and resulting lookup in the second.

### 6.3 Prompting for Grounded Answers

Update the instructions so the assistant uses the speaker's latest correction to identify the session, the current booking result for its status, and the handbook for rescheduling policy. Ask for clarification when the session is ambiguous. Run the same follow-up with the relevant evidence and with the intended session missing.

**Check.** Verify that the grounded answer addresses Friday and cites the rescheduling section. When the session is unclear, check that the assistant asks which rehearsal the speaker means.

### 6.4 Token Budgets and History Windows

Implement a message window under a supplied token budget. Retain the system instructions and latest request, and keep tool calls paired with their results. Apply it to the Friday conversation and inspect which turns the window removes before the booking lookup.

**Check.** Fit the request within budget, verify that retained tool calls still have their results, and show whether the Friday correction survived.

### 6.5 Preserving Corrections in Summaries

Replace older turns with a structured summary containing the intended session, the requested change, and any source IDs still needed. Use it with the recent-message window to handle “Can I move it?” Fetch the current booking and policy through the existing tools.

**Check.** Verify that the summary preserves Friday as the intended session and the change as unresolved. Confirm that the booking lookup targets Friday and that the answer cites the retrieved policy.

### 6.6 Measuring Accuracy and Token Use

Run full history, the trimmed window, and the window with a summary on the same conversations. Keep the model, tools, and handbook index fixed. Compare answer accuracy, citation accuracy, and input tokens, including any calls used to build the summary. Inspect where one variant carries the Friday correction through to the booking lookup and another loses it.

**Check.** Choose a strategy for the supplied budget and explain the choice using one observed quality difference and the measured token counts.
