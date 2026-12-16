# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

A speaker corrects which rehearsal they mean from Thursday to Friday. Several turns later they ask, “Can I move it?” If the assistant loses the correction, it may look up Thursday. Even when it identifies Friday, it can still give the wrong time by reusing an old booking result.

Learners start with the speaker assistant from the agent courses. They write code to shorten a tool result, summarize an unfinished request, refresh facts that can change, and choose what to include when the combined input is too large. They check whether the resulting request still leads to a correct answer.

## Learning objectives

- Find the first wrong step in a saved exchange by matching the model's input to the rehearsal it looked up
- Turn a long booking result and handbook passage into a short result that still includes the booking time, policy exception, and citation
- Turn a long discussion into a summary that preserves the speaker's reason, preferred time, and pending request
- Carry Friday forward as the selected rehearsal and look up its current time before answering
- Fit a complete model request into a token budget by dropping optional information and checking that the required facts still fit
- Compare the original and revised assistants on the same calls and measure correct answers, correct citations, and input tokens

## Why here

[RAG](02-done-build-a-rag-assistant-from-documents.md) already teaches finding and citing handbook passages. [Agent Basics](03-done-agent-basics.md) supplies the conversation and tool loops, and [Building Agents](04-done-agent-frameworks-and-tools.md) supplies the booking and draft tools. Learners start with those pieces in place. The new work is shortening bulky tool results, summarizing earlier details of an unfinished request, fetching facts again when they may have changed, and fitting the combined input into a token budget.

## Transformation

From “I can answer a question about a rehearsal” to “I can keep the assistant accurate across a long conversation and check what each change costs in input tokens.”

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Recorded model requests and tool calls, field and passage selection with citation IDs, structured summaries, Pydantic session records, fresh tool lookups, and prioritizing request sections under a token budget.

### How it's used in the exercises

Supply the working assistant, the course 2 handbook index with stable section IDs, and a long conversation in which the speaker corrects the day. Extend the course 4 booking fixture with Thursday and Friday rehearsals and supply a lookup by rehearsal ID. Provide a saved wrong lookup, a long tool response with a short expected result, two excerpts for summarization, a changed booking, and an example where the combined model input exceeds the exercise budget. Learners make and check each change in the supplied assistant, then replay the same cases with the original and revised versions.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the agent courses. Use the same model for all live runs. Provide a token counter and recorded tool calls, responses, and token counts for grading. Session state uses an in-memory store supplied with the exercise.

### Source material

- [RAG](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook and citation IDs. [Agent Basics](03-done-agent-basics.md) and [Building Agents](04-done-agent-frameworks-and-tools.md) supply the tool loop, booking lookup, and speaker assistant.
- [DeepLearning.AI and Chroma’s Context Engineering overview](https://www.youtube.com/watch?v=CUjHZlvQufk) motivates diagnosing failures from traces and pruning bulky inputs.
- [LangChain Academy’s summarization notebook](https://github.com/langchain-ai/langchain-academy/blob/main/module-2/chatbot-summarization.ipynb) demonstrates summarizing older messages while keeping a running summary.
- [LangChain Academy’s trimming example](https://github.com/langchain-ai/langchain-academy/blob/main/module-2/trim-filter-messages.ipynb) supplies the token-limit pattern. The exercise applies it to the full input, including tool evidence and summaries.
- [Google’s long-running agents lab](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#3) shows how a ticket agent keeps exact facts in session state while summarizing turns. The [stale-data exercise](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#5) informs the booking refresh.
- Edureka’s [Memory Systems and Knowledge Essentials module](https://www.coursera.org/learn/develop-intelligent-ai-agents-openai#modules) lists a comparison of raw and summarized memory. The final exercise adapts that comparison to booking and citation checks.
- [Observability](09-done-monitoring-and-observability-for-llm-applications.md#94-tracking-tokens-and-costs) builds on the per-call measurements by collecting token usage in application traces.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Diagnosing Wrong Answers in Long Chats | Course 3 tool loop and recorded requests |
| 6.2 | Keeping the Facts an Answer Needs | DeepLearning.AI and Chroma pruning approach, adapted to course 2 handbook citations |
| 6.3 | Keeping Track of an Unfinished Request | LangChain Academy running-summary notebook |
| 6.4 | Answering with Up-to-Date Information | Google session state and stale-data lab, adapted to course 4 bookings and course 2 handbook search |
| 6.5 | Fitting the Request Into a Token Budget | LangChain Academy token-limit example adapted to the full model request |
| 6.6 | Checking Context Size and Answer Quality | Course 1 token counts and Edureka’s memory comparison |

## Detailed lesson outline

### 6.1 Diagnosing Wrong Answers in Long Chats

Compare a long chat with the saved request for “Can I move it?” The chat contains “I meant Friday,” but that message is absent from the model input and the booking call targets Thursday. Open the call record and find the first difference between the chat, the model request, and the lookup. Repeat with a request where the lookup targets Friday but the model receives an earlier booking time.

**Check.** Mark the missing correction in the first run and the outdated time in the second. Show which tool call or input to the model would have to change.

### 6.2 Keeping the Facts an Answer Needs

The booking tool returns Friday’s slot with fields about the venue, calendar, and organizer. The handbook result includes a rescheduling deadline and an exception for travel delays. Write a Python function that returns just the booking ID and time, plus the policy rule, its exception, and the original handbook section ID. Use the supplied paragraph scorer to select the policy text.

**Check.** Print the original and shorter results with their token counts. Ask about rescheduling after a flight delay. The shorter result must still support the correct exception and citation.

### 6.3 Keeping Track of an Unfinished Request

The speaker explains that their flight is delayed and asks about Friday afternoon. Later they say they can only make it after 4 p.m. Use the supplied summary schema to turn the first excerpt into a short record. Update that record with the second excerpt, then give the model the summary and the follow-up “What did I ask for?”

**Check.** The updated summary says flight delay, Friday after 4 p.m., and change pending. The follow-up answer includes those three facts after the old messages are dropped.

### 6.4 Answering with Up-to-Date Information

Save Friday as the selected rehearsal when the speaker makes the correction. Change its booked time from 2 p.m. to 4 p.m. in the fixture. Write the follow-up so it uses the saved rehearsal ID to run a fresh booking lookup. Search the course 2 handbook index for “how to move a rehearsal booking” and pass the new booking result and policy passage in place of the earlier ones.

**Check.** The lookup targets Friday even after the correction falls outside the recent messages. The answer says the booking is currently at 4 p.m., cites the policy, and describes any further move as pending.

### 6.5 Fitting the Request Into a Token Budget

The supplied request has an 800-token budget. Its instructions, new question, current booking, and policy passage take 620 tokens. The short summary takes 120, and optional venue notes take 160. Write a function that adds the required information first, then includes useful optional sections only while they fit. In a second fixture, even the required information is too large. Return a status that the caller can handle before sending the request.

**Check.** The first request comes to 740 tokens after omitting the venue notes. It still includes the policy passage and section ID. The second fixture returns the over-budget status before making a model call.

### 6.6 Checking Context Size and Answer Quality

Run the original and revised assistants on the supplied Friday follow-ups. For each run, record the rehearsal it looked up, the time it reported, whether its citation supports the answer, and the input tokens it used. Keep the model and starting fixtures fixed. Include a fresh conversation in which “Can I move it?” has no known rehearsal and the expected response is a clarifying question.

**Check.** Submit a before-and-after table. Verify that the revised assistant uses the current Friday booking when it has enough information and asks for the rehearsal when it does not. Compare the largest request with the budget and include summarization calls in the total input tokens.
