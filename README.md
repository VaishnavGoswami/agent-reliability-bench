# Agent Reliability Benchmark

This repository evaluates reliability of LLM-based agents in multi-step task execution.

## Motivation

Most LLM evaluations focus on single-turn tasks. Real-world agent systems operate across multiple steps, where errors compound and propagate.

This project benchmarks how agents fail across:
- Tool selection
- Argument correctness
- Multi-step reasoning
- Error recovery

## Key Insight

An agent can appear correct at individual steps while still failing the overall task due to:
- Early incorrect assumptions
- Tool misuse propagation
- Lack of state correction

## Example Failure

Task: "Analyze stock trend and email summary"

Failure:
1. Fetches wrong ticker
2. Computes incorrect trend
3. Sends misleading email

## Metrics

- Step Success Rate
- Tool Call Accuracy
- Final Task Completion Accuracy
- Error Recovery Rate

## Goal

To build evaluation frameworks for agent reliability under real-world constraints.