# Dataset content review

This AI second review read the question, correct option, all three distractors, and rationale of all 96 base families. It found no incorrect numerical key. The semaphore question needs a small change to make the intended answer unique. Several family IDs reuse the same procedure, including FIFO across train and test. These findings limit claims about independent algorithm families.

This is an AI second review, not human expert validation. Reading all base families and recomputing their calculations does not establish that every question has been independently validated against a primary source. External reference checks were selective.

## Scope and reviewed snapshot

- Read only `data/families.json`, `data/sources.json`, `minimind_lab/data.py`, and relevant reference pages.
- Wrote only this report. Did not regenerate, change, or audit the worker's derived files. No training, GPU work, nested agents, or cryptanalysis was performed.
- Final content review covered 96 base families, 12 in each of the eight topics. The generator produces three dependent presentation variants per family.
- Reviewed catalog SHA256 was `b6347c7c3dfecc7e32749d8dfb436be6b6e0fd296248dc0bfaca99c97d757b14`.
- Reviewed sources SHA256 was `f85c115d53afd7b9c8e6db8741629031cef2adc4108c0b7311f1bae8f20e9036`.
- An earlier read had catalog SHA256 `32664eb151abb5a09aa65fa104465aed302ce4cda7bd0c6b97bca04b376b60dc`. The final snapshot replaces `processes_threads.012` with an argument-lifetime question, which was reread and assessed.
- Split assignments below were independently reproduced from the SHA256 ranking and 7/2/3 allocation in the inspected loader. They describe the catalog's expected splits. Actual derived JSONL files were outside this review.
- Arithmetic and replacement traces were recomputed in memory using Python standard-library operations, without importing the generator or writing scratch files.

The session did not expose a `send_input` tool. Urgent findings were therefore communicated in progress messages and recorded here.

## Corrections to make before freezing

### `synchronization_deadlock.004` has an under-specified concurrency requirement

**Priority high for single-answer clarity.** The stem says that the pool allows at most five concurrent users. Initializing the semaphore to one also enforces that upper bound and is an offered distractor. The intended value of five requires five initially available connections and a requirement to use the full capacity. This is an ambiguity in the specification, rather than a calculation error.

Replace the question with the following text and retain correct option `5` and the existing distractors.

> 一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？

Use the following rationale.

> 初值表示当前可用连接数。初始5个连接全部空闲，应设为5，允许前五次获取成功；再来的请求等待连接归还。设为1虽不超过上限，却不能充分使用5个连接。

The existing semaphore reference explains that initialization determines permit behavior. The distinction between an upper bound and full utilization follows directly from this question's wording. [OSTEP, Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf).

### `processes_threads.007` should name the operation that selects a child

**Priority medium for API precision.** The question specifies a particular child, but its correct option says `对该子进程执行wait或waitpid`. A single `wait()` can reap a different child. The option remains the best class of operations among the offered choices, so this is not an incorrect answer-label finding.

Replace the correct option with `用waitpid指定该子进程并等待其退出，取得退出状态`. Use the following rationale.

> waitpid以该子进程的PID作为参数，可等待并取得它的退出状态，同时回收退出记录；wait不指定子进程，可能先返回其他子进程的状态。实际程序还应检查返回值并处理被信号中断等情况。

An alternative small correction would be to state that the parent has exactly one child. The existing source introduces `wait()` and distinguishes `waitpid()` as the fuller interface. [OSTEP, Process API](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf).

### `virtual_memory.007` can make its allocation assumption explicit

**Priority low for wording.** The intended packed allocation yields three pages and 3288 unused bytes. Add `该数据区域从页边界开始` after the 9000-byte requirement. This removes uncertainty about unused space before the first data byte. Keep `3288字节`. This is a clarification of the conventional interpretation, not a demonstrated wrong key.

## Family independence and semantic overlap

The catalog contains distinct base scenarios, but unique `concept_id` strings and question wording do not establish independence of the solving procedure. The following groups should be considered together when describing evaluation generalization.

| Families and expected splits | Assessment | Recommended treatment |
| --- | --- | --- |
| `page_replacement.001` train, `page_replacement.009` test | High-confidence reuse of the FIFO eviction procedure. The first asks for one victim. The second counts faults by repeatedly applying that procedure. | Group both under the same FIFO procedure for splitting, or replace `.009` with a different task. The current test contains a procedure taught in train. |
| `page_replacement.002` train, `page_replacement.010` train | High-confidence reuse of the LRU eviction procedure. Single-victim selection and repeated simulation differ in length. | Group for independence accounting. There is no cross-split exposure between these two in the current allocation. |
| `cpu_cache.005` validation, `cpu_cache.012` test | Shared AMAT template, extended from one level to two. The second adds a conditional miss probability and another level. | Group if the claim is held-out calculation procedures. Otherwise disclose this shared template and its added step. |
| `processes_threads.001` train, `processes_threads.008` train | Both ask whether another process's private variable changes after a private write. The launch mechanism differs. | Treat as closely related evidence, without counting these as two independent tests of process isolation. No current split crossing within this pair. |
| `storage.004` test, `storage.005` train, `storage.006` train | Shared RAID-capacity question form. RAID0, RAID1, and RAID5 require different redundancy rules, so this is a broader template relationship with meaningful content differences. | Disclose the common capacity template. Group for a strict template-held-out evaluation. These are not three mere number substitutions. |
| `virtual_memory.008` train, `virtual_memory.011` train | Both use TLB coverage increasing with page size or entry count. One is a product calculation, the other a qualitative consequence. | Related concept coverage. No current split crossing within this pair. |

Other relationships are expected topic overlap and were not classified as duplicate procedures. Examples include `synchronization_deadlock.003` versus `.008`, which test predicate rechecking and mutex coordination respectively, and `storage.007` versus `.008`, which test updating a page and reclaiming a block.

The loader keeps each named family's three variants together. Its semantic warning uses normalized character 4-gram Jaccard similarity of at least 0.8 across splits. Independently recomputed values are approximately 0.023 for the FIFO pair and 0.094 for the AMAT pair, so the warning cannot detect these procedure relationships. The LRU pair is approximately 0.039 and is also excluded from cross-split checks because both families are in train.

For an immediate freeze, the essential disclosure is that this is a family-ID-held-out scenario split with shared algorithms across splits. A claim of 96 independent algorithm families is unsupported. If algorithm-held-out evaluation is required, group the above procedures before assigning splits. I have not estimated an effective independent sample count. FIFO and LRU reasoning follow the standard policies in the existing reference. [OSTEP, Beyond Physical Memory — Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf).

## Source adequacy

All references used by the 96 families resolve to the 29 entries in `sources.json`. Every referenced entry includes the family's topic. This is a metadata check, and it does not establish passage-level support for every rationale.

The source catalog correctly describes conceptual verification and AI assistance, and explicitly disclaims independent human review and certification of every label. These disclosures should be preserved.

Selective checks found suitable conceptual support for process creation and waiting, thread join and argument lifetime, semaphore permits, replacement policies, file synchronization, cache organization and AMAT, and CPU timing and pipelining. The Cornell cache reference explicitly presents both the one-level equation and its recursive extension to multiple levels. [Cornell CS 3410, Caches](https://www.cs.cornell.edu/courses/cs3410/2025sp/notes/caches.html). The performance reference gives the instruction-count, CPI, and cycle-time relationship. [Cornell CS 3410, Pipelining & Performance](https://www.cs.cornell.edu/courses/cs3410/2025sp/notes/pipelining.html).

The final `processes_threads.012` fits the stated argument-lifetime scope of its existing reference. [OSTEP, Thread API](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-api.pdf). The reference for `files_io.011` also discusses `fsync` and the directory-persistence distinction, matching the question's qualified request to synchronize file data. [OSTEP, Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf).

`page_replacement.012` has weaker pinpoint support. Chapter 23 describes per-process resident sets and queues together with global lists, but a direct passage defining the exact local/global terminology was not located during this review. The answer is consistent with the definition stated in the scenario. This is a citation-specificity limitation, not a demonstrated factual error. [OSTEP, Complete Virtual Memory Systems](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-complete.pdf).

The POSIX site could not be retrieved through the research tool for an attempted waiting-interface cross-check. No full URL-availability audit or complete passage-by-passage source validation is claimed. Per the freeze request, no additional references are proposed.

## Answer-length and distractor cues

Lengths were measured as Python Unicode character counts of the option text, excluding choice letters. On the final reviewed snapshot, the correct option is uniquely longest in 31/96 families, or 32.3%. The mean correct-option length is 11.82 characters, compared with 10.71 for distractors. These are descriptive corpus measurements.

A heuristic choosing the longest option, with uniform random tie-breaking, has the following expected accuracy on the reproduced splits. The three variants preserve option text lengths, so their expected scores are the same as their base families.

| Split | Base families | Expected longest-option accuracy |
| --- | --- | --- |
| Train | 56 | 45.7% |
| Validation | 16 | 39.6% |
| Test | 24 | 26.0% |

The test result is close to the four-choice chance rate of 25%. A strong test-set shortcut based on length alone was not demonstrated. Training and validation have a larger length cue.

Examples of uniquely longest correct options include `processes_threads.011`, `processes_threads.012`, `synchronization_deadlock.008`, `files_io.006`, and `storage.011`. Several qualitative questions also offer distractors from unrelated system mechanisms, or use impossible absolutes. For example, `cpu_cache.001` offers disk seek time and file hard-link count, while `storage.009` offers unlimited flash endurance. Such distractors lower discrimination even when the intended key is sound.

Future revisions can use plausible, similar-length alternatives from the same mechanism. A wholesale distractor rewrite is not needed to repair a wrong numerical key in this snapshot. Balanced answer letters and option permutations do not remove semantic or length cues. No learned cue classifier was fitted.

## Review ledger for all 96 base families

Each row records the content check actually performed. “Consistent” means that the answer and rationale survived this AI review of the stated scenario. It does not imply human validation or a fresh external source check for that row.

| Family | Independent check and result |
| --- | --- |
| `scheduling.001` | FCFS wait is 7 + 3 = 10 ms. Consistent. |
| `scheduling.002` | Sort 3, 5, 8 seconds to obtain 乙、丙、甲. Consistent. |
| `scheduling.003` | At time 2, 甲 has 7 ms left and 乙 needs 3 ms. Preempt for 乙. Consistent. |
| `scheduling.004` | Two preceding 3 ms quanta give a first response at 6 ms. Consistent. |
| `scheduling.005` | Turnaround is 19 − 4 = 15 ms. Consistent. |
| `scheduling.006` | Raising priority with ready-queue waiting addresses starvation. Consistent. |
| `scheduling.007` | Cumulative CPU use is 3 + 1 = 4 ms, requiring the stated demotion. Consistent. |
| `scheduling.008` | Ticket probability is 15 / (15 + 10 + 5) = 1/2. Consistent. |
| `scheduling.009` | Switching occupies 1 / (4 + 1) = 20% of elapsed busy time. Consistent. |
| `scheduling.010` | Arrival alone cannot preempt under the explicitly nonpreemptive policy. Consistent. |
| `scheduling.011` | Keeping the thread on its prior core can preserve useful private-cache contents. Consistent. |
| `scheduling.012` | Rates are 12/24 = 0.5 and 8/24 = 1/3 jobs/s. No individual response-time inference follows. Consistent. |
| `processes_threads.001` | Separate private process heaps do not automatically share writes. Consistent, with isolation overlap noted above. |
| `processes_threads.002` | Same-process threads can access the live heap object under the stated synchronization. Consistent. |
| `processes_threads.003` | Each thread needs its own execution registers, program counter, and stack pointer. Consistent. |
| `processes_threads.004` | The explicitly suspended reader is blocked in the given three-state model. Consistent. |
| `processes_threads.005` | Successful fork returns zero in the child. Consistent. |
| `processes_threads.006` | Successful exec replaces the program image while retaining PID. Consistent. |
| `processes_threads.007` | Waiting and reaping are the right operation class. Tighten the option to waitpid for the specified child. |
| `processes_threads.008` | Child assignment changes its private copy, leaving the parent's x equal to 6. Consistent, with overlap noted above. |
| `processes_threads.009` | Successful join establishes completion before result use. Consistent. |
| `processes_threads.010` | Interleaved output is compatible with single-core concurrency. Consistent. |
| `processes_threads.011` | Ordinary pipe reads need not preserve the two write boundaries. Consistent. |
| `processes_threads.012` | The final question requires the argument object to outlive the worker's use. Heap storage with coordinated release is a valid solution. Consistent. |
| `synchronization_deadlock.001` | Both writes store 1, so the final value is 1. The explicit teaching interleaving is sufficient. Consistent. |
| `synchronization_deadlock.002` | The same mutex must cover the complete read-modify-write sequence. Consistent. |
| `synchronization_deadlock.003` | Recheck the predicate while holding the mutex after wakeup. Consistent. |
| `synchronization_deadlock.004` | Five permits implement full five-connection capacity, but an upper bound alone also admits one. Clarify the requirement. |
| `synchronization_deadlock.005` | A universal L-before-M order eliminates a cycle formed only by those two locks. Consistent. |
| `synchronization_deadlock.006` | Each waits for the other's unique unreleased resource, creating deadlock. Consistent. |
| `synchronization_deadlock.007` | Atomic all-or-none acquisition while holding nothing removes hold-and-wait. Consistent. |
| `synchronization_deadlock.008` | The shared mutex and condition-wait protocol coordinate predicate update with sleeping. Consistent. |
| `synchronization_deadlock.009` | Blocking avoids CPU consumption during the specified long single-core wait. Consistent. |
| `synchronization_deadlock.010` | Six empty slots and no items give empty = 6 and full = 0. Consistent. |
| `synchronization_deadlock.011` | A four-participant barrier expresses the specified phase rendezvous. Consistent. |
| `synchronization_deadlock.012` | Multiple readers can hold the read lock under the stated absence of writer restrictions. Consistent. |
| `virtual_memory.001` | log2(2048) = 11 offset bits. Consistent. |
| `virtual_memory.002` | Preserve offset 25 and use frame 9, giving 9 × 1024 + 25 = 9241. Consistent. |
| `virtual_memory.003` | A resident permitted page needs translation resolution, without disk page-in. Consistent. |
| `virtual_memory.004` | Restore the valid swapped-out page, update mapping, and retry. Consistent. |
| `virtual_memory.005` | 2^24 / 4096 = 4096 entries, each 8 bytes, giving 32768 bytes = 32 KiB. Consistent. |
| `virtual_memory.006` | Sparse mappings can avoid allocating unused lower-level page tables. Consistent. |
| `virtual_memory.007` | ceil(9000/4096) = 3 and 3 × 4096 − 9000 = 3288 bytes. Explicit alignment would improve wording. |
| `virtual_memory.008` | 48 × 8 KiB = 384 KiB of translation coverage. Consistent. |
| `virtual_memory.009` | Copy-on-write must preserve the other process's old contents by separating the writer's page. Consistent. |
| `virtual_memory.010` | Untagged stale TLB entries can apply the prior process's mapping. Consistent. |
| `virtual_memory.011` | Larger pages increase bytes covered per fixed TLB entry and may reduce misses. Consistent. |
| `virtual_memory.012` | Valid per-page mappings allow contiguous virtual traversal over noncontiguous frames. Consistent. |
| `page_replacement.001` | FIFO selects the earliest-loaded 甲 despite its later hits. Consistent, with procedure overlap noted. |
| `page_replacement.002` | Minimum last-access time is 8 for 乙, giving age 25 − 8 = 17. Consistent, with LRU overlap noted. |
| `page_replacement.003` | 丙 is never needed again, so OPT can evict it. Consistent. |
| `page_replacement.004` | Clock clears 甲's reference bit then encounters 乙 with bit zero. Consistent. |
| `page_replacement.005` | Required unique anonymous dirty contents must survive frame reuse in backing storage. Consistent. |
| `page_replacement.006` | The unchanged file page already has a valid disk copy, avoiding an identical writeback. Consistent. |
| `page_replacement.007` | Sustained high faulting with overlarge active demand is consistent with thrashing. |
| `page_replacement.008` | All five pages fit in five protected frames, so the warmed-up cycle needs no further capacity replacement. Consistent. |
| `page_replacement.009` | Independently simulated FIFO gives miss, miss, hit, miss, miss, hit, totaling 4 faults. Consistent, with train/test overlap noted. |
| `page_replacement.010` | Independently simulated LRU gives miss, miss, hit, miss, miss, totaling 4 faults. Consistent, with overlap noted. |
| `page_replacement.011` | FIFO can exhibit Belady's anomaly and lacks the relevant stack guarantee. Consistent. |
| `page_replacement.012` | Restricting victims to the requesting process is local replacement. Consistent, with citation specificity noted. |
| `files_io.001` | Reading 7 bytes advances the shared open-file-description offset to 7. Consistent. |
| `files_io.002` | A separate open-file description retains its independent offset of 0. Consistent. |
| `files_io.003` | Unlink removes the name while an open reference can keep the object accessible. Consistent. |
| `files_io.004` | Two hard links to the same inode expose the stated visible content update. Consistent. |
| `files_io.005` | Removing the target name leaves a dangling symbolic link under the ordinary target-open interpretation. Consistent. |
| `files_io.006` | A successful read of 37 bytes validates only those 37 new bytes. Consistent. |
| `files_io.007` | Positive-length error-free reads at stable regular-file EOF return 0. Consistent. |
| `files_io.008` | Resolve /lab/run/../notes/result.txt to /lab/notes/result.txt with the stated absence of symlinks. Consistent. |
| `files_io.009` | DMA removes CPU instructions for direct data copying while data still transfers. Consistent. |
| `files_io.010` | Completion interrupts avoid repeated idle status checks while other work is available. Consistent. |
| `files_io.011` | fsync with checked success is appropriate under the qualified file-data durability assumptions. Consistent. |
| `files_io.012` | lseek alone leaves the file size at 100 bytes despite offset 1000. Consistent. |
| `cpu_cache.001` | Reuse of the same address exemplifies temporal locality. Consistent. |
| `cpu_cache.002` | Nearby byte accesses sharing the fetched line exemplify spatial locality. Consistent. |
| `cpu_cache.003` | Block numbers are 0 and 8, both index 0 modulo 8. Consistent. |
| `cpu_cache.004` | 1024/32 = 32 lines gives 5 index bits, 5 offset bits, and 10 tag bits. Consistent. |
| `cpu_cache.005` | Weighted total latency is 0.95 × 2 + 0.05 × 62 = 5 ns. Consistent, with AMAT overlap noted. |
| `cpu_cache.006` | A write-back hit updates the cached data and dirty status before later propagation. Consistent. |
| `cpu_cache.007` | Write-through propagates the hit's write to the next level. Consistent. |
| `cpu_cache.008` | Two competing blocks can reside in the two ways of the same set. Consistent. |
| `cpu_cache.009` | Separate counters in one coherence line can cause false sharing. Consistent. |
| `cpu_cache.010` | 3,000,000 × 2 / 1,500,000,000 seconds = 4 ms. Consistent. |
| `cpu_cache.011` | Pipeline fill and completion require 5 + 12 − 1 = 16 cycles. Consistent. |
| `cpu_cache.012` | Enumerating L1 hit, L2 hit, and memory paths gives 0.9 × 1 + 0.08 × 6 + 0.02 × 56 = 2.5 ns. Consistent. |
| `storage.001` | Moving the head between cylinders is seek time. Consistent. |
| `storage.002` | A revolution is 60/7500 s = 8 ms, so uniform mean rotation wait is 4 ms. Consistent. |
| `storage.003` | Distances from 60 are 6, 19, and 48, selecting cylinder 54. Consistent. |
| `storage.004` | RAID0 sums 4 × 3 TB = 12 TB. Consistent. |
| `storage.005` | Two complete mirrors provide 12/2 = 6 TB of logical capacity. Consistent. |
| `storage.006` | RAID5 usable capacity is (5 − 1) × 2 TB = 8 TB. Consistent. |
| `storage.007` | Out-of-place programming with mapping changes preserves the erase-block constraint. Consistent. |
| `storage.008` | Move valid pages before erasing the block that contains them. Consistent. |
| `storage.009` | Spreading physical erase/program load mitigates uneven wear. Consistent. |
| `storage.010` | Contiguous large reads can amortize repeated seek and rotational overhead. Consistent. |
| `storage.011` | Durable recovery log and commit precede home-metadata overwrite under the stated logging protocol. Consistent. |
| `storage.012` | Write amplification is 18/6 = 3. Consistent. |

## Remaining limits

No model predictions or test results informed this review. The numerical checks support the listed answers under their stated teaching models. The qualitative assessment remains fallible AI review. Source checks were selective, algorithm-family relationships require explicit grouping policy, and any catalog change after the recorded hash requires checking the affected content again. The data worker owns applying corrections and regenerating consistent derived artifacts.
