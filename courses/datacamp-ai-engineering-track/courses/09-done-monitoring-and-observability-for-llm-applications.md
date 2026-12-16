# 9. Monitoring and Observability for LLM Applications - DONE

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 3. Application quality. 7 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners add tracing to an AI application and inspect what happened inside a run. They follow model and tool calls, track token costs, and connect user feedback to the relevant answer. They review recorded interactions and turn checked examples into evaluation data.

## Learning objectives

- Instrument model and tool calls and inspect their traces
- Spot oversized model requests in traces and attribute token usage and cost to runs and sessions
- Connect user feedback to the correct answer
- Review traces and build a dataset with checked answers

## Why here

The tests cover cases learners can reproduce. They now need to inspect actual runs to find unexpected tool calls, slow steps, and rising costs.

## Transformation

From "I can see the final answer" to "I can trace the run and turn reviewed failures into evaluation cases."

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Langfuse SDK, wrapped OpenAI client, `@observe`, traces and observations, session IDs, token usage, context size estimates, feedback scores, annotation queues, and dataset items.

### How it's used in the exercises

Learners instrument the existing agent, send requests to the supplied local Langfuse service, inspect traces and costs, attach feedback, review a run, and create a dataset item. They use per-call context size and the token budget to find a request that grew too large. A captured trace export supports the analysis tasks alongside live model calls.

### Model / release

Python 3.13. `langfuse==5.2.0`, `openai==3.57.0`, `pydantic==2.14.4`. Use DataCamp-funded model API calls. Select the lowest-cost available model that meets the exercise criteria; no fixed model release is required.

### Source material

- [AI Shipping Labs Langfuse workshop](https://github.com/AI-Shipping-Labs/workshops/tree/main/2026/2026-11-04-langfuse-tracing): `README.md`, `agent.py`, and `search.py` cover the wrapped OpenAI client, `@observe`, and trace inspection. `evals/setup_review_queue.py` and `evals/queue_to_dataset.py` cover human review and promotion of checked traces into a dataset.
- Buildcamp Week 5 supplies the session-cost and feedback exercise patterns. [Buildcamp monitoring](https://github.com/alexeygrigorev/ai-bootcamp/tree/60cc917c776e74d3aaeffb2d24f8f93c320e4b8b/v2/05-monitoring).
- [Langfuse metadata](https://langfuse.com/docs/observability/features/metadata) and [trace guidance](https://langfuse.com/docs/observability/best-practices) explain where to record the context budget and read model-reported usage.

### Notes

Provide a preconfigured, locally hosted Langfuse service in the exercise workspace and project credentials for that service. Learners do not create an external account. Configure and trace calls before combining feedback with human review.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 9.1 | Introduction to LLM Observability | Workshop `README.md` |
| 9.2 | Tracing Agents and Tools | Workshop `README.md`, `app.py`; Workshop `agent.py`, `search.py` |
| 9.3 | Inspecting Agent Traces | Workshop `README.md`, `agent.py` |
| 9.4 | Tracking Tokens and Costs | Buildcamp Week 5 homework and the course 6 context-size check |
| 9.5 | User Feedback | Buildcamp user feedback |
| 9.6 | Human Review | Workshop `evals/setup_review_queue.py` |
| 9.7 | Building Datasets from Traces | Workshop `evals/queue_to_dataset.py` |

## Detailed lesson outline

### 9.1 Introduction to LLM Observability

Open a recorded Langfuse trace for one question. Find the input, answer, model call, and search result. Introduce a trace as one run and observations as the operations inside it.

**Check.** Match the question and answer to the correct trace and identify the retrieval observation.

### 9.2 Tracing Agents and Tools

Configure the supplied Langfuse project and replace the OpenAI client with the Langfuse wrapper. Send one request and flush pending events before the short script exits.

**Check.** Locate the model input, output, and token usage in Langfuse. Offline exercises inspect the captured request and export.

Add `@observe` to the agent, tool, and retrieval functions, following the workshop code. Nest model calls and retrieval under the agent run.

**Check.** Verify that each observation belongs to the correct run and that tool arguments and retrieved source IDs are visible.

### 9.3 Inspecting Agent Traces

Compare two questions sent close together. Follow one run through its model calls, tool calls, retrieved passages, and final answer.

**Check.** Use trace and observation IDs to match each answer to its evidence without mixing the two requests.

### 9.4 Tracking Tokens and Costs

Add the course 6 input-size estimate and budget to the metadata on each model call. Include estimated token counts for conversation messages, summaries, and tool results. Open a session with a normal turn and a turn that sends an unusually large handbook result. Find the first call above budget and identify which part of the input grew.

Group the two turns by session ID. Use the model's reported usage to calculate costs with the supplied rates, including a charged retry.

**Check.** Point to the call that went over budget and the input category that caused it. Report per-turn and session costs and exclude an unrelated nearby trace.

### 9.5 User Feedback

Attach a user rating to the original answer's trace ID even after a follow-up has arrived. Inspect the rated answer and use the feedback to select traces for review.

**Check.** Verify that the rating reaches the intended answer rather than the most recent turn.

### 9.6 Human Review

Add selected traces to a Langfuse annotation queue. Compare each answer with the handbook and its cited evidence. Record a correctness verdict and a correction where needed.

**Check.** Complete a review of an incorrect answer with a corrected expected answer. Confirm that a user rating alone does not count as a completed review.

### 9.7 Building Datasets from Traces

Follow the workshop queue-to-dataset flow. Promote completed reviews with a confirmed correct answer or human correction. Preserve the question, expected answer, source trace ID, and supporting source IDs.

**Check.** Skip unreviewed traces, keep the corrected deadline as the expected answer, and prevent a second promotion of the same trace.
