# 12. Optimizing Cost and Latency for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 3. Application quality. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners use traces to find slow and expensive steps in the speaker assistant. They test prompt caching and model routing, then decide which changes meet the same quality requirements at a lower cost or latency.

## Learning objectives

- Attribute latency and token cost to individual steps and end-to-end requests
- Compare cache behavior using repeated requests and recorded cached-token counts
- Route routine questions to a smaller model and send harder cases to the baseline model
- Compare answer and citation quality, cost per successful request, and median and tail latency
- Make a release decision using a paired evaluation and predeclared thresholds

## Why here

Learners already have trace data, a held-out evaluation set, and checks for allowed tool actions. They can measure optimization effects before choosing release gates in CI.

## Transformation

From "I can find a cheaper model" to "I can show which changes improve cost or latency while meeting the application's quality requirements."

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Trace spans, token usage and cached-token fields, a supplied price table, elapsed time, stable prompt prefixes, a model router, request-level retries, and paired comparisons by case ID.

### How it's used in the exercises

Supply baseline traces, recorded cache hits and misses, and the versioned evaluation set from course 10. Include simple policy lookups, ambiguous requests, and cases where the handbook has insufficient evidence. Use the same search index, response contract, and guardrails for each variant. Tune routing on development cases. Run the baseline, caching variant, and routing variant on reserved cases after fixing the thresholds and router.

### Model / release

Python 3.13. Reuse the model client and trace exports from course 9. Use DataCamp-funded baseline and smaller models that are available in the exercise environment. Supply dated prices and recorded measurements so grading works without live billing or a cache hit on demand.

### Source material

- DataCamp's V2 outline proposes trace analysis, prompt caching, smaller-model routing, and evaluation reruns.
- [Observability](09-done-monitoring-and-observability-for-llm-applications.md) and [evaluation](10-done-evaluating-rag-and-agents.md) supply the trace spans, scoring rules, and comparison cases.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 12.1 | Finding Expensive and Slow Steps | Course 9 traces and token costs |
| 12.2 | Measuring Cost and Latency per Request | Course 10 version comparisons and recorded traces |
| 12.3 | Measuring Prompt Caching | DataCamp V2 caching exercise |
| 12.4 | Routing Requests by Difficulty | DataCamp V2 routing exercise |
| 12.5 | Comparing Optimizations | Course 10 held-out evaluation |
| 12.6 | Deciding What to Release | Course 10 release decision and course 13 thresholds |

## Detailed lesson outline

### 12.1 Finding Expensive and Slow Steps

Inspect traces for a routine rehearsal lookup and a question that triggers several search calls. Attribute elapsed time and token cost to model and tool steps. Compare end-to-end timing with the span timings.

**Check.** Identify the largest cost contributor and the slowest step for each case. Explain why adding the duration of parallel spans can overstate elapsed time.

### 12.2 Measuring Cost and Latency per Request

Group traces by request ID so retries count toward the original request. Compute total cost divided by successful requests and report the number attempted, succeeded, and failed. Report median and 95th-percentile latency for the supplied trace set.

**Check.** Include a retried success and a failed request in spending. Use the success count as the denominator and report an undefined cost per success if none succeeded.

### 12.3 Measuring Prompt Caching

Keep the common instructions and output schema at the start of the request. Put the user question and retrieved handbook sections after that shared prefix. Compare repeated requests before and after the change using recorded token and latency measurements.

**Check.** Identify a hit and a miss from the recorded cached-token counts. Estimate the cost difference with the supplied price table and confirm the answer checks still pass.

### 12.4 Routing Requests by Difficulty

Use development cases to define a routing rule. Send straightforward handbook lookups to the smaller model and keep the baseline model for ambiguous or multi-part questions. Record the route and include any additional model calls or retries in its cost.

**Check.** Show the route for a straightforward lookup and for a question that combines two handbook policies. Inspect an incorrect route and revise the rule using the development cases.

### 12.5 Comparing Optimizations

Freeze the router and decision criteria. Run the baseline, caching variant, and routing variant against the same held-out cases with identical evidence and guardrails. Compare answer and citation quality, completed actions, cost per successful request, and latency.

**Check.** Join results by case ID and identify one regression. Apply the quality floor even when a variant saves money.

### 12.6 Deciding What to Release

Select a candidate using the measured results. Record which variant you would release, which metric improved, and what the CI course should check before shipping a later model or prompt change. If a repeatable error remains, identify what labeled data and evidence would justify a separate fine-tuning experiment.

**Check.** Write a release decision with the measured quality, cost, and latency, the threshold results, and a case that explains the main trade-off.
