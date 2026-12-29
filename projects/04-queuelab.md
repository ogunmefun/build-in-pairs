[All projects](../README.md) / 04

# QueueLab · Replay the lunch rush

A café manager is deciding whether to add a second counter for lunch. Give them a scrubber that replays the same arrivals under two staffing plans. Each waiting order becomes a dot moving through the line.

## Build the first demo

Load [four anonymous jobs](../samples/README.md#queuelab). Display one counter beside two. Pause at minute four when multiple jobs become eligible, then step forward. Show mean wait, longest wait and completion time in an accessible table alongside the animation.

- **Partner A** owns a deterministic first-come, first-served simulator, event log and tie-breaking tests. Use elapsed minutes and stable IDs.
- **Partner B** owns playback, keyboard controls, reduced-motion mode and a break-even calculator using user-entered staffing costs.

Keep arrivals and service durations fixed across scenarios. Explain that parallel counters assume independent capacity. Shared equipment can invalidate that assumption. Avoid predictions of customer retention or revenue.

## Prove it

Reproduce 3.25 and 0.50 minutes of mean wait. Test idle gaps and simultaneous arrivals. Every job must start after or at arrival and no counter may serve overlapping jobs. Benchmark 100, 1,000 and 10,000 synthetic jobs separately from animation time.

## Test a sale

Offer a café a **$75 staffing scenario walkthrough** using anonymous timing observations. Ask which staffing decision could change. If the equipment is the bottleneck, document why the model doesn’t apply.

**Portfolio artifact** · A short split-screen replay with a reproducible event trace and an explanation of the assumptions.
