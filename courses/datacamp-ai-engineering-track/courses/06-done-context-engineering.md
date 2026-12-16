# 6. Context Engineering for AI Applications - DONE

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

A speaker asks, “The organizer canceled my rehearsal. Can I reschedule today?” The booking tool and handbook search return 10,000 tokens of material. This request has room for 2,000 tokens of evidence. The assistant needs the cancellation record, the usual deadline, and the handbook exception that allows a same-day request when the organizer cancels.

Learners set a token budget, choose handbook excerpts that answer the question, trim structured tool results, summarize long results, and store full results outside the model request for on-demand lookup. They finish by answering one rescheduling question within the budget and checking the answer against the handbook.

## Learning objectives

- Count the tokens in a model request and reserve room for the answer
- Select handbook excerpts that cover the rule and its exception within a token budget
- Shorten a booking tool result while retaining the facts the answer needs
- Summarize policy text while preserving exact deadlines, conditions, and citation IDs
- Store a large tool result outside the model request and fetch one section when needed
- Answer a rescheduling question with a request that fits the budget and cite the policy that supports the answer

## Why here

[Working with LLM APIs](01-done-working-with-llm-apis.md) supplies token counts and structured outputs. [RAG](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook and citations. [Agent Basics](03-done-agent-basics.md) supplies the tool loop, and [Building Agents](04-done-agent-frameworks-and-tools.md) supplies the booking tool. Learners can now decide what to include when those tools return more material than the request can hold.

## Transformation

From “I send the full tool results to the model” to “I can fit the evidence the model needs into a known budget and check that its answer is supported.”

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Token counting and output reserves, passage and field selection, structured summaries with source IDs, external result storage, and a typed section lookup tool.

### How it's used in the exercises

Start with the existing speaker assistant and course 2 handbook index. Supply a fixture with 10,000 tokens of booking and policy results, stable source IDs, and a 2,000-token allowance for evidence. Include duplicate handbook excerpts, a general rescheduling deadline, an organizer-cancellation exception, and a booking result with extra fields. Use a simple local store for full results. In the final exercise, learners assemble the request for one rescheduling question and check its token count, answer, and source.

### Model / release

Python 3.13. Reuse the model wrapper, course 2 handbook index, and Pydantic dependency from the earlier courses. Supply a token counter and recorded tool and model responses for the exercise checks. Use DataCamp-funded model access for live calls. The offloading exercise uses a local store and the existing Python tool loop.

### Source material

- [RAG](02-done-build-a-rag-assistant-from-documents.md) supplies the handbook, search results, and citation IDs. [Agent Basics](03-done-agent-basics.md) and [Building Agents](04-done-agent-frameworks-and-tools.md) supply the tool loop and booking tool.
- [Providia’s context engineering syllabus](https://providia.app/learn/context-engineering) supplies examples of allocating a request budget and deciding what to include.
- [DeepLearning.AI and Chroma’s Context Engineering overview](https://www.youtube.com/watch?v=CUjHZlvQufk) covers pruning, compression, and keeping large results outside the model input.
- [Google’s context lifetime and compaction lab](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#3) shows how a ticket agent stores a full seat map separately from the input it sends to the model.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Context Windows and Token Budgets | Course 1 token counts and Providia context budgeting |
| 6.2 | Relevant Context Selection Under a Token Budget | Course 2 handbook retrieval and Providia context selection |
| 6.3 | Trimming Tool Results | Course 4 booking tool and DeepLearning.AI and Chroma pruning approach |
| 6.4 | Summarizing Long Results | Course 1 structured output and DeepLearning.AI and Chroma compression approach |
| 6.5 | Context Offloading to External Memory | Course 3 tool call loop and Google context lifetime lab |
| 6.6 | Answering Under a Token Budget | Course 2 cited answers and the techniques from lessons 6.1–6.5 |

## Detailed lesson outline

### 6.1 Context Windows and Token Budgets

Count the instructions, question, tool descriptions, and evidence in a supplied model request. Reserve 500 tokens for the answer and 1,000 for the instructions, question, and tools in a 3,500-token exercise budget. Use the remaining 2,000 tokens for evidence. With the supplied results in their original order, check which complete handbook sections fit.

**Check.** Calculate the 2,000-token evidence allowance. Identify the general deadline in the first results and show that the organizer-cancellation exception falls beyond the cutoff.

### 6.2 Relevant Context Selection Under a Token Budget

Start with the candidates from the course 2 handbook index for “Can I reschedule today after the organizer canceled my rehearsal?” The results include several copies of the deadline and a separate exception. Use the provided section headings and source IDs to remove duplicates, select the general rule and the related exception as a pair, and keep both source IDs.

**Check.** Show the excerpts the model will receive and their token count. The selection must fit the evidence allowance and support the answer that the speaker can request a same-day change.

### 6.3 Trimming Tool Results

The booking tool returns a canceled slot with the organizer named as the party that canceled it. It also returns room capacity, venue notes, and calendar metadata. Write a Python function that returns the booking reference, scheduled time, status, and who canceled it.

**Check.** Compare the token counts of the original and shorter results. Verify that the shorter result still shows that the organizer canceled the booking.

### 6.4 Summarizing Long Results

Use a Pydantic schema to summarize a set of long handbook excerpts into the usual deadline, the organizer-cancellation exception, and where the speaker should send a change request. Keep the original section ID beside each fact.

**Check.** Compare the summary with the original excerpts. Confirm that it gives the exact deadline, specifies who must cancel for the exception to apply, and cites the supporting sections.

### 6.5 Context Offloading to External Memory

Store the full booking report in a local dictionary under a report ID. Return the ID and a short list of sections to the model. Add a typed tool to the existing agent loop that reads one named section from a stored report. Ask who canceled the rehearsal so the model requests the cancellation section.

**Check.** Inspect the tool call and the next model request. The model receives the cancellation section and its source reference, and the complete report remains in the store.

### 6.6 Answering Under a Token Budget

Use the supplied assistant and the earlier lesson functions to answer one case. A speaker asks to reschedule today after the organizer canceled their slot. Start with the oversized booking and handbook results. Choose a compact booking result and the rule and exception from the handbook. Fetch the cancellation entry if the booking result is stored externally. Use the token counter before sending the assembled request.

**Check.** The evidence fits within 2,000 tokens. The answer says the speaker can request a same-day change after the organizer cancels and cites the exception from the handbook.
