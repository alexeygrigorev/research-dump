# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners decide what information a speaker assistant needs for the current turn as its conversation grows. They diagnose missing handbook evidence and lost corrections, then compare full history, a recent-message window, and a window with a structured summary.

A speaker says, “I meant the Friday rehearsal,” then ten turns later asks, “Can I move it?” Full history carries the correction along with superseded details and uses more tokens. A short window can drop the correction altogether. The assistant needs the intended session to look up the current booking and find the policy in the course 2 handbook index. It can then answer with the relevant section ID and leave the requested change open until it is confirmed.

## Learning objectives

- Open a saved model request and find the instructions, earlier messages, and tool results it received
- Find whether a wrong answer started with the wrong handbook section or a missing chat message
- Write instructions that tell the assistant to use the latest correction for the rehearsal day, the booking tool for its status, and the handbook for policy
- Write code that keeps recent messages within a token limit and keeps each tool call together with its result
- Save older corrections and open requests in a summary the assistant can use on the next turn
- Test full chat history, recent messages alone, and recent messages with a summary. Compare correct answers, correct citations, and input tokens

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
| 6.1 | What the Model Receives | Course 3 tool loop and recorded requests |
| 6.2 | Wrong Search Results and Missing Messages | Course 2 handbook and citation checks |
| 6.3 | Instructions for Using Chat, Bookings, and Policy | DataCamp V2 context exercise |
| 6.4 | Keeping Recent Chat Messages | DataCamp V2 context exercise |
| 6.5 | Keeping Corrections in a Chat Summary | DataCamp V2 context exercise |
| 6.6 | Testing Three Ways to Send Chat History | Course 2 retrieval baseline and recorded conversations |

## Detailed lesson outline

### 6.1 What the Model Receives

Open the saved data sent to the model when the speaker asks, “Can I move it?” Find the Friday correction in the chat messages and the booking and policy in the tool results. Find the instructions in the same request and record how many input tokens it used.

**Check.** Locate the earlier turn that identifies Friday, the tool result for the current booking, and the handbook section that supports the rescheduling answer.

### 6.2 Wrong Search Results and Missing Messages

Find the cause of two wrong answers. Rerun a handbook search to see why a question about final slides got the draft-slides section. Then open the data sent to the model before a booking lookup to see why it chose the wrong rehearsal after the Friday correction was left out.

**Check.** Identify where each run first goes wrong. Show the retrieved section ID in the first case and the missing correction and resulting lookup in the second.

### 6.3 Instructions for Using Chat, Bookings, and Policy

Write instructions that tell the assistant where to get each fact. Use the speaker's latest correction for which rehearsal they mean, the booking tool for what is currently booked, and the handbook for how to reschedule. Run the same question with the Friday correction present and then with the rehearsal day unclear.

**Check.** Verify that the grounded answer addresses Friday and cites the rescheduling section. When the session is unclear, check that the assistant asks which rehearsal the speaker means.

### 6.4 Keeping Recent Chat Messages

Write Python code that keeps as many of the newest chat messages as the token limit allows. Always keep the system instructions and the latest request. Keep each tool call together with its result. Run the code on the rehearsal chat and see which older messages it leaves out.

**Check.** Fit the request within budget, verify that retained tool calls still have their results, and show whether the Friday correction survived.

### 6.5 Keeping Corrections in a Chat Summary

Make a summary of the older messages with fields for the rehearsal the speaker means, the change they want, and any source IDs still needed. Send the summary with the recent messages so the assistant can use the earlier Friday correction when it calls the booking and handbook tools.

**Check.** Verify that the summary preserves Friday as the intended session and the change as unresolved. Confirm that the booking lookup targets Friday and that the answer cites the retrieved policy.

### 6.6 Testing Three Ways to Send Chat History

Run the same conversations three times with the same model, tools, and handbook. Send all chat messages, then only recent messages, then recent messages with a summary of the older ones. Count correct answers, correct citations, and input tokens, including any calls used to build the summary. Check which versions send the booking lookup to the Friday rehearsal.

**Check.** Choose a strategy for the supplied budget and explain the choice using one observed quality difference and the measured token counts.
