# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

A speaker corrects which rehearsal they mean from Thursday to Friday. Several turns later they ask, “Can I move it?” If the assistant loses the correction, it may look up Thursday. Even when it identifies Friday, it can still give the wrong time by reusing an old booking result.

Learners start with the speaker assistant from the agent courses. They shorten bulky tool results, summarize the details of a long rescheduling request, save the selected rehearsal ID, and refresh booking and policy facts when answering a follow-up. They test their changes on the same conversations and measure whether answers improve within a token limit.

## Learning objectives

- Read a saved model request and find why the assistant looked up the wrong rehearsal
- Shorten booking and handbook tool results to fit a token limit while keeping the facts and citation IDs the answer needs
- Summarize an earlier rescheduling discussion so the assistant keeps the speaker's reason and open request
- Save the selected rehearsal ID for the current conversation and update it when the speaker makes a correction
- Fetch the current booking and handbook policy when earlier tool results may be stale
- Replay the same cases and check the booking lookup, answer, citation, and total input tokens

## Why here

Courses 1–4 supply the chat history, handbook index, and tool calls. Learners can now change which details reach the model and see the effect on a working assistant before adding multiple agents.

## Transformation

From “I can answer a question about a rehearsal” to “I can keep the assistant accurate across a long conversation and check what each change costs in input tokens.”

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Recorded model requests and tool calls, token counting, field selection, passage selection with citation IDs, structured summaries, Pydantic session records, and fresh tool lookups.

### How it's used in the exercises

Supply the working assistant, a booking fixture with Thursday and Friday rehearsals, the course 2 handbook index with stable section IDs, and a long conversation in which the speaker corrects the day. Include a large booking response, a long handbook section with a relevant exception, and a case where Friday's booking changes between turns. Supply the existing chat history and tool loop. Learners inspect a failure, change what the assistant sends to the model, and compare the starter and revised assistants on the same cases.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the agent courses. Use the same model for all live runs. Provide a token counter and recorded tool calls, responses, and token counts for grading. Session state uses an in-memory store supplied with the exercise.

### Source material

- [RAG](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook and citation IDs. [Agent Basics](03-done-agent-basics.md) and [Building Agents](04-done-agent-frameworks-and-tools.md) supply the tool loop, booking lookup, and speaker assistant.
- [DeepLearning.AI and Chroma’s Context Engineering overview](https://www.youtube.com/watch?v=CUjHZlvQufk) motivates diagnosing failures from traces and pruning bulky inputs.
- [LangChain Academy’s summarization notebook](https://github.com/langchain-ai/langchain-academy/blob/main/module-2/chatbot-summarization.ipynb) demonstrates summarizing older messages while keeping a running summary.
- [Google’s long-running agents lab](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#3) shows how a ticket agent keeps exact facts in session state while summarizing turns. The [stale-data exercise](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#5) informs the booking refresh.
- Edureka’s [Memory Systems and Knowledge Essentials module](https://www.coursera.org/learn/develop-intelligent-ai-agents-openai#modules) lists a comparison of raw and summarized memory. The final exercise adapts that comparison to booking and citation checks.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Tracing a Wrong Booking Lookup | Course 3 tool loop and recorded requests |
| 6.2 | Trimming Tool Results | DeepLearning.AI and Chroma pruning approach, adapted to course 2 handbook citations |
| 6.3 | Summarizing a Long Rescheduling Request | LangChain Academy running-summary notebook |
| 6.4 | Saving the Rehearsal ID | Google session state lab, adapted to course 4 bookings |
| 6.5 | Refreshing Booking and Policy Results | Google stale-data exercise and course 2 handbook search |
| 6.6 | Testing Answers and Token Use | Edureka’s memory comparison and the speaker assistant cases |

## Detailed lesson outline

### 6.1 Tracing a Wrong Booking Lookup

Run the starter assistant on “Can I move it?” after a long rehearsal conversation. Open the saved model request immediately before the booking lookup. Compare it with the original conversation and inspect the rehearsal ID passed to the booking tool. Trace a second run where the lookup targets Friday but the answer quotes an older booking time.

**Check.** Point to the missing Friday correction in the first run and the stale tool result in the second. Identify the first step where each run goes wrong.

### 6.2 Trimming Tool Results

Given the booking result and the handbook section returned for “how to move a rehearsal booking,” write a function that sends a smaller version to the model. Keep the booking ID and time. Use the supplied paragraph scorer to pick the most relevant passages within the retrieved section. Keep conditions and exceptions with the rule they apply to, and carry the original section ID. Use the supplied token counter to fit the result within the limit.

**Check.** Show the input token count before and after trimming. Verify that the assistant can still explain the deadline and exception and cite the correct section.

### 6.3 Summarizing a Long Rescheduling Request

Use a supplied response schema to summarize the first excerpt from the rescheduling discussion. Capture the speaker’s reason, their preferred time, the Friday correction, and whether the change is still pending. Update the summary using a second excerpt and pass it to the assistant for the follow-up.

**Check.** Replay a follow-up whose answer depends on the earlier reason or preferred time. Verify that the summary carries those details and represents the change as pending.

### 6.4 Saving the Rehearsal ID

Add a small in-memory record keyed by conversation ID. When the speaker corrects Thursday to Friday, match Friday to the booking fixture and save its exact rehearsal ID. Update the record when the speaker makes another clear correction. Use the saved ID to look up the rehearsal when the speaker later says “it.”

**Check.** Confirm that the lookup uses Friday’s ID after the correction falls outside the recent messages. Start a new conversation and check that an unclear reference leads to a clarifying question.

### 6.5 Refreshing Booking and Policy Results

Change the Friday booking time in the fixture between two turns. Add a rule that fetches a current booking whenever the speaker asks about moving a rehearsal. Look it up by the saved rehearsal ID. Search the course 2 handbook index for “how to move a rehearsal booking,” then replace the previous booking and policy results in the model’s input with the fresh ones.

**Check.** Inspect the tool call and answer. Confirm that the assistant gives the updated time, cites the handbook section returned by the search, and describes the requested move as pending.

### 6.6 Testing Answers and Token Use

Run the starter assistant and the revised assistant on the same cases with the same model and starting fixtures. Include a correction outside the recent messages, a booking that changes between turns, and a request that needs clarification. Rerun one case with a single change disabled to see which technique affected the outcome.

**Check.** Record the lookup target, whether the answer or clarification was correct, whether the policy citation was supported where applicable, and total input tokens including any calls used to summarize. Choose the changes to keep based on the observed failures and the token limit.
