# MiniMind evaluation report

Small synthetic task with limited independent family groups. No statistical significance claims are made.

## Scope and limitations

- This lab evaluates a small synthetic, closed-set four-choice task. These results do not establish broad assistant quality, real-world performance, or general reasoning ability.
- The independent statistical unit is the family, because variants within a family are dependent. Accuracy is row-weighted. Macro topic accuracy gives each observed topic equal weight. Missing topics have no measured accuracy.
- The 95% intervals use a percentile family-cluster bootstrap with 5,000 draws and seed 42. Entire families are sampled with replacement. Paired deltas resample the same families in both modes. Intervals describe these observed families only.
- No statistical significance claims are made. Limited independent family groups can produce unstable or degenerate intervals, including zero-width intervals. Interval overlap or exclusion of zero is not treated as proof of a reliable improvement.
- Every comparison requires identical IDs and matching family, topic, and reference answer. No mismatched or missing pairs are silently omitted. Delta is mode B minus mode A, in percentage points when displayed.
- A valid prediction is exactly A, B, C, or D. Null, empty, lowercase, and multi-letter predictions are invalid and count as incorrect in the full accuracy denominator. Correctness is recomputed from the prediction and reference answer.
- Likelihood ranking selects among candidate answers using option scores. Greedy generation emits answer text autoregressively. These are different evaluation procedures and their accuracies and latencies should be interpreted with that distinction. Labels are used to describe the procedure and do not independently verify execution.
- Latency and token counts are supplied observations. Hardware, batching, warm-up, prompt length, and scoring procedure affect them. Mean token count uses only rows with a supplied token count, and its observation count is shown. No training cost or unmeasured metric is inferred.
- Input files alone do not verify held-out split integrity, absence of training contamination, or representativeness. Test families must remain held out during training and model selection. Multiple comparisons and repeated tuning are not corrected here.

## Measurements

| Mode | Procedure from label | Rows | Families | Correct | Accuracy | 95% family CI | Macro topic accuracy | Invalid | Invalid rate | Mean latency ms | Mean tokens | Token observations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base-generation | Greedy or autoregressive generation indicated by label | 72 | 24 | 0 | 0.00% | &#91;0.00, 0.00&#93;% | 0.00% | 72 | 100.00% | 109.609 | 6.000 | 72 |
| base-likelihood | Likelihood ranking of candidate answers | 72 | 24 | 17 | 23.61% | &#91;18.06, 29.17&#93;% | 23.61% | 0 | 0.00% | 17.009 | N/A | 0 |
| qkvo-r8-generation | Greedy or autoregressive generation indicated by label | 72 | 24 | 19 | 26.39% | &#91;16.67, 36.11&#93;% | 26.39% | 0 | 0.00% | 47.912 | 2.000 | 72 |
| qkvo-r8-likelihood | Likelihood ranking of candidate answers | 72 | 24 | 19 | 26.39% | &#91;16.67, 36.11&#93;% | 26.39% | 0 | 0.00% | 23.934 | N/A | 0 |
| qo-r4-generation | Greedy or autoregressive generation indicated by label | 72 | 24 | 18 | 25.00% | &#91;18.06, 31.94&#93;% | 25.00% | 0 | 0.00% | 44.088 | 2.000 | 72 |
| qo-r4-likelihood | Likelihood ranking of candidate answers | 72 | 24 | 18 | 25.00% | &#91;18.06, 31.94&#93;% | 25.00% | 0 | 0.00% | 21.034 | N/A | 0 |
| qo-r8-generation | Greedy or autoregressive generation indicated by label | 72 | 24 | 20 | 27.78% | &#91;19.44, 36.11&#93;% | 27.78% | 0 | 0.00% | 43.285 | 2.000 | 72 |
| qo-r8-likelihood | Likelihood ranking of candidate answers | 72 | 24 | 20 | 27.78% | &#91;19.44, 36.11&#93;% | 27.78% | 0 | 0.00% | 20.568 | N/A | 0 |

## Topic measurements

| Mode | Topic | Rows | Families | Accuracy | Invalid | Invalid rate |
| --- | --- | --- | --- | --- | --- | --- |
| base-generation | cpu&#95;cache | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | files&#95;io | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | page&#95;replacement | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | processes&#95;threads | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | scheduling | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | storage | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | synchronization&#95;deadlock | 9 | 3 | 0.00% | 9 | 100.00% |
| base-generation | virtual&#95;memory | 9 | 3 | 0.00% | 9 | 100.00% |
| base-likelihood | cpu&#95;cache | 9 | 3 | 22.22% | 0 | 0.00% |
| base-likelihood | files&#95;io | 9 | 3 | 11.11% | 0 | 0.00% |
| base-likelihood | page&#95;replacement | 9 | 3 | 22.22% | 0 | 0.00% |
| base-likelihood | processes&#95;threads | 9 | 3 | 33.33% | 0 | 0.00% |
| base-likelihood | scheduling | 9 | 3 | 22.22% | 0 | 0.00% |
| base-likelihood | storage | 9 | 3 | 22.22% | 0 | 0.00% |
| base-likelihood | synchronization&#95;deadlock | 9 | 3 | 22.22% | 0 | 0.00% |
| base-likelihood | virtual&#95;memory | 9 | 3 | 33.33% | 0 | 0.00% |
| qkvo-r8-generation | cpu&#95;cache | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-generation | files&#95;io | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-generation | page&#95;replacement | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-generation | processes&#95;threads | 9 | 3 | 55.56% | 0 | 0.00% |
| qkvo-r8-generation | scheduling | 9 | 3 | 44.44% | 0 | 0.00% |
| qkvo-r8-generation | storage | 9 | 3 | 33.33% | 0 | 0.00% |
| qkvo-r8-generation | synchronization&#95;deadlock | 9 | 3 | 22.22% | 0 | 0.00% |
| qkvo-r8-generation | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |
| qkvo-r8-likelihood | cpu&#95;cache | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-likelihood | files&#95;io | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-likelihood | page&#95;replacement | 9 | 3 | 11.11% | 0 | 0.00% |
| qkvo-r8-likelihood | processes&#95;threads | 9 | 3 | 55.56% | 0 | 0.00% |
| qkvo-r8-likelihood | scheduling | 9 | 3 | 44.44% | 0 | 0.00% |
| qkvo-r8-likelihood | storage | 9 | 3 | 33.33% | 0 | 0.00% |
| qkvo-r8-likelihood | synchronization&#95;deadlock | 9 | 3 | 22.22% | 0 | 0.00% |
| qkvo-r8-likelihood | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-generation | cpu&#95;cache | 9 | 3 | 11.11% | 0 | 0.00% |
| qo-r4-generation | files&#95;io | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-generation | page&#95;replacement | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-generation | processes&#95;threads | 9 | 3 | 44.44% | 0 | 0.00% |
| qo-r4-generation | scheduling | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-generation | storage | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r4-generation | synchronization&#95;deadlock | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-generation | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-likelihood | cpu&#95;cache | 9 | 3 | 11.11% | 0 | 0.00% |
| qo-r4-likelihood | files&#95;io | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-likelihood | page&#95;replacement | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-likelihood | processes&#95;threads | 9 | 3 | 44.44% | 0 | 0.00% |
| qo-r4-likelihood | scheduling | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-likelihood | storage | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r4-likelihood | synchronization&#95;deadlock | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r4-likelihood | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-generation | cpu&#95;cache | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-generation | files&#95;io | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-generation | page&#95;replacement | 9 | 3 | 11.11% | 0 | 0.00% |
| qo-r8-generation | processes&#95;threads | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-generation | scheduling | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-generation | storage | 9 | 3 | 44.44% | 0 | 0.00% |
| qo-r8-generation | synchronization&#95;deadlock | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-generation | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-likelihood | cpu&#95;cache | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-likelihood | files&#95;io | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | page&#95;replacement | 9 | 3 | 11.11% | 0 | 0.00% |
| qo-r8-likelihood | processes&#95;threads | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | scheduling | 9 | 3 | 22.22% | 0 | 0.00% |
| qo-r8-likelihood | storage | 9 | 3 | 44.44% | 0 | 0.00% |
| qo-r8-likelihood | synchronization&#95;deadlock | 9 | 3 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | virtual&#95;memory | 9 | 3 | 22.22% | 0 | 0.00% |

## Paired accuracy deltas

| Mode A | Mode B | Paired rows | Families | Delta B minus A | 95% paired family CI | Improved | Regressed | Both correct | Both incorrect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base-generation | base-likelihood | 72 | 24 | +23.61 pp | &#91;18.06, 29.17&#93; pp | 17 | 0 | 0 | 55 |
| base-generation | qkvo-r8-generation | 72 | 24 | +26.39 pp | &#91;16.67, 36.11&#93; pp | 19 | 0 | 0 | 53 |
| base-generation | qkvo-r8-likelihood | 72 | 24 | +26.39 pp | &#91;16.67, 36.11&#93; pp | 19 | 0 | 0 | 53 |
| base-generation | qo-r4-generation | 72 | 24 | +25.00 pp | &#91;18.06, 31.94&#93; pp | 18 | 0 | 0 | 54 |
| base-generation | qo-r4-likelihood | 72 | 24 | +25.00 pp | &#91;18.06, 31.94&#93; pp | 18 | 0 | 0 | 54 |
| base-generation | qo-r8-generation | 72 | 24 | +27.78 pp | &#91;19.44, 36.11&#93; pp | 20 | 0 | 0 | 52 |
| base-generation | qo-r8-likelihood | 72 | 24 | +27.78 pp | &#91;19.44, 36.11&#93; pp | 20 | 0 | 0 | 52 |
| base-likelihood | qkvo-r8-generation | 72 | 24 | +2.78 pp | &#91;-4.17, 9.72&#93; pp | 12 | 10 | 7 | 43 |
| base-likelihood | qkvo-r8-likelihood | 72 | 24 | +2.78 pp | &#91;-4.17, 9.72&#93; pp | 12 | 10 | 7 | 43 |
| base-likelihood | qo-r4-generation | 72 | 24 | +1.39 pp | &#91;-4.17, 6.94&#93; pp | 10 | 9 | 8 | 45 |
| base-likelihood | qo-r4-likelihood | 72 | 24 | +1.39 pp | &#91;-4.17, 6.94&#93; pp | 10 | 9 | 8 | 45 |
| base-likelihood | qo-r8-generation | 72 | 24 | +4.17 pp | &#91;-2.78, 11.11&#93; pp | 10 | 7 | 10 | 45 |
| base-likelihood | qo-r8-likelihood | 72 | 24 | +4.17 pp | &#91;-2.78, 11.11&#93; pp | 10 | 7 | 10 | 45 |
| qkvo-r8-generation | qkvo-r8-likelihood | 72 | 24 | +0.00 pp | &#91;0.00, 0.00&#93; pp | 0 | 0 | 19 | 53 |
| qkvo-r8-generation | qo-r4-generation | 72 | 24 | -1.39 pp | &#91;-8.33, 5.56&#93; pp | 10 | 11 | 8 | 43 |
| qkvo-r8-generation | qo-r4-likelihood | 72 | 24 | -1.39 pp | &#91;-8.33, 5.56&#93; pp | 10 | 11 | 8 | 43 |
| qkvo-r8-generation | qo-r8-generation | 72 | 24 | +1.39 pp | &#91;-6.94, 11.11&#93; pp | 10 | 9 | 10 | 43 |
| qkvo-r8-generation | qo-r8-likelihood | 72 | 24 | +1.39 pp | &#91;-6.94, 11.11&#93; pp | 10 | 9 | 10 | 43 |
| qkvo-r8-likelihood | qo-r4-generation | 72 | 24 | -1.39 pp | &#91;-8.33, 5.56&#93; pp | 10 | 11 | 8 | 43 |
| qkvo-r8-likelihood | qo-r4-likelihood | 72 | 24 | -1.39 pp | &#91;-8.33, 5.56&#93; pp | 10 | 11 | 8 | 43 |
| qkvo-r8-likelihood | qo-r8-generation | 72 | 24 | +1.39 pp | &#91;-6.94, 11.11&#93; pp | 10 | 9 | 10 | 43 |
| qkvo-r8-likelihood | qo-r8-likelihood | 72 | 24 | +1.39 pp | &#91;-6.94, 11.11&#93; pp | 10 | 9 | 10 | 43 |
| qo-r4-generation | qo-r4-likelihood | 72 | 24 | +0.00 pp | &#91;0.00, 0.00&#93; pp | 0 | 0 | 18 | 54 |
| qo-r4-generation | qo-r8-generation | 72 | 24 | +2.78 pp | &#91;-5.56, 11.11&#93; pp | 8 | 6 | 12 | 46 |
| qo-r4-generation | qo-r8-likelihood | 72 | 24 | +2.78 pp | &#91;-5.56, 11.11&#93; pp | 8 | 6 | 12 | 46 |
| qo-r4-likelihood | qo-r8-generation | 72 | 24 | +2.78 pp | &#91;-5.56, 11.11&#93; pp | 8 | 6 | 12 | 46 |
| qo-r4-likelihood | qo-r8-likelihood | 72 | 24 | +2.78 pp | &#91;-5.56, 11.11&#93; pp | 8 | 6 | 12 | 46 |
| qo-r8-generation | qo-r8-likelihood | 72 | 24 | +0.00 pp | &#91;0.00, 0.00&#93; pp | 0 | 0 | 20 | 52 |

## Interval cautions

- base-generation — Intervals describe resampling uncertainty for these observed families only.
- base-generation — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- base-likelihood — Intervals describe resampling uncertainty for these observed families only.
- base-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qkvo-r8-generation — Intervals describe resampling uncertainty for these observed families only.
- qkvo-r8-generation — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qkvo-r8-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qkvo-r8-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r4-generation — Intervals describe resampling uncertainty for these observed families only.
- qo-r4-generation — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r4-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qo-r4-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r8-generation — Intervals describe resampling uncertainty for these observed families only.
- qo-r8-generation — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r8-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qo-r8-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.

## Prediction review

All supplied fields follow as JSON for error analysis.

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": true,
      "latency_ms": 112.99250001320615,
      "mode": "base-generation",
      "output": "我需要分析每个选项的",
      "prediction": "INVALID",
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": true,
      "latency_ms": 105.11180001776665,
      "mode": "base-generation",
      "output": "A. 地址不同就",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": true,
      "latency_ms": 102.04770002746955,
      "mode": "base-generation",
      "output": "A. 每行16",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": true,
      "latency_ms": 118.92399995122105,
      "mode": "base-generation",
      "output": "D. 每次写入",
      "prediction": "INVALID",
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": true,
      "latency_ms": 101.18160001002252,
      "mode": "base-generation",
      "output": "A. 因为变量不同",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": true,
      "latency_ms": 101.51870001573116,
      "mode": "base-generation",
      "output": "A. 缓存行",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": true,
      "latency_ms": 99.9974999576807,
      "mode": "base-generation",
      "output": "A. 2.5纳",
      "prediction": "INVALID",
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": true,
      "latency_ms": 101.32419998990372,
      "mode": "base-generation",
      "output": "A. 1.5纳",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": true,
      "latency_ms": 100.0624000444077,
      "mode": "base-generation",
      "output": "A. 6纳秒\n",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 6,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": true,
      "latency_ms": 104.72279996611178,
      "mode": "base-generation",
      "output": "D. 必定返回",
      "prediction": "INVALID",
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": true,
      "latency_ms": 104.21720001613721,
      "mode": "base-generation",
      "output": "D. 返回文件名",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": true,
      "latency_ms": 102.88959997706115,
      "mode": "base-generation",
      "output": "A. 固定返回请求",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": true,
      "latency_ms": 121.15629995241761,
      "mode": "base-generation",
      "output": "A. /lab/",
      "prediction": "INVALID",
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": true,
      "latency_ms": 107.19900002004579,
      "mode": "base-generation",
      "output": "A. /lab/",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": true,
      "latency_ms": 112.16370004694909,
      "mode": "base-generation",
      "output": "A. /notes/",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": true,
      "latency_ms": 105.8933999738656,
      "mode": "base-generation",
      "output": "D. 对该文件",
      "prediction": "INVALID",
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": true,
      "latency_ms": 103.54410001309589,
      "mode": "base-generation",
      "output": "D. 假定w",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": true,
      "latency_ms": 101.99400002602488,
      "mode": "base-generation",
      "output": "D. 只修改用户",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 6,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": true,
      "latency_ms": 132.4717000243254,
      "mode": "base-generation",
      "output": "A. 页乙",
      "prediction": "INVALID",
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": true,
      "latency_ms": 101.11150000011548,
      "mode": "base-generation",
      "output": "A. 未来即将",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": true,
      "latency_ms": 99.73660000832751,
      "mode": "base-generation",
      "output": "A. 页丙",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": true,
      "latency_ms": 101.1034999974072,
      "mode": "base-generation",
      "output": "D. 所有工作集",
      "prediction": "INVALID",
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": true,
      "latency_ms": 103.3861999749206,
      "mode": "base-generation",
      "output": "D. CPU指令",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": true,
      "latency_ms": 104.53329997835681,
      "mode": "base-generation",
      "output": "D. TLB命",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": true,
      "latency_ms": 105.347000004258,
      "mode": "base-generation",
      "output": "A. 6次\nB",
      "prediction": "INVALID",
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": true,
      "latency_ms": 100.85280000930652,
      "mode": "base-generation",
      "output": "A. 4次\nB",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": true,
      "latency_ms": 101.4255000045523,
      "mode": "base-generation",
      "output": "我需要分析这个系统运行",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 6,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": true,
      "latency_ms": 102.15109999990091,
      "mode": "base-generation",
      "output": "D. 就绪态",
      "prediction": "INVALID",
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": true,
      "latency_ms": 105.9376000193879,
      "mode": "base-generation",
      "output": "A. 终止态",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": true,
      "latency_ms": 109.07930001849309,
      "mode": "base-generation",
      "output": "D. 阻塞",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": true,
      "latency_ms": 104.01439998531714,
      "mode": "base-generation",
      "output": "A. 判断r是否",
      "prediction": "INVALID",
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": true,
      "latency_ms": 104.12969999015331,
      "mode": "base-generation",
      "output": "A. 判断r是否",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": true,
      "latency_ms": 101.1579999467358,
      "mode": "base-generation",
      "output": "A. 判断r是否",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": true,
      "latency_ms": 127.57700000656769,
      "mode": "base-generation",
      "output": "A. 当前进程的",
      "prediction": "INVALID",
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": true,
      "latency_ms": 102.60079998988658,
      "mode": "base-generation",
      "output": "A. exec总是额外创建",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": true,
      "latency_ms": 104.75390002829954,
      "mode": "base-generation",
      "output": "A. 旧程序必",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 6,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": true,
      "latency_ms": 255.00710000051185,
      "mode": "base-generation",
      "output": "D. 只增加任务",
      "prediction": "INVALID",
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": true,
      "latency_ms": 135.8574999612756,
      "mode": "base-generation",
      "output": "D. 永久�",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": true,
      "latency_ms": 113.55510004796088,
      "mode": "base-generation",
      "output": "D. 只增加任务",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": true,
      "latency_ms": 103.81300002336502,
      "mode": "base-generation",
      "output": "A. 4%\nB",
      "prediction": "INVALID",
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": true,
      "latency_ms": 113.26840001856908,
      "mode": "base-generation",
      "output": "A. 4%\nB",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": true,
      "latency_ms": 107.47160000028089,
      "mode": "base-generation",
      "output": "A. 20%\nB",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": true,
      "latency_ms": 113.7122999643907,
      "mode": "base-generation",
      "output": "D. 迁移后",
      "prediction": "INVALID",
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": true,
      "latency_ms": 121.506399998907,
      "mode": "base-generation",
      "output": "D选项：文件名解析",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": true,
      "latency_ms": 105.81799998180941,
      "mode": "base-generation",
      "output": "D. 每次读取源",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 6,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": true,
      "latency_ms": 102.39740001270548,
      "mode": "base-generation",
      "output": "A. 9TB\n",
      "prediction": "INVALID",
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": true,
      "latency_ms": 100.58929998194799,
      "mode": "base-generation",
      "output": "A. 12TB\n",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": true,
      "latency_ms": 102.66959998989478,
      "mode": "base-generation",
      "output": "A. 3TB\n",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": true,
      "latency_ms": 98.54610002366826,
      "mode": "base-generation",
      "output": "D. 先无条件",
      "prediction": "INVALID",
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": true,
      "latency_ms": 100.44989996822551,
      "mode": "base-generation",
      "output": "D. 搬移",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": true,
      "latency_ms": 99.00270000798628,
      "mode": "base-generation",
      "output": "D. 只修改文件",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": true,
      "latency_ms": 102.24290000041947,
      "mode": "base-generation",
      "output": "A. 3\nB.",
      "prediction": "INVALID",
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": true,
      "latency_ms": 104.79920002399012,
      "mode": "base-generation",
      "output": "A. 12\nB.",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": true,
      "latency_ms": 100.25399998994544,
      "mode": "base-generation",
      "output": "A. 24\nB.",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 6,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": true,
      "latency_ms": 117.14619997655973,
      "mode": "base-generation",
      "output": "我需要根据给定的条件来",
      "prediction": "INVALID",
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": true,
      "latency_ms": 112.04019997967407,
      "mode": "base-generation",
      "output": "我需要分析给定的实验情",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": true,
      "latency_ms": 110.20910000661388,
      "mode": "base-generation",
      "output": "我需要解决这个问题：\n",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": true,
      "latency_ms": 134.3879000050947,
      "mode": "base-generation",
      "output": "D. 各线程互",
      "prediction": "INVALID",
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": true,
      "latency_ms": 137.8876999951899,
      "mode": "base-generation",
      "output": "A. 仅限制一个",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": true,
      "latency_ms": 126.8112999969162,
      "mode": "base-generation",
      "output": "A. 仅限制一个",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": true,
      "latency_ms": 102.1405000356026,
      "mode": "base-generation",
      "output": "D. 写线程可",
      "prediction": "INVALID",
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": true,
      "latency_ms": 103.97550003835931,
      "mode": "base-generation",
      "output": "D. 可同时持",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": true,
      "latency_ms": 120.4153000144288,
      "mode": "base-generation",
      "output": "D. 读取者持",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 6,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": true,
      "latency_ms": 100.25199997471645,
      "mode": "base-generation",
      "output": "我需要计算从2K",
      "prediction": "INVALID",
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": true,
      "latency_ms": 102.04709996469319,
      "mode": "base-generation",
      "output": "我需要分析实验情境",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": true,
      "latency_ms": 103.94010000163689,
      "mode": "base-generation",
      "output": "我需要根据给出的系统",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": true,
      "latency_ms": 104.10880000563338,
      "mode": "base-generation",
      "output": "D. 只清空",
      "prediction": "INVALID",
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": true,
      "latency_ms": 100.60969996266067,
      "mode": "base-generation",
      "output": "D. 只清空",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": true,
      "latency_ms": 102.53420000663027,
      "mode": "base-generation",
      "output": "D. 处理缺页",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": true,
      "latency_ms": 103.45840000081807,
      "mode": "base-generation",
      "output": "A. 4096字",
      "prediction": "INVALID",
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": true,
      "latency_ms": 103.04229997564107,
      "mode": "base-generation",
      "output": "A. 3288字",
      "prediction": "INVALID",
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": true,
      "latency_ms": 107.58640000130981,
      "mode": "base-generation",
      "output": "我需要根据给定的系统运行",
      "prediction": "INVALID",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 6,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 18.756299978122115,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7388149499893188,
        "B": -3.8638148307800293,
        "C": -2.2388148307800293,
        "D": -2.1763148307800293
      },
      "prediction": "A",
      "prompt_tokens": 169,
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 19.978999975137413,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2785910367965698,
        "B": -3.6535911560058594,
        "C": -2.3410911560058594,
        "D": -2.0285911560058594
      },
      "prediction": "A",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 16.684999980498105,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4558942317962646,
        "B": -3.9558942317962646,
        "C": -2.2058942317962646,
        "D": -2.0808942317962646
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 15.101799974218011,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5015298128128052,
        "B": -3.8765296936035156,
        "C": -1.5640298128128052,
        "D": -1.4390298128128052
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 15.638600045349449,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3070015907287598,
        "B": -3.8695015907287598,
        "C": -1.8695015907287598,
        "D": -1.4945015907287598
      },
      "prediction": "A",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 16.476100019644946,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3627814054489136,
        "B": -3.862781524658203,
        "C": -1.4252814054489136,
        "D": -1.8002814054489136
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 16.20859996182844,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1414660215377808,
        "B": -2.6414661407470703,
        "C": -2.7039661407470703,
        "D": -2.3914661407470703
      },
      "prediction": "A",
      "prompt_tokens": 146,
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 15.768999990541488,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.163509488105774,
        "B": -2.9135093688964844,
        "C": -2.6635093688964844,
        "D": -2.0385093688964844
      },
      "prediction": "A",
      "prompt_tokens": 154,
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 15.666700026486069,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0305612087249756,
        "B": -2.7805612087249756,
        "C": -2.7180612087249756,
        "D": -2.2805612087249756
      },
      "prediction": "A",
      "prompt_tokens": 161,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 16.47669996600598,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.863618016242981,
        "B": -3.7386178970336914,
        "C": -1.613618016242981,
        "D": -1.426118016242981
      },
      "prediction": "D",
      "prompt_tokens": 132,
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 15.94359998125583,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6618603467941284,
        "B": -3.474360466003418,
        "C": -2.286860466003418,
        "D": -1.4743603467941284
      },
      "prediction": "D",
      "prompt_tokens": 140,
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 16.2943999748677,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5569770336151123,
        "B": -3.6819770336151123,
        "C": -2.1194770336151123,
        "D": -1.6194770336151123
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 16.05619996553287,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9282013177871704,
        "B": -3.678201198577881,
        "C": -2.115701198577881,
        "D": -1.6157013177871704
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 19.93940002284944,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9068260788917542,
        "B": -3.5318260192871094,
        "C": -2.7818260192871094,
        "D": -1.7818260192871094
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 16.474400006700307,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9402862191200256,
        "B": -3.752786159515381,
        "C": -2.627786159515381,
        "D": -1.7527861595153809
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 15.63989999704063,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.804088830947876,
        "B": -3.679088830947876,
        "C": -2.491588830947876,
        "D": -1.179088830947876
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 16.27979998011142,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5078489780426025,
        "B": -3.5078489780426025,
        "C": -2.5703489780426025,
        "D": -1.4453489780426025
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 16.680200002156198,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5014162063598633,
        "B": -3.6889162063598633,
        "C": -2.5014162063598633,
        "D": -1.3764162063598633
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 16.308900027070194,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9104127883911133,
        "B": -3.8479127883911133,
        "C": -2.1604127883911133,
        "D": -1.7854127883911133
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 15.705800033174455,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.8593152165412903,
        "B": -3.1718151569366455,
        "C": -2.1718151569366455,
        "D": -2.3593151569366455
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": true,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 15.227600000798702,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.20602285861969,
        "B": -3.8935227394104004,
        "C": -1.20602285861969,
        "D": -2.2060227394104004
      },
      "prediction": "A",
      "prompt_tokens": 170,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 15.830699994694442,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4885714054107666,
        "B": -3.9260714054107666,
        "C": -2.0510714054107666,
        "D": -0.8635713458061218
      },
      "prediction": "D",
      "prompt_tokens": 149,
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 15.653399983420968,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3468248844146729,
        "B": -3.534324884414673,
        "C": -2.346824884414673,
        "D": -1.0968248844146729
      },
      "prediction": "D",
      "prompt_tokens": 157,
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 15.787499956786633,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4116288423538208,
        "B": -3.7866287231445312,
        "C": -2.0991287231445312,
        "D": -1.2866288423538208
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 24.406799988355488,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4747382402420044,
        "B": -3.412238121032715,
        "C": -2.724738121032715,
        "D": -3.162238121032715
      },
      "prediction": "A",
      "prompt_tokens": 116,
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 15.959099982865155,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.437659502029419,
        "B": -3.750159502029419,
        "C": -3.187659502029419,
        "D": -3.000159502029419
      },
      "prediction": "A",
      "prompt_tokens": 124,
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 16.812900023069233,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5093063116073608,
        "B": -3.6343064308166504,
        "C": -3.2593064308166504,
        "D": -3.0718064308166504
      },
      "prediction": "A",
      "prompt_tokens": 131,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 16.500000027008355,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7126766443252563,
        "B": -3.900176525115967,
        "C": -2.087676525115967,
        "D": -0.6501766443252563
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 16.225799976382405,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2507758140563965,
        "B": -3.8132758140563965,
        "C": -1.4382758140563965,
        "D": -1.5007758140563965
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 15.681800025049597,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5330243110656738,
        "B": -4.033024311065674,
        "C": -1.6580243110656738,
        "D": -0.9080243706703186
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 16.382400004658848,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2857911586761475,
        "B": -3.0982911586761475,
        "C": -2.0357911586761475,
        "D": -2.4732911586761475
      },
      "prediction": "A",
      "prompt_tokens": 135,
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 15.97309997305274,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1710704565048218,
        "B": -3.2960705757141113,
        "C": -2.1710705757141113,
        "D": -2.1085705757141113
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 15.918899967800826,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1316136121749878,
        "B": -3.3816137313842773,
        "C": -2.6316137313842773,
        "D": -2.1316137313842773
      },
      "prediction": "A",
      "prompt_tokens": 150,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 16.119100037030876,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3067880868911743,
        "B": -3.4942879676818848,
        "C": -1.6192880868911743,
        "D": -1.3692880868911743
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 18.13919999403879,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2018687725067139,
        "B": -3.639368772506714,
        "C": -2.139368772506714,
        "D": -1.5143687725067139
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 16.1468000151217,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.212658166885376,
        "B": -3.712658166885376,
        "C": -2.150158166885376,
        "D": -1.462658166885376
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 18.91839999007061,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4838725328445435,
        "B": -3.671372413635254,
        "C": -2.483872413635254,
        "D": -0.9213725328445435
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 19.31280002463609,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.329207181930542,
        "B": -3.829207181930542,
        "C": -2.266707181930542,
        "D": -1.204207181930542
      },
      "prediction": "D",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 20.20590001484379,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3758020401000977,
        "B": -3.8133020401000977,
        "C": -2.5008020401000977,
        "D": -1.0008020401000977
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 16.38970000203699,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1060984134674072,
        "B": -3.1685984134674072,
        "C": -2.5435984134674072,
        "D": -2.4185984134674072
      },
      "prediction": "A",
      "prompt_tokens": 120,
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 16.335599997546524,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1369292736053467,
        "B": -3.1994292736053467,
        "C": -3.1369292736053467,
        "D": -2.8244292736053467
      },
      "prediction": "A",
      "prompt_tokens": 128,
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 16.531399975065142,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.213017463684082,
        "B": -2.963017463684082,
        "C": -3.025517463684082,
        "D": -2.713017463684082
      },
      "prediction": "A",
      "prompt_tokens": 135,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 16.91390003543347,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.9645657539367676,
        "B": -3.9645657539367676,
        "C": -2.6520657539367676,
        "D": -0.7770658135414124
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 25.937300000805408,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7129545211791992,
        "B": -3.837954521179199,
        "C": -2.525454521179199,
        "D": -1.2754545211791992
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 16.95120002841577,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7756426334381104,
        "B": -4.213142395019531,
        "C": -2.5881426334381104,
        "D": -1.0256426334381104
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 16.108700016047806,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2070739269256592,
        "B": -2.019573926925659,
        "C": -2.832073926925659,
        "D": -2.207073926925659
      },
      "prediction": "A",
      "prompt_tokens": 119,
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 18.19239999167621,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3945077657699585,
        "B": -2.207007884979248,
        "C": -3.144507884979248,
        "D": -2.207007884979248
      },
      "prediction": "A",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 21.519200003240258,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2966337203979492,
        "B": -2.046633720397949,
        "C": -3.109133720397949,
        "D": -2.296633720397949
      },
      "prediction": "A",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 15.590200026053935,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7314804792404175,
        "B": -4.231480598449707,
        "C": -2.168980598449707,
        "D": -0.8564804792404175
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 16.482299950439483,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5922189950942993,
        "B": -4.21721887588501,
        "C": -2.2172188758850098,
        "D": -1.2797189950942993
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 16.48989995010197,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6239726543426514,
        "B": -4.2489728927612305,
        "C": -2.1864726543426514,
        "D": -0.9989727139472961
      },
      "prediction": "D",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 16.22489996952936,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3642312288284302,
        "B": -2.6767311096191406,
        "C": -2.2392311096191406,
        "D": -2.9892311096191406
      },
      "prediction": "A",
      "prompt_tokens": 126,
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 15.734799962956458,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1426774263381958,
        "B": -2.7051773071289062,
        "C": -2.3926773071289062,
        "D": -3.0801773071289062
      },
      "prediction": "A",
      "prompt_tokens": 134,
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 15.611400012858212,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2570452690124512,
        "B": -2.757045269012451,
        "C": -2.069545269012451,
        "D": -2.944545269012451
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 18.627700046636164,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.668100118637085,
        "B": -2.918100118637085,
        "C": -2.668100118637085,
        "D": -3.668100118637085
      },
      "prediction": "A",
      "prompt_tokens": 140,
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 17.547099967487156,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6757183074951172,
        "B": -3.363218307495117,
        "C": -3.363218307495117,
        "D": -3.613218307495117
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 16.245000006165355,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5666584968566895,
        "B": -3.3791584968566895,
        "C": -3.3166584968566895,
        "D": -3.4416584968566895
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 18.42659997055307,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.415963053703308,
        "B": -3.9784631729125977,
        "C": -2.4159631729125977,
        "D": -1.353463053703308
      },
      "prediction": "D",
      "prompt_tokens": 144,
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 25.57669999077916,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2777423858642578,
        "B": -3.840242385864258,
        "C": -2.652742385864258,
        "D": -1.6527423858642578
      },
      "prediction": "A",
      "prompt_tokens": 152,
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 17.68579997587949,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4412237405776978,
        "B": -3.878723621368408,
        "C": -2.566223621368408,
        "D": -2.003723621368408
      },
      "prediction": "A",
      "prompt_tokens": 159,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 16.63560001179576,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4803547859191895,
        "B": -3.7928547859191895,
        "C": -1.8553547859191895,
        "D": -1.2303547859191895
      },
      "prediction": "D",
      "prompt_tokens": 147,
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 16.47659996524453,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4697824716567993,
        "B": -3.9072823524475098,
        "C": -2.3447823524475098,
        "D": -1.2197824716567993
      },
      "prediction": "D",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 15.565500012598932,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5308202505111694,
        "B": -4.093320369720459,
        "C": -2.280820369720459,
        "D": -1.3433202505111694
      },
      "prediction": "D",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 17.241100023966283,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.699215292930603,
        "B": -2.6992154121398926,
        "C": -2.3242154121398926,
        "D": -2.6367154121398926
      },
      "prediction": "A",
      "prompt_tokens": 106,
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 16.005399986170232,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -2.1256120204925537,
        "B": -3.1256120204925537,
        "C": -2.8131120204925537,
        "D": -3.1881120204925537
      },
      "prediction": "A",
      "prompt_tokens": 114,
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": true,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 15.657099953386933,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7027580738067627,
        "B": -3.1402580738067627,
        "C": -2.9527580738067627,
        "D": -2.7652580738067627
      },
      "prediction": "A",
      "prompt_tokens": 121,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 15.986999962478876,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7709860801696777,
        "B": -4.645986080169678,
        "C": -1.8334860801696777,
        "D": -0.833486020565033
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 15.646799991372973,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.627732515335083,
        "B": -4.440232276916504,
        "C": -2.065232515335083,
        "D": -0.940232515335083
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 15.79400000628084,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5848921537399292,
        "B": -4.147392272949219,
        "C": -2.0848922729492188,
        "D": -1.1473921537399292
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 15.600199985783547,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5583782196044922,
        "B": -2.995878219604492,
        "C": -2.245878219604492,
        "D": -2.245878219604492
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": true,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 15.88269998319447,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6382702589035034,
        "B": -3.388270378112793,
        "C": -2.763270378112793,
        "D": -2.388270378112793
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 15.735099965240806,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7398135662078857,
        "B": -3.2398135662078857,
        "C": -2.7398135662078857,
        "D": -2.3648135662078857
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 52.70699999528006,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 44.48329994920641,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 44.92219997337088,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 44.54859998077154,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 46.875,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 45.228299975860864,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 46.31240002345294,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 45.299399993382394,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 50.94340001232922,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 45.615100010763854,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 45.367499988060445,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 46.975200006272644,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 52.346100041177124,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 45.84350000368431,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 45.487399969715625,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 44.459299999289215,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 47.076000017113984,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 46.26640002243221,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": true,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 45.697699999436736,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 47.006200009491295,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 47.381100011989474,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 46.91779997665435,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 44.78409996954724,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 45.730300014838576,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 46.78450000938028,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 46.05279996758327,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 44.798499962780625,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 50.70029996568337,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 45.88940000394359,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 44.65070000151172,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 45.397199981380254,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 46.55249998904765,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 47.380900010466576,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 45.80130003159866,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 44.838399975560606,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 48.621000023558736,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 71.78139995085075,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 48.96099999314174,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 53.28180000651628,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 61.204099969472736,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 48.330499965231866,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 47.2837999695912,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 51.04609997943044,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 56.90730002243072,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 59.3541000271216,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 46.253299980890006,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 45.07880000164732,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 45.61370000010356,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 44.84950000187382,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 55.13380002230406,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 45.31229997519404,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 45.96280003897846,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 46.78040003636852,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 47.02030000044033,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 46.35049996431917,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 44.54710002755746,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 53.96869999822229,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 48.06340002687648,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 46.029800025280565,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 45.97839998314157,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 48.852199979592115,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 46.78759997477755,
      "mode": "qkvo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 45.958500006236136,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": true,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 46.376399986911565,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 57.73679999401793,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 45.21809995640069,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 45.48329999670386,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 44.85090001253411,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 49.02020003646612,
      "mode": "qkvo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 49.022699997294694,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 44.91820000112057,
      "mode": "qkvo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 44.638500025030226,
      "mode": "qkvo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 22.689900011755526,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.444733738899231,
        "B": -1.319733738899231,
        "C": -1.194733738899231,
        "D": -1.694733738899231
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 21.664400002919137,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2318755388259888,
        "B": -1.2318755388259888,
        "C": -1.4818755388259888,
        "D": -1.7318755388259888
      },
      "prediction": "A",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 23.22740003000945,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.194632649421692,
        "B": -1.319632649421692,
        "C": -1.444632649421692,
        "D": -1.694632649421692
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 21.368900022935122,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.291561484336853,
        "B": -1.291561484336853,
        "C": -1.291561484336853,
        "D": -1.791561484336853
      },
      "prediction": "A",
      "prompt_tokens": 169,
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 21.88610000303015,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3082517385482788,
        "B": -1.3082517385482788,
        "C": -1.4332517385482788,
        "D": -1.5582517385482788
      },
      "prediction": "A",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 22.113499988336116,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1840981245040894,
        "B": -1.3090981245040894,
        "C": -1.3090981245040894,
        "D": -1.9340981245040894
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 24.22890003072098,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.315079689025879,
        "B": -1.440079689025879,
        "C": -1.190079689025879,
        "D": -1.690079689025879
      },
      "prediction": "C",
      "prompt_tokens": 146,
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 21.833300008438528,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2503228187561035,
        "B": -1.5003228187561035,
        "C": -1.2503228187561035,
        "D": -1.6253228187561035
      },
      "prediction": "A",
      "prompt_tokens": 154,
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 22.303000034298748,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.0959339141845703,
        "B": -1.3459339141845703,
        "C": -1.3459339141845703,
        "D": -1.9709339141845703
      },
      "prediction": "A",
      "prompt_tokens": 161,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 25.81990003818646,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5483938455581665,
        "B": -1.5483938455581665,
        "C": -1.0483938455581665,
        "D": -1.5483938455581665
      },
      "prediction": "C",
      "prompt_tokens": 132,
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 24.21090001007542,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3668980598449707,
        "B": -1.4293980598449707,
        "C": -1.1168980598449707,
        "D": -1.8043980598449707
      },
      "prediction": "C",
      "prompt_tokens": 140,
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 22.417799977120012,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3426599502563477,
        "B": -1.3426599502563477,
        "C": -1.3426599502563477,
        "D": -1.5926599502563477
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 23.309200012590736,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3395130634307861,
        "B": -1.4645130634307861,
        "C": -1.3395130634307861,
        "D": -1.4645130634307861
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 22.021799988579005,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2504945993423462,
        "B": -1.3754945993423462,
        "C": -1.5004945993423462,
        "D": -1.5004945993423462
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 22.63429999584332,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.306456446647644,
        "B": -1.431456446647644,
        "C": -1.431456446647644,
        "D": -1.431456446647644
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 21.512300008907914,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3861953020095825,
        "B": -1.1361953020095825,
        "C": -1.6361953020095825,
        "D": -1.5111953020095825
      },
      "prediction": "B",
      "prompt_tokens": 175,
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 22.608700033742934,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3886668682098389,
        "B": -1.2636668682098389,
        "C": -1.8886668682098389,
        "D": -1.2011668682098389
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 21.670499991159886,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2589054107666016,
        "B": -1.1339054107666016,
        "C": -1.7589054107666016,
        "D": -1.5714054107666016
      },
      "prediction": "B",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": true,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 22.6375000202097,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.411009669303894,
        "B": -1.661009669303894,
        "C": -1.161009669303894,
        "D": -1.411009669303894
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 23.90290005132556,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.416353702545166,
        "B": -1.603853702545166,
        "C": -1.103853702545166,
        "D": -1.541353702545166
      },
      "prediction": "C",
      "prompt_tokens": 163,
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 33.3837999496609,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5442042350769043,
        "B": -1.7942042350769043,
        "C": -0.9192041754722595,
        "D": -1.5442042350769043
      },
      "prediction": "C",
      "prompt_tokens": 170,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 23.346300004050136,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4743759632110596,
        "B": -1.5993759632110596,
        "C": -1.4743759632110596,
        "D": -1.0993759632110596
      },
      "prediction": "D",
      "prompt_tokens": 149,
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 21.976999996695668,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3073978424072266,
        "B": -1.4323978424072266,
        "C": -1.5573978424072266,
        "D": -1.3073978424072266
      },
      "prediction": "A",
      "prompt_tokens": 157,
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 22.031000000424683,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3633099794387817,
        "B": -1.4883099794387817,
        "C": -1.3633099794387817,
        "D": -1.3633099794387817
      },
      "prediction": "A",
      "prompt_tokens": 164,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 24.20809998875484,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.359656572341919,
        "B": -1.734656572341919,
        "C": -1.109656572341919,
        "D": -1.484656572341919
      },
      "prediction": "C",
      "prompt_tokens": 116,
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 22.713500016834587,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3875696659088135,
        "B": -1.7625696659088135,
        "C": -1.1375696659088135,
        "D": -1.3875696659088135
      },
      "prediction": "C",
      "prompt_tokens": 124,
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 22.299300006125122,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4238109588623047,
        "B": -1.6738109588623047,
        "C": -1.0488109588623047,
        "D": -1.5488109588623047
      },
      "prediction": "C",
      "prompt_tokens": 131,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 23.704699997324497,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.459144115447998,
        "B": -1.334144115447998,
        "C": -1.334144115447998,
        "D": -1.459144115447998
      },
      "prediction": "B",
      "prompt_tokens": 154,
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 22.994999948423356,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3073785305023193,
        "B": -1.5573785305023193,
        "C": -1.3073785305023193,
        "D": -1.4323785305023193
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 22.657200053799897,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3492062091827393,
        "B": -1.3492062091827393,
        "C": -1.2242062091827393,
        "D": -1.7242062091827393
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 21.538500033784658,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4051902294158936,
        "B": -1.1551902294158936,
        "C": -1.1551902294158936,
        "D": -2.1551902294158936
      },
      "prediction": "B",
      "prompt_tokens": 135,
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 30.07340000476688,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2304245233535767,
        "B": -1.2304245233535767,
        "C": -1.3554245233535767,
        "D": -1.9179245233535767
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 22.89379999274388,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2043570280075073,
        "B": -1.0793570280075073,
        "C": -1.4543570280075073,
        "D": -2.141857147216797
      },
      "prediction": "B",
      "prompt_tokens": 150,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 22.581900004297495,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3693174123764038,
        "B": -1.3693174123764038,
        "C": -1.3693174123764038,
        "D": -1.4943174123764038
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 23.28339999075979,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3196934461593628,
        "B": -1.1946934461593628,
        "C": -1.5071934461593628,
        "D": -1.6321934461593628
      },
      "prediction": "B",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 21.978799952194095,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3419854640960693,
        "B": -1.2169854640960693,
        "C": -1.3419854640960693,
        "D": -1.7794854640960693
      },
      "prediction": "B",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 25.329799973405898,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4933738708496094,
        "B": -1.4933738708496094,
        "C": -1.3683738708496094,
        "D": -1.2433738708496094
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 23.33560003899038,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.274519443511963,
        "B": -1.524519443511963,
        "C": -1.399519443511963,
        "D": -1.399519443511963
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 25.123000028543174,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2743536233901978,
        "B": -1.5243536233901978,
        "C": -1.3993536233901978,
        "D": -1.3993536233901978
      },
      "prediction": "A",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 25.607100047636777,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4187262058258057,
        "B": -1.7937262058258057,
        "C": -1.2937262058258057,
        "D": -1.1687262058258057
      },
      "prediction": "D",
      "prompt_tokens": 120,
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 32.00109995668754,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3473085165023804,
        "B": -1.7223085165023804,
        "C": -1.3473085165023804,
        "D": -1.2223085165023804
      },
      "prediction": "D",
      "prompt_tokens": 128,
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 27.512800006661564,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2424501180648804,
        "B": -1.4924501180648804,
        "C": -1.3674501180648804,
        "D": -1.4924501180648804
      },
      "prediction": "A",
      "prompt_tokens": 135,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 23.03000004030764,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5403894186019897,
        "B": -1.2903894186019897,
        "C": -1.6653894186019897,
        "D": -1.1653894186019897
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 23.58139998978004,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3091344833374023,
        "B": -1.4341344833374023,
        "C": -1.5591344833374023,
        "D": -1.3091344833374023
      },
      "prediction": "A",
      "prompt_tokens": 164,
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 25.463199999649078,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3509128093719482,
        "B": -1.3509128093719482,
        "C": -1.7259128093719482,
        "D": -1.2259128093719482
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 22.469200019259006,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.625856637954712,
        "B": -1.250856637954712,
        "C": -1.500856637954712,
        "D": -1.250856637954712
      },
      "prediction": "B",
      "prompt_tokens": 119,
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 24.881699995603412,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.591638207435608,
        "B": -1.341638207435608,
        "C": -1.466638207435608,
        "D": -1.216638207435608
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 22.279899974819273,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.591049313545227,
        "B": -1.216049313545227,
        "C": -1.466049313545227,
        "D": -1.341049313545227
      },
      "prediction": "B",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 22.201200015842915,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2784756422042847,
        "B": -1.5284756422042847,
        "C": -1.4034756422042847,
        "D": -1.4034756422042847
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 22.182899992913008,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2172958850860596,
        "B": -1.6547958850860596,
        "C": -1.5922958850860596,
        "D": -1.2172958850860596
      },
      "prediction": "A",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 26.031999965198338,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1906417608261108,
        "B": -1.4406417608261108,
        "C": -1.5031417608261108,
        "D": -1.5031417608261108
      },
      "prediction": "A",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 23.07469997322187,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6498057842254639,
        "B": -1.8998057842254639,
        "C": -0.7748058438301086,
        "D": -1.6498057842254639
      },
      "prediction": "C",
      "prompt_tokens": 126,
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 24.677300010807812,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2144237756729126,
        "B": -1.7144237756729126,
        "C": -1.0894237756729126,
        "D": -1.7144237756729126
      },
      "prediction": "C",
      "prompt_tokens": 134,
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 21.77069999743253,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3057953119277954,
        "B": -1.8057953119277954,
        "C": -0.9307953119277954,
        "D": -1.8057953119277954
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 43.23269997257739,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2272568941116333,
        "B": -1.4772568941116333,
        "C": -1.2272568941116333,
        "D": -1.7272568941116333
      },
      "prediction": "A",
      "prompt_tokens": 140,
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 22.069700004067272,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1926732063293457,
        "B": -1.4426732063293457,
        "C": -1.3176732063293457,
        "D": -1.6926732063293457
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 34.798999957274646,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2021681070327759,
        "B": -1.3271681070327759,
        "C": -1.3271681070327759,
        "D": -1.8271681070327759
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 23.15030002500862,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3067654371261597,
        "B": -1.4317654371261597,
        "C": -1.5567654371261597,
        "D": -1.3067654371261597
      },
      "prediction": "A",
      "prompt_tokens": 144,
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 22.289899992756546,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.191107153892517,
        "B": -1.316107153892517,
        "C": -1.566107153892517,
        "D": -1.566107153892517
      },
      "prediction": "A",
      "prompt_tokens": 152,
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 21.971599955577403,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2901580333709717,
        "B": -1.1651580333709717,
        "C": -1.5401580333709717,
        "D": -1.6651580333709717
      },
      "prediction": "B",
      "prompt_tokens": 159,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 27.654599980451167,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4664357900619507,
        "B": -1.3414357900619507,
        "C": -1.5914357900619507,
        "D": -1.2164357900619507
      },
      "prediction": "D",
      "prompt_tokens": 147,
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 22.963099996559322,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3735220432281494,
        "B": -1.2485220432281494,
        "C": -1.6235220432281494,
        "D": -1.3735220432281494
      },
      "prediction": "B",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 22.398200002498925,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.244354248046875,
        "B": -1.369354248046875,
        "C": -1.494354248046875,
        "D": -1.494354248046875
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": true,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 22.06859999569133,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6180280447006226,
        "B": -1.4930280447006226,
        "C": -0.9930280447006226,
        "D": -1.6180280447006226
      },
      "prediction": "C",
      "prompt_tokens": 106,
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 23.10229995055124,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.645052433013916,
        "B": -1.520052433013916,
        "C": -1.020052433013916,
        "D": -1.520052433013916
      },
      "prediction": "C",
      "prompt_tokens": 114,
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 23.821599956136197,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5321780443191528,
        "B": -1.4071780443191528,
        "C": -1.1571780443191528,
        "D": -1.5321780443191528
      },
      "prediction": "C",
      "prompt_tokens": 121,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 22.520099999383092,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5927269458770752,
        "B": -1.3427269458770752,
        "C": -1.4677269458770752,
        "D": -1.2177269458770752
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 22.6124000037089,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.508406639099121,
        "B": -1.383406639099121,
        "C": -1.633406639099121,
        "D": -1.133406639099121
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 22.9840999818407,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5650650262832642,
        "B": -1.3150650262832642,
        "C": -1.5650650262832642,
        "D": -1.1900650262832642
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 22.644199954811484,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2674148082733154,
        "B": -1.5174148082733154,
        "C": -1.1424148082733154,
        "D": -1.7674148082733154
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 22.655699984170496,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2909903526306152,
        "B": -1.5409903526306152,
        "C": -1.1659903526306152,
        "D": -1.6659903526306152
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 24.031400040257722,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2073392868041992,
        "B": -1.4573392868041992,
        "C": -1.2073392868041992,
        "D": -1.8323392868041992
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 41.805699991527945,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 41.12069995608181,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 46.1428000126034,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 42.127399996388704,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 41.45680001238361,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 43.10739994980395,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 45.326000021304935,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 43.16469997866079,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 41.18830000516027,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 42.35659999540076,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 48.972299962770194,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 47.85129998344928,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 42.469400039408356,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 41.27029998926446,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": true,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 40.571600024122745,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 40.37860000971705,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 47.355599992442876,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 41.336099966429174,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 40.00629996880889,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": true,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 41.11480002757162,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 40.227499965112656,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 40.04360001999885,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 41.76539997570217,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 40.65679997438565,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 40.75169999850914,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 40.364100015722215,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 49.33280003024265,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 39.512200048193336,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 39.25229999003932,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 51.815600018016994,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 39.80060003232211,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 42.9535000002943,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 41.43029998522252,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 77.03539996873587,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 80.08460002020001,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 39.83560000779107,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 46.8931999639608,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 39.64049997739494,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 41.15260002436116,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 42.44680004194379,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 40.343299973756075,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 41.17939999559894,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 39.67289999127388,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 42.248599987942725,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 40.57840001769364,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 49.09119999501854,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 47.57130000507459,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 41.02730000158772,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 43.04940003203228,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 42.278299981262535,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 52.698399988003075,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 43.84529998060316,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 42.3327999887988,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 40.3667000355199,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 58.21490002563223,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 41.68470000149682,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 41.20529995998368,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 39.403799979481846,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 39.55849999329075,
      "mode": "qo-r4-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 46.573499974329025,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 39.596699993126094,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 41.82270000455901,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 55.470299965236336,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 49.207900010515004,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 40.420499979518354,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 40.241300011985004,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 47.72800003411248,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 41.69510002247989,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 44.21500000171363,
      "mode": "qo-r4-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 40.28170002857223,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 40.80199997406453,
      "mode": "qo-r4-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": true,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 45.800099964253604,
      "mode": "qo-r4-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 21.337100013624877,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7359288930892944,
        "B": -1.3609288930892944,
        "C": -1.1109288930892944,
        "D": -1.4859288930892944
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 21.821899979840964,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4094688892364502,
        "B": -1.2219688892364502,
        "C": -1.4094688892364502,
        "D": -1.5969688892364502
      },
      "prediction": "B",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 20.07279999088496,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.367814302444458,
        "B": -1.367814302444458,
        "C": -1.367814302444458,
        "D": -1.492814302444458
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 19.296799961011857,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5752736330032349,
        "B": -1.4502736330032349,
        "C": -1.0752736330032349,
        "D": -1.5752736330032349
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 19.888399983756244,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4977377653121948,
        "B": -1.3727377653121948,
        "C": -1.2477377653121948,
        "D": -1.4977377653121948
      },
      "prediction": "C",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 19.66069999616593,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.337557315826416,
        "B": -1.462557315826416,
        "C": -1.087557315826416,
        "D": -1.837557315826416
      },
      "prediction": "C",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 20.444100024178624,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2000629901885986,
        "B": -1.0750629901885986,
        "C": -1.5750629901885986,
        "D": -1.9500629901885986
      },
      "prediction": "B",
      "prompt_tokens": 146,
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 19.78649996453896,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.1601506471633911,
        "B": -1.1601506471633911,
        "C": -1.5351506471633911,
        "D": -1.9101506471633911
      },
      "prediction": "A",
      "prompt_tokens": 154,
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 20.10530000552535,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.057834506034851,
        "B": -1.057834506034851,
        "C": -1.682834506034851,
        "D": -2.1828346252441406
      },
      "prediction": "A",
      "prompt_tokens": 161,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 19.384599989280105,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.9136018753051758,
        "B": -1.7886018753051758,
        "C": -0.788601815700531,
        "D": -1.5386018753051758
      },
      "prediction": "C",
      "prompt_tokens": 132,
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 23.69939995696768,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.641437292098999,
        "B": -1.578937292098999,
        "C": -0.9539373517036438,
        "D": -1.641437292098999
      },
      "prediction": "C",
      "prompt_tokens": 140,
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 18.950099998619407,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5732630491256714,
        "B": -1.5732630491256714,
        "C": -1.3232630491256714,
        "D": -1.1982630491256714
      },
      "prediction": "D",
      "prompt_tokens": 147,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 20.228000008501112,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3487762212753296,
        "B": -1.5987762212753296,
        "C": -1.3487762212753296,
        "D": -1.3487762212753296
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 19.234600011259317,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3029496669769287,
        "B": -1.4904496669769287,
        "C": -1.4279496669769287,
        "D": -1.4279496669769287
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": true,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 21.492699976079166,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3227155208587646,
        "B": -1.5727155208587646,
        "C": -1.5727155208587646,
        "D": -1.1977155208587646
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 19.32759996270761,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5575472116470337,
        "B": -1.2450472116470337,
        "C": -1.7450472116470337,
        "D": -1.1825472116470337
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 26.80489997146651,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5149294137954712,
        "B": -1.4524294137954712,
        "C": -1.8274294137954712,
        "D": -1.0149294137954712
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 19.60889995098114,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4051417112350464,
        "B": -1.3426417112350464,
        "C": -1.7176417112350464,
        "D": -1.2176417112350464
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 19.26820003427565,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4975565671920776,
        "B": -1.6850565671920776,
        "C": -1.6850565671920776,
        "D": -0.9350565671920776
      },
      "prediction": "D",
      "prompt_tokens": 155,
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": true,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 18.806500011123717,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4191962480545044,
        "B": -1.4191962480545044,
        "C": -1.4191962480545044,
        "D": -1.3566962480545044
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 21.10670000547543,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6462206840515137,
        "B": -1.8962206840515137,
        "C": -0.9587206840515137,
        "D": -1.3337206840515137
      },
      "prediction": "C",
      "prompt_tokens": 170,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 19.695199967827648,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4516005516052246,
        "B": -1.7016005516052246,
        "C": -1.4516005516052246,
        "D": -1.0766005516052246
      },
      "prediction": "D",
      "prompt_tokens": 149,
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 21.405800012871623,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4039658308029175,
        "B": -1.4039658308029175,
        "C": -1.5289658308029175,
        "D": -1.2789658308029175
      },
      "prediction": "D",
      "prompt_tokens": 157,
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 19.14540003053844,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4743452072143555,
        "B": -1.5993452072143555,
        "C": -1.4743452072143555,
        "D": -1.0993452072143555
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 20.060299953911453,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3127840757369995,
        "B": -1.5627840757369995,
        "C": -1.3127840757369995,
        "D": -1.4377840757369995
      },
      "prediction": "A",
      "prompt_tokens": 116,
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 18.725400033872575,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.344691276550293,
        "B": -1.594691276550293,
        "C": -1.344691276550293,
        "D": -1.344691276550293
      },
      "prediction": "A",
      "prompt_tokens": 124,
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 19.402800011448562,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3700660467147827,
        "B": -1.4950660467147827,
        "C": -1.3700660467147827,
        "D": -1.3700660467147827
      },
      "prediction": "A",
      "prompt_tokens": 131,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 18.861499964259565,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5760598182678223,
        "B": -1.5760598182678223,
        "C": -1.4510598182678223,
        "D": -1.0760598182678223
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 19.20600002631545,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.508871078491211,
        "B": -1.821371078491211,
        "C": -1.196371078491211,
        "D": -1.196371078491211
      },
      "prediction": "C",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 18.46510003088042,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6441653966903687,
        "B": -1.6441653966903687,
        "C": -1.0816653966903687,
        "D": -1.3316653966903687
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 19.19849996920675,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4510860443115234,
        "B": -1.0760860443115234,
        "C": -1.2010860443115234,
        "D": -2.2010860443115234
      },
      "prediction": "B",
      "prompt_tokens": 135,
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 20.584799989592284,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2994632720947266,
        "B": -1.2369632720947266,
        "C": -1.2994632720947266,
        "D": -1.9244632720947266
      },
      "prediction": "B",
      "prompt_tokens": 143,
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 19.25049995770678,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2113529443740845,
        "B": -1.0863529443740845,
        "C": -1.5238529443740845,
        "D": -2.023852825164795
      },
      "prediction": "B",
      "prompt_tokens": 150,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 48.206100007519126,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.538987636566162,
        "B": -1.538987636566162,
        "C": -1.226487636566162,
        "D": -1.351487636566162
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 21.22679998865351,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3664453029632568,
        "B": -1.3039453029632568,
        "C": -1.4289453029632568,
        "D": -1.5539453029632568
      },
      "prediction": "B",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 19.516200001817197,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4574663639068604,
        "B": -1.3324663639068604,
        "C": -1.2699663639068604,
        "D": -1.5824663639068604
      },
      "prediction": "C",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 20.40910004870966,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6033469438552856,
        "B": -1.4783469438552856,
        "C": -1.4783469438552856,
        "D": -1.1033469438552856
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 19.204999960493296,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3774769306182861,
        "B": -1.6274769306182861,
        "C": -1.3774769306182861,
        "D": -1.2524769306182861
      },
      "prediction": "D",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 19.31430003605783,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.477416753768921,
        "B": -1.602416753768921,
        "C": -1.477416753768921,
        "D": -1.102416753768921
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 19.396800023969263,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3075568675994873,
        "B": -1.5575568675994873,
        "C": -1.4325568675994873,
        "D": -1.3075568675994873
      },
      "prediction": "A",
      "prompt_tokens": 120,
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 20.513599971309304,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.307936191558838,
        "B": -1.557936191558838,
        "C": -1.432936191558838,
        "D": -1.307936191558838
      },
      "prediction": "A",
      "prompt_tokens": 128,
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 19.95879999594763,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2488198280334473,
        "B": -1.3738198280334473,
        "C": -1.6238198280334473,
        "D": -1.3738198280334473
      },
      "prediction": "A",
      "prompt_tokens": 135,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 19.341400009579957,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8271205425262451,
        "B": -1.5771205425262451,
        "C": -1.7021205425262451,
        "D": -0.8271204829216003
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 19.089800014626235,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7386374473571777,
        "B": -1.6761374473571777,
        "C": -1.4886374473571777,
        "D": -0.9261374473571777
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 18.64019996719435,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6203906536102295,
        "B": -1.6828906536102295,
        "C": -1.6828906536102295,
        "D": -0.8703907132148743
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 28.516200021840632,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7809686660766602,
        "B": -1.0309686660766602,
        "C": -1.9059686660766602,
        "D": -1.1559686660766602
      },
      "prediction": "B",
      "prompt_tokens": 119,
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 19.732400018256158,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8028554916381836,
        "B": -1.0528554916381836,
        "C": -1.8028554916381836,
        "D": -1.1778554916381836
      },
      "prediction": "B",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 23.032400000374764,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6978020668029785,
        "B": -1.0728020668029785,
        "C": -1.8228020668029785,
        "D": -1.1978020668029785
      },
      "prediction": "B",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 19.709999964106828,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.514350175857544,
        "B": -1.701850175857544,
        "C": -1.514350175857544,
        "D": -1.014350175857544
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 22.42240001214668,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4777297973632812,
        "B": -1.7902297973632812,
        "C": -1.6652297973632812,
        "D": -0.915229856967926
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 22.310400032438338,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3505728244781494,
        "B": -1.6630728244781494,
        "C": -1.6005728244781494,
        "D": -1.1005728244781494
      },
      "prediction": "D",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 35.85929999826476,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.87417471408844,
        "B": -1.62417471408844,
        "C": -0.8741747140884399,
        "D": -1.49917471408844
      },
      "prediction": "C",
      "prompt_tokens": 126,
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 23.87439995072782,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5075244903564453,
        "B": -1.3825244903564453,
        "C": -1.1325244903564453,
        "D": -1.6325244903564453
      },
      "prediction": "C",
      "prompt_tokens": 134,
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 19.630299997515976,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5193555355072021,
        "B": -1.5193555355072021,
        "C": -1.0193555355072021,
        "D": -1.6443555355072021
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 27.031200006604195,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.248390555381775,
        "B": -1.373390555381775,
        "C": -1.498390555381775,
        "D": -1.498390555381775
      },
      "prediction": "A",
      "prompt_tokens": 140,
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 24.593600013758987,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2825398445129395,
        "B": -1.2825398445129395,
        "C": -1.5325398445129395,
        "D": -1.5325398445129395
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 22.482300002593547,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.17853844165802,
        "B": -1.17853844165802,
        "C": -1.67853844165802,
        "D": -1.67853844165802
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 27.187900035642087,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5208663940429688,
        "B": -1.5208663940429688,
        "C": -1.4583663940429688,
        "D": -1.1458663940429688
      },
      "prediction": "D",
      "prompt_tokens": 144,
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 18.58829997945577,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.35627281665802,
        "B": -1.41877281665802,
        "C": -1.48127281665802,
        "D": -1.35627281665802
      },
      "prediction": "A",
      "prompt_tokens": 152,
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 18.481799983419478,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3735285997390747,
        "B": -1.2485285997390747,
        "C": -1.4985285997390747,
        "D": -1.4985285997390747
      },
      "prediction": "B",
      "prompt_tokens": 159,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 19.863400026224554,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5035581588745117,
        "B": -1.5035581588745117,
        "C": -1.5035581588745117,
        "D": -1.1285581588745117
      },
      "prediction": "D",
      "prompt_tokens": 147,
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 18.905599950812757,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4978241920471191,
        "B": -1.3728241920471191,
        "C": -1.4978241920471191,
        "D": -1.2478241920471191
      },
      "prediction": "D",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 19.51270003337413,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3444181680679321,
        "B": -1.4694181680679321,
        "C": -1.5944181680679321,
        "D": -1.2194181680679321
      },
      "prediction": "D",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 19.726899976376444,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7626914978027344,
        "B": -1.2626914978027344,
        "C": -1.3876914978027344,
        "D": -1.2626914978027344
      },
      "prediction": "B",
      "prompt_tokens": 106,
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 19.33039998402819,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7739940881729126,
        "B": -1.1489940881729126,
        "C": -1.2739940881729126,
        "D": -1.5239940881729126
      },
      "prediction": "B",
      "prompt_tokens": 114,
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 19.424499943852425,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7104787826538086,
        "B": -1.0854787826538086,
        "C": -1.5854787826538086,
        "D": -1.3354787826538086
      },
      "prediction": "B",
      "prompt_tokens": 121,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 19.03580001089722,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8515340089797974,
        "B": -1.7265340089797974,
        "C": -1.4765340089797974,
        "D": -0.8515340089797974
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 18.863200035411865,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.722441554069519,
        "B": -1.722441554069519,
        "C": -1.597441554069519,
        "D": -0.847441554069519
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 18.693999969400465,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7198395729064941,
        "B": -1.7198395729064941,
        "C": -1.5948395729064941,
        "D": -0.8448395729064941
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 19.91010003257543,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.33128821849823,
        "B": -1.33128821849823,
        "C": -1.20628821849823,
        "D": -1.83128821849823
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 19.44040000671521,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4262902736663818,
        "B": -1.3012902736663818,
        "C": -1.1762902736663818,
        "D": -1.8012902736663818
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": true,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 19.174399960320443,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.365415096282959,
        "B": -1.240415096282959,
        "C": -1.240415096282959,
        "D": -1.865415096282959
      },
      "prediction": "B",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 40.44489999068901,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 39.05640001175925,
      "mode": "qo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 39.03829999035224,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 38.8639000011608,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 39.66740000760183,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 39.2672999878414,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 40.07760004606098,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 40.321099979337305,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 39.632400032132864,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "token_count": 2,
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 44.39779999665916,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 41.76100000040606,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": true,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 42.87010000552982,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 43.69079996831715,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 41.651699983049184,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 46.70870001427829,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 40.52949999459088,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 39.897600014228374,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 42.42710000835359,
      "mode": "qo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "token_count": 2,
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 42.18109999783337,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 41.49959998903796,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 41.65869997814298,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 63.23440000414848,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 44.33569998946041,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 41.145000024698675,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 43.89829997671768,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 40.851600002497435,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 41.45530000096187,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "token_count": 2,
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 40.681299986317754,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 42.54920000676066,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 39.35699997236952,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 40.44749995227903,
      "mode": "qo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 41.93060001125559,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 40.33970000455156,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 40.830499958246946,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 40.41249997681007,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 40.82910000579432,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "token_count": 2,
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 45.271400013007224,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 41.07929999008775,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 40.59200000483543,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 40.7503999886103,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 41.676599998027086,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 45.815000019501895,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 41.647200006991625,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 40.90149997500703,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 41.528599977027625,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "token_count": 2,
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 41.51330003514886,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 39.80289999162778,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 43.16669999388978,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 43.19569998187944,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 42.432599992025644,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 40.91039998456836,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 47.197400010190904,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 50.036000029649585,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 69.5867000031285,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "token_count": 2,
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 43.81289996672422,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 43.670899991411716,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 43.309400032740086,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 64.62439999449998,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 42.07000002497807,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 40.522800001781434,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 41.307699983008206,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 41.91640001954511,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 57.47729999711737,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "token_count": 2,
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": true,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 41.68930003652349,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 41.22749995440245,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 47.9102999670431,
      "mode": "qo-r8-generation",
      "output": "B",
      "prediction": "B",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 42.42459998931736,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 43.8467999920249,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 42.83370001940057,
      "mode": "qo-r8-generation",
      "output": "D",
      "prediction": "D",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 44.51159999007359,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 42.99340001307428,
      "mode": "qo-r8-generation",
      "output": "C",
      "prediction": "C",
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 45.31789995962754,
      "mode": "qo-r8-generation",
      "output": "A",
      "prediction": "A",
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "token_count": 2,
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "两块必定位于不同缓存行且永久同时命中",
        "B": "两块映射到同一行，持续互相替换",
        "C": "每行16字节意味着整个缓存只能存16字节",
        "D": "地址不同就保证缓存索引不同"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v1",
      "invalid": false,
      "latency_ms": 18.433599965646863,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6507248878479004,
        "B": -1.4007248878479004,
        "C": -1.0257248878479004,
        "D": -1.6507248878479004
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "地址不同就保证缓存索引不同",
        "B": "每行16字节意味着整个缓存只能存16字节",
        "C": "两块映射到同一行，持续互相替换",
        "D": "两块必定位于不同缓存行且永久同时命中"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v2",
      "invalid": false,
      "latency_ms": 18.657199980225414,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3500117063522339,
        "B": -1.2250117063522339,
        "C": -1.4125117063522339,
        "D": -1.6625117063522339
      },
      "prediction": "B",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每行16字节意味着整个缓存只能存16字节",
        "B": "地址不同就保证缓存索引不同",
        "C": "两块必定位于不同缓存行且永久同时命中",
        "D": "两块映射到同一行，持续互相替换"
      },
      "correct": false,
      "family_id": "cpu_cache.003",
      "id": "cpu_cache.003.v3",
      "invalid": false,
      "latency_ms": 19.040399987716228,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3090708255767822,
        "B": -1.3090708255767822,
        "C": -1.4340708255767822,
        "D": -1.5590708255767822
      },
      "prediction": "A",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个直接映射缓存有8行，每行16字节。程序反复交替读字节地址0与128，两者各在不同内存块且缓存初始为空。假设无其他访问，最可能出现什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "缓存行在核心间反复转移，产生伪共享开销",
        "D": "每次写入都会自动产生一个新磁盘文件"
      },
      "correct": true,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v1",
      "invalid": false,
      "latency_ms": 18.627099983859807,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5273078680038452,
        "B": -1.4023078680038452,
        "C": -1.0273078680038452,
        "D": -1.7773078680038452
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "因为变量不同，所以绝不可能有缓存行争用",
        "B": "一致性协议必定把两个计数器数值合并",
        "C": "每次写入都会自动产生一个新磁盘文件",
        "D": "缓存行在核心间反复转移，产生伪共享开销"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v2",
      "invalid": false,
      "latency_ms": 18.923500028904527,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3410189151763916,
        "B": -1.3410189151763916,
        "C": -1.3410189151763916,
        "D": -1.5910189151763916
      },
      "prediction": "A",
      "prompt_tokens": 177,
      "question": "请分析以下实验情境。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "缓存行在核心间反复转移，产生伪共享开销",
        "B": "每次写入都会自动产生一个新磁盘文件",
        "C": "一致性协议必定把两个计数器数值合并",
        "D": "因为变量不同，所以绝不可能有缓存行争用"
      },
      "correct": false,
      "family_id": "cpu_cache.009",
      "id": "cpu_cache.009.v3",
      "invalid": false,
      "latency_ms": 18.92450003651902,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3496203422546387,
        "B": -1.3496203422546387,
        "C": -1.0996203422546387,
        "D": -1.9746203422546387
      },
      "prediction": "C",
      "prompt_tokens": 184,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n两个核心分别频繁写两个互不重叠的计数器。计数器恰好在同一缓存行，且硬件按行维持一致性。即使逻辑上不共享变量，也可能发生什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "2.5纳秒",
        "B": "1.5纳秒",
        "C": "6纳秒",
        "D": "11.5纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v1",
      "invalid": false,
      "latency_ms": 19.261599984019995,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1587615013122559,
        "B": -1.1587615013122559,
        "C": -1.5337615013122559,
        "D": -1.9087615013122559
      },
      "prediction": "A",
      "prompt_tokens": 146,
      "question": "每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1.5纳秒",
        "B": "2.5纳秒",
        "C": "11.5纳秒",
        "D": "6纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v2",
      "invalid": false,
      "latency_ms": 19.36289999866858,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1323387622833252,
        "B": -1.3823387622833252,
        "C": -1.5073387622833252,
        "D": -1.6323387622833252
      },
      "prediction": "A",
      "prompt_tokens": 154,
      "question": "请分析以下实验情境。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6纳秒",
        "B": "11.5纳秒",
        "C": "2.5纳秒",
        "D": "1.5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.012",
      "id": "cpu_cache.012.v3",
      "invalid": false,
      "latency_ms": 19.192299980204552,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.0575075149536133,
        "B": -1.1825075149536133,
        "C": -1.5575075149536133,
        "D": -2.0575075149536133
      },
      "prediction": "A",
      "prompt_tokens": 161,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n每次访问先查L1耗时1纳秒，L1未命中率为10%。未命中再查L2额外耗时5纳秒，L2对这些请求的未命中率为20%，再未命中额外访问内存50纳秒。平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "0，表示本次已到文件末尾",
        "B": "返回文件名的字符数",
        "C": "固定返回请求长度并填入新文件内容",
        "D": "必定返回负数表示硬件损坏"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v1",
      "invalid": false,
      "latency_ms": 22.31309999478981,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.7400516271591187,
        "B": -1.6775516271591187,
        "C": -0.9275516271591187,
        "D": -1.4900516271591187
      },
      "prediction": "C",
      "prompt_tokens": 132,
      "question": "一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "0，表示本次已到文件末尾",
        "C": "必定返回负数表示硬件损坏",
        "D": "返回文件名的字符数"
      },
      "correct": false,
      "family_id": "files_io.007",
      "id": "files_io.007.v2",
      "invalid": false,
      "latency_ms": 20.548800006508827,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.515572190284729,
        "B": -1.640572190284729,
        "C": -0.953072190284729,
        "D": -1.703072190284729
      },
      "prediction": "C",
      "prompt_tokens": 140,
      "question": "请分析以下实验情境。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "固定返回请求长度并填入新文件内容",
        "B": "必定返回负数表示硬件损坏",
        "C": "0，表示本次已到文件末尾",
        "D": "返回文件名的字符数"
      },
      "correct": true,
      "family_id": "files_io.007",
      "id": "files_io.007.v3",
      "invalid": false,
      "latency_ms": 22.655899985693395,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4063173532485962,
        "B": -1.5313173532485962,
        "C": -1.2813173532485962,
        "D": -1.4063173532485962
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个不再增长的普通文件已被读到末尾。进程再次用正数长度调用read且无错误，典型返回值是什么？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "/lab/run/result.txt",
        "B": "/lab/notes/result.txt",
        "C": "/notes/result.txt",
        "D": "/lab/run/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v1",
      "invalid": false,
      "latency_ms": 19.9572000419721,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2919889688491821,
        "B": -1.6669889688491821,
        "C": -1.2919889688491821,
        "D": -1.4169889688491821
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "/lab/run/notes/result.txt",
        "B": "/lab/run/result.txt",
        "C": "/lab/notes/result.txt",
        "D": "/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v2",
      "invalid": false,
      "latency_ms": 29.878799978177994,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.272341251373291,
        "B": -1.522341251373291,
        "C": -1.459841251373291,
        "D": -1.397341251373291
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "/notes/result.txt",
        "B": "/lab/run/notes/result.txt",
        "C": "/lab/run/result.txt",
        "D": "/lab/notes/result.txt"
      },
      "correct": false,
      "family_id": "files_io.008",
      "id": "files_io.008.v3",
      "invalid": false,
      "latency_ms": 19.258300017099828,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.285768747329712,
        "B": -1.535768747329712,
        "C": -1.535768747329712,
        "D": -1.285768747329712
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程当前目录为/lab/run，使用相对路径../notes/result.txt打开文件，路径各部分均存在且无符号链接。该路径解析到哪里？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "只修改用户态指针变量的名称",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "对该文件描述符调用fsync并检查返回值"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v1",
      "invalid": false,
      "latency_ms": 20.61789995059371,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4614766836166382,
        "B": -1.2739766836166382,
        "C": -1.7739766836166382,
        "D": -1.2114766836166382
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "A",
      "choices": {
        "A": "对该文件描述符调用fsync并检查返回值",
        "B": "仅查询当前CPU时间片剩余值",
        "C": "只修改用户态指针变量的名称",
        "D": "假定write成功总等同于数据已越过全部易失缓存"
      },
      "correct": false,
      "family_id": "files_io.011",
      "id": "files_io.011.v2",
      "invalid": false,
      "latency_ms": 19.205400021746755,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3970670700073242,
        "B": -1.4595670700073242,
        "C": -1.8345670700073242,
        "D": -1.0845670700073242
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅查询当前CPU时间片剩余值",
        "B": "对该文件描述符调用fsync并检查返回值",
        "C": "假定write成功总等同于数据已越过全部易失缓存",
        "D": "只修改用户态指针变量的名称"
      },
      "correct": true,
      "family_id": "files_io.011",
      "id": "files_io.011.v3",
      "invalid": false,
      "latency_ms": 19.04019998619333,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3476462364196777,
        "B": -1.2851462364196777,
        "C": -1.7851462364196777,
        "D": -1.2851462364196777
      },
      "prediction": "B",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n记录器对已存在的普通文件执行write并返回成功，数据可能仍在内核缓存。若文件系统和设备正确兑现持久化语义，下一步应调用什么来请求该文件数据同步到持久存储？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "未来即将引用的乙和甲都必须先淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v1",
      "invalid": false,
      "latency_ms": 21.150799992028624,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.454445481300354,
        "B": -1.766945481300354,
        "C": -1.516945481300354,
        "D": -1.016945481300354
      },
      "prediction": "D",
      "prompt_tokens": 155,
      "question": "三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "未来即将引用的乙和甲都必须先淘汰",
        "B": "页乙",
        "C": "页甲",
        "D": "页丙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v2",
      "invalid": false,
      "latency_ms": 18.936000007670373,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.343383550643921,
        "B": -1.530883550643921,
        "C": -1.343383550643921,
        "D": -1.405883550643921
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "请分析以下实验情境。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页丙",
        "B": "未来即将引用的乙和甲都必须先淘汰",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.003",
      "id": "page_replacement.003.v3",
      "invalid": false,
      "latency_ms": 21.476999972946942,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5877258777618408,
        "B": -1.9627258777618408,
        "C": -0.9627258777618408,
        "D": -1.3377258777618408
      },
      "prediction": "C",
      "prompt_tokens": 170,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n三页框中有甲、乙、丙。离线最优置换算法得知未来引用顺序为乙、丁、甲、乙、戊，直到任务结束都不会再用丙。现在装入新页时应优先淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "内存抖动",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "TLB命中率提高必定消除了全部磁盘等待",
        "D": "所有工作集都已充分驻留"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v1",
      "invalid": false,
      "latency_ms": 23.188300023321062,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.442314624786377,
        "B": -1.692314624786377,
        "C": -1.317314624786377,
        "D": -1.192314624786377
      },
      "prediction": "D",
      "prompt_tokens": 149,
      "question": "多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "TLB命中率提高必定消除了全部磁盘等待",
        "B": "内存抖动",
        "C": "所有工作集都已充分驻留",
        "D": "CPU指令数已降为零且任务全部完成"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v2",
      "invalid": false,
      "latency_ms": 19.028499955311418,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2800443172454834,
        "B": -1.5300443172454834,
        "C": -1.4050443172454834,
        "D": -1.4050443172454834
      },
      "prediction": "A",
      "prompt_tokens": 157,
      "question": "请分析以下实验情境。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "所有工作集都已充分驻留",
        "B": "CPU指令数已降为零且任务全部完成",
        "C": "内存抖动",
        "D": "TLB命中率提高必定消除了全部磁盘等待"
      },
      "correct": false,
      "family_id": "page_replacement.007",
      "id": "page_replacement.007.v3",
      "invalid": false,
      "latency_ms": 19.58829996874556,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3798828125,
        "B": -1.6298828125,
        "C": -1.5048828125,
        "D": -1.1298828125
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n多个进程的活跃页面总量远超物理内存。监控显示进程反复等待换入换出，CPU有效工作很少，缺页率持续很高。这最符合什么现象？",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "3次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v1",
      "invalid": false,
      "latency_ms": 19.483599986415356,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2545236349105835,
        "B": -1.6295236349105835,
        "C": -1.3795236349105835,
        "D": -1.3795236349105835
      },
      "prediction": "A",
      "prompt_tokens": 116,
      "question": "初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "4次",
        "B": "6次",
        "C": "3次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v2",
      "invalid": false,
      "latency_ms": 19.70979996258393,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2290406227111816,
        "B": -1.7290406227111816,
        "C": -1.3540406227111816,
        "D": -1.3540406227111816
      },
      "prediction": "A",
      "prompt_tokens": 124,
      "question": "请分析以下实验情境。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3次",
        "B": "4次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "page_replacement.009",
      "id": "page_replacement.009.v3",
      "invalid": false,
      "latency_ms": 23.821699956897646,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2864556312561035,
        "B": -1.6614556312561035,
        "C": -1.4114556312561035,
        "D": -1.2864556312561035
      },
      "prediction": "A",
      "prompt_tokens": 131,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n初始为空的3个页框采用FIFO，访问页号序列为2、5、2、7、8、5，命中不改变装入顺序。整个序列发生几次缺页？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "阻塞态",
        "C": "终止态，读取等待等同于退出",
        "D": "就绪态，随时可以继续完成这次读取"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v1",
      "invalid": false,
      "latency_ms": 28.91339996131137,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4969062805175781,
        "B": -1.4969062805175781,
        "C": -1.3719062805175781,
        "D": -1.2469062805175781
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "终止态，读取等待等同于退出",
        "B": "就绪态，随时可以继续完成这次读取",
        "C": "阻塞态",
        "D": "运行态，仍一直占用CPU执行用户指令"
      },
      "correct": true,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v2",
      "invalid": false,
      "latency_ms": 19.8328000260517,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3871821165084839,
        "B": -1.7621821165084839,
        "C": -1.2621821165084839,
        "D": -1.2621821165084839
      },
      "prediction": "C",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "运行态，仍一直占用CPU执行用户指令",
        "B": "终止态，读取等待等同于退出",
        "C": "就绪态，随时可以继续完成这次读取",
        "D": "阻塞态"
      },
      "correct": false,
      "family_id": "processes_threads.004",
      "id": "processes_threads.004.v3",
      "invalid": false,
      "latency_ms": 18.553300003986806,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5207550525665283,
        "B": -1.5832550525665283,
        "C": -1.1457550525665283,
        "D": -1.3957550525665283
      },
      "prediction": "C",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程进程甲执行阻塞读取，数据尚未到达，内核将甲挂起等待设备。此时甲在简化的运行、就绪、阻塞三态模型中处于哪一态？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于0"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v1",
      "invalid": false,
      "latency_ms": 19.5839999942109,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2795031070709229,
        "B": -1.1545031070709229,
        "C": -1.2795031070709229,
        "D": -2.154503107070923
      },
      "prediction": "B",
      "prompt_tokens": 135,
      "question": "单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "判断r是否等于0",
        "B": "判断父子是否得到完全相同的正数r",
        "C": "判断r是否总为负数",
        "D": "判断r是否等于可执行文件大小"
      },
      "correct": true,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v2",
      "invalid": false,
      "latency_ms": 19.293999997898936,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.183812141418457,
        "B": -1.308812141418457,
        "C": -1.371312141418457,
        "D": -1.871312141418457
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "请分析以下实验情境。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "判断r是否等于可执行文件大小",
        "B": "判断r是否等于0",
        "C": "判断父子是否得到完全相同的正数r",
        "D": "判断r是否总为负数"
      },
      "correct": false,
      "family_id": "processes_threads.005",
      "id": "processes_threads.005.v3",
      "invalid": false,
      "latency_ms": 19.171100051607937,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1478469371795654,
        "B": -1.1478469371795654,
        "C": -1.5228469371795654,
        "D": -2.0228469371795654
      },
      "prediction": "A",
      "prompt_tokens": 150,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单线程UNIX程序成功调用fork，父子进程都保存调用返回值r。忽略后续执行先后，哪个判断能让子进程选择自己的分支？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "当前进程的程序映像被替换，进程标识保持",
        "B": "旧程序必定从exec下一条语句继续执行",
        "C": "exec总是额外创建两个新进程",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v1",
      "invalid": false,
      "latency_ms": 19.60490003693849,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4450262784957886,
        "B": -1.5075262784957886,
        "C": -1.1950262784957886,
        "D": -1.5075262784957886
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "exec总是额外创建两个新进程",
        "B": "当前进程的程序映像被替换，进程标识保持",
        "C": "旧程序必定从exec下一条语句继续执行",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": false,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v2",
      "invalid": false,
      "latency_ms": 19.28190002217889,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3067725896835327,
        "B": -1.3067725896835327,
        "C": -1.4317725896835327,
        "D": -1.6192725896835327
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "旧程序必定从exec下一条语句继续执行",
        "B": "exec总是额外创建两个新进程",
        "C": "当前进程的程序映像被替换，进程标识保持",
        "D": "原进程变成磁盘上的普通文件"
      },
      "correct": true,
      "family_id": "processes_threads.006",
      "id": "processes_threads.006.v3",
      "invalid": false,
      "latency_ms": 19.130900036543608,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.386001706123352,
        "B": -1.323501706123352,
        "C": -1.261001706123352,
        "D": -1.698501706123352
      },
      "prediction": "C",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个UNIX子进程准备运行新的计算工具并成功调用exec。就进程身份和程序映像而言，哪项描述正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "随就绪等待时间增长逐步提高任务优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "等待越久越降低其优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v1",
      "invalid": false,
      "latency_ms": 22.723699978087097,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5754197835922241,
        "B": -1.5754197835922241,
        "C": -1.4504197835922241,
        "D": -1.0754197835922241
      },
      "prediction": "D",
      "prompt_tokens": 154,
      "question": "打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "随就绪等待时间增长逐步提高任务优先级",
        "C": "只增加任务的磁盘配额",
        "D": "永久禁止低优先级任务运行"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v2",
      "invalid": false,
      "latency_ms": 20.866200036834925,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3527991771697998,
        "B": -1.7277991771697998,
        "C": -1.3527991771697998,
        "D": -1.2277991771697998
      },
      "prediction": "D",
      "prompt_tokens": 162,
      "question": "请分析以下实验情境。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "等待越久越降低其优先级",
        "B": "永久禁止低优先级任务运行",
        "C": "随就绪等待时间增长逐步提高任务优先级",
        "D": "只增加任务的磁盘配额"
      },
      "correct": false,
      "family_id": "scheduling.006",
      "id": "scheduling.006.v3",
      "invalid": false,
      "latency_ms": 19.12470004754141,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3748873472213745,
        "B": -1.6248873472213745,
        "C": -1.3748873472213745,
        "D": -1.2498873472213745
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n打印转换服务按固定优先级调度CPU。持续到来的高优先级任务使一个低优先级转换任务长期就绪却得不到运行。以下哪项调度修改能直接缓解这种饥饿？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "20%",
        "D": "25%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v1",
      "invalid": false,
      "latency_ms": 19.665100029669702,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.296818494796753,
        "B": -1.796818494796753,
        "C": -1.421818494796753,
        "D": -1.171818494796753
      },
      "prediction": "D",
      "prompt_tokens": 120,
      "question": "繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4%",
        "B": "80%",
        "C": "25%",
        "D": "20%"
      },
      "correct": false,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v2",
      "invalid": false,
      "latency_ms": 20.285099977627397,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.230012059211731,
        "B": -1.730012059211731,
        "C": -1.480012059211731,
        "D": -1.230012059211731
      },
      "prediction": "A",
      "prompt_tokens": 128,
      "question": "请分析以下实验情境。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "20%",
        "B": "25%",
        "C": "80%",
        "D": "4%"
      },
      "correct": true,
      "family_id": "scheduling.009",
      "id": "scheduling.009.v3",
      "invalid": false,
      "latency_ms": 19.632300012744963,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1324903964996338,
        "B": -1.5074903964996338,
        "C": -1.6324903964996338,
        "D": -1.3824903964996338
      },
      "prediction": "A",
      "prompt_tokens": 135,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n繁忙单核反复执行相同周期，每次有效运行4毫秒后恰好发生1毫秒调度切换。忽略其他开销，长期CPU时间中切换开销占多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件名解析所需的字符数",
        "B": "每次读取源代码的编译成本",
        "C": "磁盘永久保存数据的容量",
        "D": "迁移后重新填充私有缓存的成本"
      },
      "correct": true,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v1",
      "invalid": false,
      "latency_ms": 22.05530001083389,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.7379428148269653,
        "B": -1.5504428148269653,
        "C": -1.7379428148269653,
        "D": -0.8629428148269653
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "迁移后重新填充私有缓存的成本",
        "B": "磁盘永久保存数据的容量",
        "C": "每次读取源代码的编译成本",
        "D": "文件名解析所需的字符数"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v2",
      "invalid": false,
      "latency_ms": 18.54670001193881,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5017220973968506,
        "B": -1.6892220973968506,
        "C": -1.5642220973968506,
        "D": -1.0017220973968506
      },
      "prediction": "D",
      "prompt_tokens": 164,
      "question": "请分析以下实验情境。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "磁盘永久保存数据的容量",
        "B": "迁移后重新填充私有缓存的成本",
        "C": "文件名解析所需的字符数",
        "D": "每次读取源代码的编译成本"
      },
      "correct": false,
      "family_id": "scheduling.011",
      "id": "scheduling.011.v3",
      "invalid": false,
      "latency_ms": 19.6579999756068,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5014011859893799,
        "B": -1.6889011859893799,
        "C": -1.8139011859893799,
        "D": -0.8764011859893799
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n双核机器上两核负载相近，线程甲最近一直在核心0运行，其常用数据仍在核心0私有缓存中。无其他限制时，调度器优先让甲留在核心0，主要希望减少什么成本？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9TB",
        "B": "3TB",
        "C": "6TB",
        "D": "12TB"
      },
      "correct": true,
      "family_id": "storage.004",
      "id": "storage.004.v1",
      "invalid": false,
      "latency_ms": 19.334600016009063,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6421315670013428,
        "B": -1.2671315670013428,
        "C": -1.8921315670013428,
        "D": -1.0171315670013428
      },
      "prediction": "D",
      "prompt_tokens": 119,
      "question": "用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "12TB",
        "B": "3TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v2",
      "invalid": false,
      "latency_ms": 19.011500000488013,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.708705186843872,
        "B": -1.333705186843872,
        "C": -1.833705186843872,
        "D": -0.9587052464485168
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3TB",
        "B": "12TB",
        "C": "9TB",
        "D": "6TB"
      },
      "correct": false,
      "family_id": "storage.004",
      "id": "storage.004.v3",
      "invalid": false,
      "latency_ms": 19.599499995820224,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5613360404968262,
        "B": -1.3113360404968262,
        "C": -1.8113360404968262,
        "D": -1.0613360404968262
      },
      "prediction": "D",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n用4块各3TB的同容量磁盘组建纯条带RAID0，忽略元数据、备用空间及TB换算差异。可用数据容量是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "把失效页数量写进CPU程序计数器",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "搬移有效页并更新映射，再擦除原块",
        "D": "先无条件擦除原块而丢弃所有有效页"
      },
      "correct": false,
      "family_id": "storage.008",
      "id": "storage.008.v1",
      "invalid": false,
      "latency_ms": 21.359200007282197,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.381455421447754,
        "B": -1.631455421447754,
        "C": -1.381455421447754,
        "D": -1.256455421447754
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "SSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "先无条件擦除原块而丢弃所有有效页",
        "B": "只修改文件扩展名就能使块变为空",
        "C": "把失效页数量写进CPU程序计数器",
        "D": "搬移有效页并更新映射，再擦除原块"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v2",
      "invalid": false,
      "latency_ms": 19.97060002759099,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2878262996673584,
        "B": -1.7253262996673584,
        "C": -1.5378262996673584,
        "D": -1.1628262996673584
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "搬移有效页并更新映射，再擦除原块",
        "B": "把失效页数量写进CPU程序计数器",
        "C": "先无条件擦除原块而丢弃所有有效页",
        "D": "只修改文件扩展名就能使块变为空"
      },
      "correct": true,
      "family_id": "storage.008",
      "id": "storage.008.v3",
      "invalid": false,
      "latency_ms": 19.31999996304512,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.230266809463501,
        "B": -1.605266809463501,
        "C": -1.542766809463501,
        "D": -1.292766809463501
      },
      "prediction": "A",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\nSSD要回收一个擦除块，其中仍有少量有效页，其余页已经失效。为保留有效数据并得到可复用空块，应先做什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "三分之一",
        "B": "3",
        "C": "24",
        "D": "12"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v1",
      "invalid": false,
      "latency_ms": 21.11309999600053,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5947840213775635,
        "B": -1.7197840213775635,
        "C": -0.9697840213775635,
        "D": -1.4697840213775635
      },
      "prediction": "C",
      "prompt_tokens": 126,
      "question": "一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12",
        "B": "24",
        "C": "3",
        "D": "三分之一"
      },
      "correct": true,
      "family_id": "storage.012",
      "id": "storage.012.v2",
      "invalid": false,
      "latency_ms": 21.354800031986088,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4085144996643066,
        "B": -1.5335144996643066,
        "C": -1.1585144996643066,
        "D": -1.5335144996643066
      },
      "prediction": "C",
      "prompt_tokens": 134,
      "question": "请分析以下实验情境。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "24",
        "B": "三分之一",
        "C": "12",
        "D": "3"
      },
      "correct": false,
      "family_id": "storage.012",
      "id": "storage.012.v3",
      "invalid": false,
      "latency_ms": 25.032299978192896,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.305649995803833,
        "B": -1.680649995803833,
        "C": -1.055649995803833,
        "D": -1.680649995803833
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一次SSD观测窗口中，主机累计写入6GB，控制器实际向闪存编程18GB，包含搬移有效页。按物理写入量除以主机写入量定义，写放大是多少？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5",
        "B": "10",
        "C": "1",
        "D": "0"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v1",
      "invalid": false,
      "latency_ms": 19.57919995766133,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3382220268249512,
        "B": -1.4632220268249512,
        "C": -1.3382220268249512,
        "D": -1.4632220268249512
      },
      "prediction": "A",
      "prompt_tokens": 140,
      "question": "一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "1",
        "B": "5",
        "C": "0",
        "D": "10"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v2",
      "invalid": false,
      "latency_ms": 21.17929997621104,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2494771480560303,
        "B": -1.4994771480560303,
        "C": -1.4994771480560303,
        "D": -1.3744771480560303
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "请分析以下实验情境。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "1",
        "B": "10",
        "C": "5",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.004",
      "id": "synchronization_deadlock.004.v3",
      "invalid": false,
      "latency_ms": 19.98689997708425,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1605578660964966,
        "B": -1.4105578660964966,
        "C": -1.5355578660964966,
        "D": -1.5355578660964966
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个连接池有5个连接，初始时全部空闲。要求最多允许5个线程同时使用连接，并且有足够请求时能充分使用全部5个连接。每次使用前执行一次计数信号量wait，结束后执行一次post，且所有线程都遵守。初始信号量应设为多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "B",
      "choices": {
        "A": "初值无限大的连接池信号量",
        "B": "参与者数量为4的屏障",
        "C": "仅限制一个线程写日志的文件偏移",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v1",
      "invalid": false,
      "latency_ms": 30.031800037249923,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3919626474380493,
        "B": -1.5169626474380493,
        "C": -1.5169626474380493,
        "D": -1.2044626474380493
      },
      "prediction": "D",
      "prompt_tokens": 144,
      "question": "四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "初值无限大的连接池信号量",
        "C": "参与者数量为4的屏障",
        "D": "各线程互不关联的本地标志"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v2",
      "invalid": false,
      "latency_ms": 28.799800027627498,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2370396852493286,
        "B": -1.4870396852493286,
        "C": -1.5495396852493286,
        "D": -1.3620396852493286
      },
      "prediction": "A",
      "prompt_tokens": 152,
      "question": "请分析以下实验情境。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "仅限制一个线程写日志的文件偏移",
        "B": "各线程互不关联的本地标志",
        "C": "初值无限大的连接池信号量",
        "D": "参与者数量为4的屏障"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.011",
      "id": "synchronization_deadlock.011.v3",
      "invalid": false,
      "latency_ms": 19.092699978500605,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.296793818473816,
        "B": -1.296793818473816,
        "C": -1.546793818473816,
        "D": -1.484293818473816
      },
      "prediction": "A",
      "prompt_tokens": 159,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n四个工作线程分阶段处理矩阵。下一阶段必须等全部线程完成本阶段，且每个线程每阶段都会到达同步点。哪种原语直接表达这一要求？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "读锁必定要求所有读取者串行",
        "B": "读取者持读锁时可任意修改索引",
        "C": "可同时持读锁访问",
        "D": "写线程可忽略锁同时覆盖读取中的数据"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v1",
      "invalid": false,
      "latency_ms": 18.948699987959117,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.359371542930603,
        "B": -1.484371542930603,
        "C": -1.734371542930603,
        "D": -1.109371542930603
      },
      "prediction": "D",
      "prompt_tokens": 147,
      "question": "索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "读取者持读锁时可任意修改索引",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "可同时持读锁访问"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v2",
      "invalid": false,
      "latency_ms": 18.569800013210624,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4025436639785767,
        "B": -1.4025436639785767,
        "C": -1.7150436639785767,
        "D": -1.1525436639785767
      },
      "prediction": "D",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "可同时持读锁访问",
        "B": "写线程可忽略锁同时覆盖读取中的数据",
        "C": "读锁必定要求所有读取者串行",
        "D": "读取者持读锁时可任意修改索引"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.012",
      "id": "synchronization_deadlock.012.v3",
      "invalid": false,
      "latency_ms": 19.367899978533387,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2541232109069824,
        "B": -1.5041232109069824,
        "C": -1.6291232109069824,
        "D": -1.2541232109069824
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n索引结构已用同一把读写锁保护，所有读取者都只读，更新者持写锁。没有写线程持锁或等待策略限制时，多个读取者可怎样访问？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10位",
        "B": "2位",
        "C": "11位",
        "D": "12位"
      },
      "correct": true,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v1",
      "invalid": false,
      "latency_ms": 20.790699985809624,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6307917833328247,
        "B": -1.5057917833328247,
        "C": -1.2557917833328247,
        "D": -1.2557917833328247
      },
      "prediction": "C",
      "prompt_tokens": 106,
      "question": "一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "12位",
        "B": "10位",
        "C": "2位",
        "D": "11位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v2",
      "invalid": false,
      "latency_ms": 19.401300000026822,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.674745798110962,
        "B": -1.549745798110962,
        "C": -1.112245798110962,
        "D": -1.362245798110962
      },
      "prediction": "C",
      "prompt_tokens": 114,
      "question": "请分析以下实验情境。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "11位",
        "B": "2位",
        "C": "10位",
        "D": "12位"
      },
      "correct": false,
      "family_id": "virtual_memory.001",
      "id": "virtual_memory.001.v3",
      "invalid": false,
      "latency_ms": 20.763700013048947,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.560550332069397,
        "B": -1.310550332069397,
        "C": -1.435550332069397,
        "D": -1.310550332069397
      },
      "prediction": "B",
      "prompt_tokens": 121,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个按字节寻址的实验系统使用2KiB页面，虚拟地址写作页号与页内偏移。页内偏移需要多少二进制位？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v1",
      "invalid": false,
      "latency_ms": 19.563499954529107,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.747657299041748,
        "B": -1.747657299041748,
        "C": -1.497657299041748,
        "D": -0.8726572394371033
      },
      "prediction": "D",
      "prompt_tokens": 175,
      "question": "进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "将合法页面永久标记为不可访问后继续原指令",
        "B": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "C": "处理缺页，将页调入空闲页框，更新映射后重试访问",
        "D": "只清空TLB而永远不把数据调入"
      },
      "correct": false,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v2",
      "invalid": false,
      "latency_ms": 21.421900019049644,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.570669174194336,
        "B": -1.695669174194336,
        "C": -1.570669174194336,
        "D": -0.9456691741943359
      },
      "prediction": "D",
      "prompt_tokens": 183,
      "question": "请分析以下实验情境。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "只清空TLB而永远不把数据调入",
        "B": "将合法页面永久标记为不可访问后继续原指令",
        "C": "直接把磁盘扇区号当作CPU寄存器内容返回",
        "D": "处理缺页，将页调入空闲页框，更新映射后重试访问"
      },
      "correct": true,
      "family_id": "virtual_memory.004",
      "id": "virtual_memory.004.v3",
      "invalid": false,
      "latency_ms": 20.497299963608384,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6422696113586426,
        "B": -1.6422696113586426,
        "C": -1.6422696113586426,
        "D": -0.8922695517539978
      },
      "prediction": "D",
      "prompt_tokens": 190,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程访问一个合法、已换出到磁盘的页面，页表显示不在内存，且有空闲页框。忽略其他错误，操作系统应怎样使访问最终完成？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4096字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "3288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v1",
      "invalid": false,
      "latency_ms": 19.9070000089705,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.270453691482544,
        "B": -1.520453691482544,
        "C": -1.145453691482544,
        "D": -1.770453691482544
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3288字节",
        "B": "12288字节",
        "C": "808字节",
        "D": "4096字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v2",
      "invalid": false,
      "latency_ms": 20.845299994107336,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3223098516464233,
        "B": -1.4473098516464233,
        "C": -1.1973098516464233,
        "D": -1.6973098516464233
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4096字节",
        "B": "3288字节",
        "C": "808字节",
        "D": "12288字节"
      },
      "correct": false,
      "family_id": "virtual_memory.007",
      "id": "virtual_memory.007.v3",
      "invalid": false,
      "latency_ms": 19.87279998138547,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2606873512268066,
        "B": -1.3856873512268066,
        "C": -1.2606873512268066,
        "D": -1.7606873512268066
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n只考虑用户数据，该连续数组需要9000字节，该数据区域从页边界开始。页面大小4096字节，数据按最少页数装入且不能与其他对象共用尾页。已分配页面中未使用的字节共多少？",
      "topic": "virtual_memory"
    }
