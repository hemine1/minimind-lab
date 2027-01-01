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
| base-likelihood | Likelihood ranking of candidate answers | 120 | 60 | 30 | 25.00% | &#91;18.33, 30.85&#93;% | 25.00% | 0 | 0.00% | 17.164 | N/A | 0 |
| qkvo-r8-likelihood | Likelihood ranking of candidate answers | 120 | 60 | 30 | 25.00% | &#91;15.00, 36.67&#93;% | 25.00% | 0 | 0.00% | 29.435 | N/A | 0 |
| reference-solver | Procedure unspecified by mode label | 120 | 60 | 120 | 100.00% | &#91;100.00, 100.00&#93;% | 100.00% | 0 | 0.00% | 0.021 | N/A | 0 |

## Topic measurements

| Mode | Topic | Rows | Families | Accuracy | Invalid | Invalid rate |
| --- | --- | --- | --- | --- | --- | --- |
| base-likelihood | page&#95;replacement | 120 | 60 | 25.00% | 0 | 0.00% |
| qkvo-r8-likelihood | page&#95;replacement | 120 | 60 | 25.00% | 0 | 0.00% |
| reference-solver | page&#95;replacement | 120 | 60 | 100.00% | 0 | 0.00% |

## Paired accuracy deltas

| Mode A | Mode B | Paired rows | Families | Delta B minus A | 95% paired family CI | Improved | Regressed | Both correct | Both incorrect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base-likelihood | qkvo-r8-likelihood | 120 | 60 | +0.00 pp | &#91;-15.00, 15.83&#93; pp | 30 | 30 | 0 | 60 |
| base-likelihood | reference-solver | 120 | 60 | +75.00 pp | &#91;69.15, 81.67&#93; pp | 90 | 0 | 30 | 0 |
| qkvo-r8-likelihood | reference-solver | 120 | 60 | +75.00 pp | &#91;63.33, 85.00&#93; pp | 90 | 0 | 30 | 0 |

## Interval cautions

- base-likelihood — Intervals describe resampling uncertainty for these observed families only.
- base-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qkvo-r8-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qkvo-r8-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- reference-solver — Intervals describe resampling uncertainty for these observed families only.
- reference-solver — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.

## Prediction review

All supplied fields follow as JSON for error analysis.

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v1",
      "invalid": false,
      "latency_ms": 15.641500009223819,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2349096536636353,
        "B": -2.7349095344543457,
        "C": -1.9224096536636353,
        "D": -2.2974095344543457
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v2",
      "invalid": false,
      "latency_ms": 15.294299984816462,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3084160089492798,
        "B": -2.8084158897399902,
        "C": -1.8084160089492798,
        "D": -2.3709158897399902
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v1",
      "invalid": false,
      "latency_ms": 15.708699997048825,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.315105676651001,
        "B": -3.065105676651001,
        "C": -2.002605676651001,
        "D": -2.127605676651001
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v2",
      "invalid": false,
      "latency_ms": 16.240200027823448,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3330662250518799,
        "B": -2.95806622505188,
        "C": -2.02056622505188,
        "D": -2.20806622505188
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v1",
      "invalid": false,
      "latency_ms": 17.664099985267967,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1396305561065674,
        "B": -2.8271305561065674,
        "C": -2.0771305561065674,
        "D": -2.0771305561065674
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v2",
      "invalid": false,
      "latency_ms": 16.222499951254576,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.29047691822052,
        "B": -2.7904767990112305,
        "C": -1.79047691822052,
        "D": -2.1654767990112305
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v1",
      "invalid": false,
      "latency_ms": 18.084899988025427,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2128596305847168,
        "B": -3.025359630584717,
        "C": -2.025359630584717,
        "D": -1.8378596305847168
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "11次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v2",
      "invalid": false,
      "latency_ms": 18.287999962922186,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.110640525817871,
        "B": -2.673140525817871,
        "C": -1.985640525817871,
        "D": -2.235640525817871
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v1",
      "invalid": false,
      "latency_ms": 15.797699976246804,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.164638638496399,
        "B": -2.7896385192871094,
        "C": -1.914638638496399,
        "D": -2.1021385192871094
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v2",
      "invalid": false,
      "latency_ms": 15.350999950896949,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.32608962059021,
        "B": -2.82608962059021,
        "C": -1.95108962059021,
        "D": -1.82608962059021
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v1",
      "invalid": false,
      "latency_ms": 15.67400002386421,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1005030870437622,
        "B": -2.7880029678344727,
        "C": -2.1005029678344727,
        "D": -2.1005029678344727
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v2",
      "invalid": false,
      "latency_ms": 16.993600002024323,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2521007061004639,
        "B": -2.752100706100464,
        "C": -2.002100706100464,
        "D": -2.002100706100464
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v1",
      "invalid": false,
      "latency_ms": 16.123700013849884,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.191133975982666,
        "B": -2.878633975982666,
        "C": -1.941133975982666,
        "D": -2.128633975982666
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v2",
      "invalid": false,
      "latency_ms": 15.982199984136969,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2990341186523438,
        "B": -2.7990341186523438,
        "C": -1.9865341186523438,
        "D": -2.4240341186523438
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v1",
      "invalid": false,
      "latency_ms": 20.11300000594929,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2214953899383545,
        "B": -2.7839953899383545,
        "C": -2.0339953899383545,
        "D": -2.0964953899383545
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v2",
      "invalid": false,
      "latency_ms": 26.393799984361976,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2538185119628906,
        "B": -2.8163185119628906,
        "C": -2.0663185119628906,
        "D": -2.0038185119628906
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v1",
      "invalid": false,
      "latency_ms": 16.131400014273822,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3589743375778198,
        "B": -2.8589744567871094,
        "C": -2.0464744567871094,
        "D": -1.8589743375778198
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v2",
      "invalid": false,
      "latency_ms": 15.712700027506799,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2420289516448975,
        "B": -2.8045289516448975,
        "C": -2.0545289516448975,
        "D": -1.8670289516448975
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v1",
      "invalid": false,
      "latency_ms": 18.387600022833794,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2979785203933716,
        "B": -2.860478401184082,
        "C": -1.8604785203933716,
        "D": -2.047978401184082
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v2",
      "invalid": false,
      "latency_ms": 18.16019997932017,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.209288477897644,
        "B": -2.8342885971069336,
        "C": -1.896788477897644,
        "D": -2.0842885971069336
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v1",
      "invalid": false,
      "latency_ms": 15.88880002964288,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2782903909683228,
        "B": -2.965790271759033,
        "C": -1.9032903909683228,
        "D": -2.028290271759033
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "4次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v2",
      "invalid": false,
      "latency_ms": 16.097899992018938,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3536796569824219,
        "B": -2.978679656982422,
        "C": -2.103679656982422,
        "D": -2.228679656982422
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "14次",
        "C": "13次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v1",
      "invalid": false,
      "latency_ms": 17.682000005152076,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1476067304611206,
        "B": -2.83510684967041,
        "C": -1.9601067304611206,
        "D": -2.08510684967041
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "11次",
        "C": "12次",
        "D": "13次"
      },
      "correct": false,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v2",
      "invalid": false,
      "latency_ms": 17.904799955431372,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0701870918273926,
        "B": -2.5701870918273926,
        "C": -2.0076870918273926,
        "D": -2.1951870918273926
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v1",
      "invalid": false,
      "latency_ms": 24.63320002425462,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.191367506980896,
        "B": -2.9413676261901855,
        "C": -2.0038676261901855,
        "D": -2.0663676261901855
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v2",
      "invalid": false,
      "latency_ms": 15.873800031840801,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2737271785736084,
        "B": -3.0237271785736084,
        "C": -1.9612271785736084,
        "D": -2.1487271785736084
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "11次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v1",
      "invalid": false,
      "latency_ms": 16.03709999471903,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1681920289993286,
        "B": -2.855691909790039,
        "C": -2.105691909790039,
        "D": -1.9806920289993286
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "11次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v2",
      "invalid": false,
      "latency_ms": 15.880400023888797,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.175147294998169,
        "B": -2.862647294998169,
        "C": -2.175147294998169,
        "D": -2.112647294998169
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v1",
      "invalid": false,
      "latency_ms": 16.363300033845007,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3555984497070312,
        "B": -3.1055984497070312,
        "C": -1.9805984497070312,
        "D": -1.9805984497070312
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v2",
      "invalid": false,
      "latency_ms": 15.475999971386045,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.494313359260559,
        "B": -3.0568132400512695,
        "C": -1.994313359260559,
        "D": -2.0568132400512695
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v1",
      "invalid": false,
      "latency_ms": 16.214200004469603,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.107450246810913,
        "B": -2.919950246810913,
        "C": -2.169950246810913,
        "D": -2.044950246810913
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v2",
      "invalid": false,
      "latency_ms": 15.894300013314933,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.226739764213562,
        "B": -2.9767398834228516,
        "C": -1.976739764213562,
        "D": -2.2892398834228516
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v1",
      "invalid": false,
      "latency_ms": 17.949000000953674,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3162639141082764,
        "B": -2.8787639141082764,
        "C": -1.8162639141082764,
        "D": -2.0037639141082764
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v2",
      "invalid": false,
      "latency_ms": 24.343099968973547,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3369594812393188,
        "B": -3.0869593620300293,
        "C": -1.8369594812393188,
        "D": -2.0244593620300293
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "10次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v1",
      "invalid": false,
      "latency_ms": 26.437300024554133,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1790348291397095,
        "B": -2.86653470993042,
        "C": -2.05403470993042,
        "D": -2.05403470993042
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v2",
      "invalid": false,
      "latency_ms": 21.366500004660338,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2373175621032715,
        "B": -3.0498175621032715,
        "C": -2.0498175621032715,
        "D": -2.0498175621032715
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "11次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v1",
      "invalid": false,
      "latency_ms": 15.31400001840666,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.186177372932434,
        "B": -2.6236772537231445,
        "C": -1.998677372932434,
        "D": -2.3111772537231445
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v2",
      "invalid": false,
      "latency_ms": 15.544100024271756,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0957260131835938,
        "B": -2.5332260131835938,
        "C": -1.7832260131835938,
        "D": -2.4082260131835938
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v1",
      "invalid": false,
      "latency_ms": 16.11560001038015,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3220999240875244,
        "B": -2.8220999240875244,
        "C": -1.9470999240875244,
        "D": -2.2595999240875244
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v2",
      "invalid": false,
      "latency_ms": 15.57160000083968,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2822742462158203,
        "B": -2.9697742462158203,
        "C": -1.9072742462158203,
        "D": -2.1572742462158203
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v1",
      "invalid": false,
      "latency_ms": 29.9224000191316,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.369861364364624,
        "B": -2.932361364364624,
        "C": -2.057361364364624,
        "D": -2.182361364364624
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v2",
      "invalid": false,
      "latency_ms": 22.87759998580441,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3382134437561035,
        "B": -2.7757134437561035,
        "C": -2.0882134437561035,
        "D": -2.1507134437561035
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3次",
        "B": "5次",
        "C": "4次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v1",
      "invalid": false,
      "latency_ms": 16.10369997797534,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3133485317230225,
        "B": -3.1883485317230225,
        "C": -2.0633485317230225,
        "D": -2.0633485317230225
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4次",
        "B": "3次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v2",
      "invalid": false,
      "latency_ms": 17.488700046669692,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2748024463653564,
        "B": -3.0873024463653564,
        "C": -2.3373024463653564,
        "D": -2.0248024463653564
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v1",
      "invalid": false,
      "latency_ms": 16.067099990323186,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2209219932556152,
        "B": -2.9709219932556152,
        "C": -1.9709219932556152,
        "D": -1.8459219932556152
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "10次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v2",
      "invalid": false,
      "latency_ms": 15.58200002182275,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3027745485305786,
        "B": -2.927774429321289,
        "C": -2.052774429321289,
        "D": -1.9277745485305786
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v1",
      "invalid": false,
      "latency_ms": 15.646099986042827,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1766773462295532,
        "B": -2.7391772270202637,
        "C": -1.9266773462295532,
        "D": -2.0516772270202637
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "5次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v2",
      "invalid": false,
      "latency_ms": 16.14510000217706,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2025145292282104,
        "B": -2.8275146484375,
        "C": -1.9525145292282104,
        "D": -1.8275145292282104
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v1",
      "invalid": false,
      "latency_ms": 16.267099999822676,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2289490699768066,
        "B": -2.6664490699768066,
        "C": -1.9164490699768066,
        "D": -2.0414490699768066
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v2",
      "invalid": false,
      "latency_ms": 15.471899998374283,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3257235288619995,
        "B": -2.700723648071289,
        "C": -2.013223648071289,
        "D": -2.075723648071289
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v1",
      "invalid": false,
      "latency_ms": 17.037399986293167,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2534527778625488,
        "B": -2.878452777862549,
        "C": -2.065952777862549,
        "D": -1.8784527778625488
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v2",
      "invalid": false,
      "latency_ms": 22.81380002386868,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.282814860343933,
        "B": -2.9078149795532227,
        "C": -1.970314860343933,
        "D": -2.1578149795532227
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v1",
      "invalid": false,
      "latency_ms": 17.59679999668151,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4761654138565063,
        "B": -3.038665294647217,
        "C": -1.9136654138565063,
        "D": -2.288665294647217
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v2",
      "invalid": false,
      "latency_ms": 16.240799974184483,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.359261155128479,
        "B": -2.8592610359191895,
        "C": -1.921761155128479,
        "D": -2.2967610359191895
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v1",
      "invalid": false,
      "latency_ms": 16.595900000538677,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2887272834777832,
        "B": -2.976227283477783,
        "C": -1.8512272834777832,
        "D": -1.9762272834777832
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "13次",
        "C": "12次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v2",
      "invalid": false,
      "latency_ms": 16.114900005050004,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0911388397216797,
        "B": -2.6536388397216797,
        "C": -2.0911388397216797,
        "D": -2.1536388397216797
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v1",
      "invalid": false,
      "latency_ms": 19.27569997496903,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2221474647521973,
        "B": -2.9096474647521973,
        "C": -1.9096474647521973,
        "D": -2.0971474647521973
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v2",
      "invalid": false,
      "latency_ms": 17.416900023818016,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.311344861984253,
        "B": -2.873844861984253,
        "C": -1.998844861984253,
        "D": -2.248844861984253
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v1",
      "invalid": false,
      "latency_ms": 16.693999990820885,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2350168228149414,
        "B": -2.9850168228149414,
        "C": -1.9225168228149414,
        "D": -1.9850168228149414
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v2",
      "invalid": false,
      "latency_ms": 16.544500016607344,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2512121200561523,
        "B": -2.8762121200561523,
        "C": -2.0012121200561523,
        "D": -2.1887121200561523
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v1",
      "invalid": false,
      "latency_ms": 18.2077000499703,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3222804069519043,
        "B": -2.8222804069519043,
        "C": -2.0722804069519043,
        "D": -1.9472804069519043
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v2",
      "invalid": false,
      "latency_ms": 17.822700028773397,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2580995559692383,
        "B": -2.7580995559692383,
        "C": -1.9455995559692383,
        "D": -2.1955995559692383
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v1",
      "invalid": false,
      "latency_ms": 16.591599967796355,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1739014387130737,
        "B": -2.8614015579223633,
        "C": -2.0489015579223633,
        "D": -2.0489015579223633
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v2",
      "invalid": false,
      "latency_ms": 15.61170001514256,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.251294493675232,
        "B": -2.9387946128845215,
        "C": -2.0637946128845215,
        "D": -1.938794493675232
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v1",
      "invalid": false,
      "latency_ms": 16.34349999949336,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2626111507415771,
        "B": -3.012611150741577,
        "C": -2.012611150741577,
        "D": -2.200111150741577
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v2",
      "invalid": false,
      "latency_ms": 15.74199995957315,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3775967359542847,
        "B": -2.877596855163574,
        "C": -2.065096855163574,
        "D": -2.190096855163574
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v1",
      "invalid": false,
      "latency_ms": 16.051099984906614,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2105751037597656,
        "B": -3.0230751037597656,
        "C": -2.0230751037597656,
        "D": -2.0230751037597656
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v2",
      "invalid": false,
      "latency_ms": 15.465200005564839,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2821877002716064,
        "B": -2.8446877002716064,
        "C": -2.0321877002716064,
        "D": -1.9696877002716064
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "3次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v1",
      "invalid": false,
      "latency_ms": 20.796800032258034,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2849602699279785,
        "B": -3.0974602699279785,
        "C": -2.2224602699279785,
        "D": -1.9099602699279785
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "4次",
        "C": "3次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v2",
      "invalid": false,
      "latency_ms": 26.211999997030944,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4167866706848145,
        "B": -2.9792866706848145,
        "C": -2.0417866706848145,
        "D": -2.2292866706848145
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v1",
      "invalid": false,
      "latency_ms": 16.98810001835227,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2670493125915527,
        "B": -2.8920493125915527,
        "C": -2.0170493125915527,
        "D": -2.0795493125915527
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v2",
      "invalid": false,
      "latency_ms": 15.809900010935962,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2734650373458862,
        "B": -2.835965156555176,
        "C": -1.9609650373458862,
        "D": -2.210965156555176
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v1",
      "invalid": false,
      "latency_ms": 15.49320004414767,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1167540550231934,
        "B": -2.6167540550231934,
        "C": -1.9917540550231934,
        "D": -2.1167540550231934
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "11次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v2",
      "invalid": false,
      "latency_ms": 15.257199993357062,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1533805131912231,
        "B": -2.7783803939819336,
        "C": -1.8408805131912231,
        "D": -2.2783803939819336
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v1",
      "invalid": false,
      "latency_ms": 26.169100019615144,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3115507364273071,
        "B": -2.9365506172180176,
        "C": -2.0615506172180176,
        "D": -1.9990507364273071
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v2",
      "invalid": false,
      "latency_ms": 25.519600021652877,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1570979356765747,
        "B": -2.719597816467285,
        "C": -1.9695979356765747,
        "D": -2.157097816467285
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "7次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v1",
      "invalid": false,
      "latency_ms": 16.07230002991855,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2088738679885864,
        "B": -2.833873748779297,
        "C": -2.021373748779297,
        "D": -2.146373748779297
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v2",
      "invalid": false,
      "latency_ms": 15.793099999427795,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.28123939037323,
        "B": -2.7187395095825195,
        "C": -1.96873939037323,
        "D": -2.2812395095825195
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v1",
      "invalid": false,
      "latency_ms": 15.419800009112805,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3187897205352783,
        "B": -2.8812897205352783,
        "C": -1.9437897205352783,
        "D": -2.1312897205352783
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v2",
      "invalid": false,
      "latency_ms": 15.150199993513525,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.381626844406128,
        "B": -2.819126844406128,
        "C": -1.944126844406128,
        "D": -2.069126844406128
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v1",
      "invalid": false,
      "latency_ms": 15.716599998995662,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2234523296356201,
        "B": -3.09845232963562,
        "C": -2.09845232963562,
        "D": -1.9734523296356201
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v2",
      "invalid": false,
      "latency_ms": 15.508099982980639,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2648448944091797,
        "B": -2.8273448944091797,
        "C": -2.0148448944091797,
        "D": -2.2648448944091797
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "4次",
        "C": "7次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v1",
      "invalid": false,
      "latency_ms": 18.128600029740483,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2490687370300293,
        "B": -2.9365687370300293,
        "C": -2.0615687370300293,
        "D": -2.0615687370300293
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v2",
      "invalid": false,
      "latency_ms": 18.885199970100075,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.219260573387146,
        "B": -3.0942606925964355,
        "C": -1.969260573387146,
        "D": -1.969260573387146
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v1",
      "invalid": false,
      "latency_ms": 15.654300048481673,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2859461307525635,
        "B": -3.0359461307525635,
        "C": -2.0359461307525635,
        "D": -2.0984461307525635
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v2",
      "invalid": false,
      "latency_ms": 16.190399997867644,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2982840538024902,
        "B": -2.9232840538024902,
        "C": -2.1107840538024902,
        "D": -2.1107840538024902
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v1",
      "invalid": false,
      "latency_ms": 15.857200021855533,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2080883979797363,
        "B": -2.8955883979797363,
        "C": -2.0830883979797363,
        "D": -2.2080883979797363
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v2",
      "invalid": false,
      "latency_ms": 15.48870000988245,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2313530445098877,
        "B": -2.9813530445098877,
        "C": -2.1063530445098877,
        "D": -2.1063530445098877
      },
      "prediction": "A",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v1",
      "invalid": false,
      "latency_ms": 16.235099988989532,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3763307332992554,
        "B": -2.938830852508545,
        "C": -1.9388307332992554,
        "D": -2.001330852508545
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v2",
      "invalid": false,
      "latency_ms": 19.224099989514798,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4688589572906494,
        "B": -2.9688589572906494,
        "C": -1.9688589572906494,
        "D": -1.9063589572906494
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v1",
      "invalid": false,
      "latency_ms": 16.88910002121702,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4270473718643188,
        "B": -2.8645472526550293,
        "C": -1.8020473718643188,
        "D": -2.2395472526550293
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v2",
      "invalid": false,
      "latency_ms": 15.67990001058206,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3756922483444214,
        "B": -2.813192367553711,
        "C": -1.9381922483444214,
        "D": -2.250692367553711
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "9次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v1",
      "invalid": false,
      "latency_ms": 15.338200028054416,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0907351970672607,
        "B": -2.7157351970672607,
        "C": -2.0907351970672607,
        "D": -1.8407351970672607
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v2",
      "invalid": false,
      "latency_ms": 15.618400007952005,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0603958368301392,
        "B": -2.6853957176208496,
        "C": -2.0603957176208496,
        "D": -2.3103957176208496
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v1",
      "invalid": false,
      "latency_ms": 15.13030001660809,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3678627014160156,
        "B": -2.9303627014160156,
        "C": -1.9303627014160156,
        "D": -2.1178627014160156
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "4次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v2",
      "invalid": false,
      "latency_ms": 16.018200025428087,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4467638731002808,
        "B": -3.0717639923095703,
        "C": -2.0092639923095703,
        "D": -2.0717639923095703
      },
      "prediction": "A",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v1",
      "invalid": false,
      "latency_ms": 15.739599999506027,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2955209016799927,
        "B": -3.045520782470703,
        "C": -2.108020782470703,
        "D": -2.108020782470703
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v2",
      "invalid": false,
      "latency_ms": 16.400299966335297,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.337975263595581,
        "B": -2.962975263595581,
        "C": -2.087975263595581,
        "D": -2.337975263595581
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v1",
      "invalid": false,
      "latency_ms": 15.524999995250255,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2885310649871826,
        "B": -2.9135310649871826,
        "C": -1.9760310649871826,
        "D": -2.1010310649871826
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v2",
      "invalid": false,
      "latency_ms": 15.09900001110509,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2676512002944946,
        "B": -2.955151081085205,
        "C": -2.017651081085205,
        "D": -2.267651081085205
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v1",
      "invalid": false,
      "latency_ms": 17.627399996854365,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.176902174949646,
        "B": -2.7394022941589355,
        "C": -2.0519022941589355,
        "D": -1.926902174949646
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v2",
      "invalid": false,
      "latency_ms": 18.193199997767806,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1614868640899658,
        "B": -2.661486864089966,
        "C": -1.9739868640899658,
        "D": -2.098986864089966
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v1",
      "invalid": false,
      "latency_ms": 15.331799979321659,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.197087049484253,
        "B": -2.947087049484253,
        "C": -2.072087049484253,
        "D": -1.947087049484253
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "6次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v2",
      "invalid": false,
      "latency_ms": 15.4812999535352,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2725858688354492,
        "B": -2.647585868835449,
        "C": -1.9600858688354492,
        "D": -2.147585868835449
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "12次",
        "C": "10次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v1",
      "invalid": false,
      "latency_ms": 15.83689998369664,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2328234910964966,
        "B": -2.795323371887207,
        "C": -2.107823371887207,
        "D": -1.7953234910964966
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "11次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v2",
      "invalid": false,
      "latency_ms": 16.372099984437227,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.174403190612793,
        "B": -2.799403190612793,
        "C": -2.111903190612793,
        "D": -2.174403190612793
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v1",
      "invalid": false,
      "latency_ms": 15.783100039698184,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2793288230895996,
        "B": -2.8418288230895996,
        "C": -1.8418288230895996,
        "D": -2.2168288230895996
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v2",
      "invalid": false,
      "latency_ms": 15.447999991010875,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3159186840057373,
        "B": -2.8784186840057373,
        "C": -2.0034186840057373,
        "D": -2.1909186840057373
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v1",
      "invalid": false,
      "latency_ms": 16.024599957745522,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3003650903701782,
        "B": -2.9253649711608887,
        "C": -1.9878650903701782,
        "D": -2.1128649711608887
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v2",
      "invalid": false,
      "latency_ms": 15.993300010450184,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2220873832702637,
        "B": -2.9095873832702637,
        "C": -1.9720873832702637,
        "D": -2.3470873832702637
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v1",
      "invalid": false,
      "latency_ms": 15.048300032503903,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.295259714126587,
        "B": -3.107759714126587,
        "C": -2.232759714126587,
        "D": -1.857759714126587
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v2",
      "invalid": false,
      "latency_ms": 15.337000018917024,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2862436771392822,
        "B": -2.8487436771392822,
        "C": -2.0362436771392822,
        "D": -2.0987436771392822
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v1",
      "invalid": false,
      "latency_ms": 16.17640000768006,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4892747402191162,
        "B": -2.926774740219116,
        "C": -2.114274740219116,
        "D": -1.9267747402191162
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "5次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v2",
      "invalid": false,
      "latency_ms": 16.06929994886741,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3604899644851685,
        "B": -2.922989845275879,
        "C": -2.110489845275879,
        "D": -2.360489845275879
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "12次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v1",
      "invalid": false,
      "latency_ms": 15.672000008635223,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.141764760017395,
        "B": -2.6417646408081055,
        "C": -2.0167646408081055,
        "D": -2.0167646408081055
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v2",
      "invalid": false,
      "latency_ms": 15.941799967549741,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0790376663208008,
        "B": -2.766537666320801,
        "C": -2.016537666320801,
        "D": -2.266537666320801
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v1",
      "invalid": false,
      "latency_ms": 15.93480003066361,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2380465269088745,
        "B": -2.988046646118164,
        "C": -2.050546646118164,
        "D": -2.050546646118164
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v2",
      "invalid": false,
      "latency_ms": 16.507300024386495,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2386490106582642,
        "B": -2.9261488914489746,
        "C": -1.9261490106582642,
        "D": -2.2386488914489746
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v1",
      "invalid": false,
      "latency_ms": 15.680600015912205,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2665756940841675,
        "B": -3.016575813293457,
        "C": -2.016575813293457,
        "D": -1.8915756940841675
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "4次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v2",
      "invalid": false,
      "latency_ms": 15.951900044456124,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.349109411239624,
        "B": -2.849109411239624,
        "C": -1.974109411239624,
        "D": -1.911609411239624
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v1",
      "invalid": false,
      "latency_ms": 27.40500000072643,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.667188048362732,
        "B": -1.542188048362732,
        "C": -0.9171880483627319,
        "D": -1.667188048362732
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v2",
      "invalid": false,
      "latency_ms": 28.297999990172684,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5199153423309326,
        "B": -1.6449153423309326,
        "C": -0.8949153423309326,
        "D": -1.7699153423309326
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v1",
      "invalid": false,
      "latency_ms": 22.72030001040548,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6661216020584106,
        "B": -1.6661216020584106,
        "C": -0.9161216020584106,
        "D": -1.5411216020584106
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v2",
      "invalid": false,
      "latency_ms": 23.188899969682097,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6412780284881592,
        "B": -1.6412780284881592,
        "C": -0.8912779688835144,
        "D": -1.6412780284881592
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v1",
      "invalid": false,
      "latency_ms": 32.86619996652007,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5936005115509033,
        "B": -1.7186005115509033,
        "C": -0.8436005115509033,
        "D": -1.7186005115509033
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v2",
      "invalid": false,
      "latency_ms": 39.0315999975428,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7185554504394531,
        "B": -1.7185554504394531,
        "C": -0.8435554504394531,
        "D": -1.5935554504394531
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v1",
      "invalid": false,
      "latency_ms": 24.452800047583878,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.718192458152771,
        "B": -1.718192458152771,
        "C": -0.843192458152771,
        "D": -1.593192458152771
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "11次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v2",
      "invalid": false,
      "latency_ms": 22.936199966352433,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4763795137405396,
        "B": -1.4763795137405396,
        "C": -0.9763795137405396,
        "D": -1.8513795137405396
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "7次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v1",
      "invalid": false,
      "latency_ms": 28.622599958907813,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4485909938812256,
        "B": -1.5735909938812256,
        "C": -0.9485909938812256,
        "D": -1.8235909938812256
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v2",
      "invalid": false,
      "latency_ms": 29.43799999775365,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6410313844680786,
        "B": -1.6410313844680786,
        "C": -0.8910313844680786,
        "D": -1.6410313844680786
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v1",
      "invalid": false,
      "latency_ms": 25.555500003974885,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.469948410987854,
        "B": -1.594948410987854,
        "C": -0.969948410987854,
        "D": -1.719948410987854
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v2",
      "invalid": false,
      "latency_ms": 25.50000004703179,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6665533781051636,
        "B": -1.6665533781051636,
        "C": -0.9165533781051636,
        "D": -1.5415533781051636
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v1",
      "invalid": false,
      "latency_ms": 29.881399997975677,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.640095829963684,
        "B": -1.640095829963684,
        "C": -0.8900958299636841,
        "D": -1.640095829963684
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v2",
      "invalid": false,
      "latency_ms": 24.155699997209013,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5424230098724365,
        "B": -1.6674230098724365,
        "C": -0.9174229502677917,
        "D": -1.6674230098724365
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v1",
      "invalid": false,
      "latency_ms": 22.676400025375187,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5200912952423096,
        "B": -1.6450912952423096,
        "C": -0.8950913548469543,
        "D": -1.7700912952423096
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v2",
      "invalid": false,
      "latency_ms": 22.577300027478486,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6663939952850342,
        "B": -1.6663939952850342,
        "C": -0.9163939952850342,
        "D": -1.5413939952850342
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v1",
      "invalid": false,
      "latency_ms": 30.613599985372275,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.617621660232544,
        "B": -1.742621660232544,
        "C": -0.8676217198371887,
        "D": -1.617621660232544
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v2",
      "invalid": false,
      "latency_ms": 40.73919996153563,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5498541593551636,
        "B": -1.7998541593551636,
        "C": -0.7998541593551636,
        "D": -1.7998541593551636
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v1",
      "invalid": false,
      "latency_ms": 22.020100033842027,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7177886962890625,
        "B": -1.7177886962890625,
        "C": -0.8427886962890625,
        "D": -1.5927886962890625
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v2",
      "invalid": false,
      "latency_ms": 22.39739999640733,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6933300495147705,
        "B": -1.6933300495147705,
        "C": -0.8183301091194153,
        "D": -1.6933300495147705
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v1",
      "invalid": false,
      "latency_ms": 28.31929997773841,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5199636220932007,
        "B": -1.7699636220932007,
        "C": -0.8949636220932007,
        "D": -1.6449636220932007
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "4次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v2",
      "invalid": false,
      "latency_ms": 36.633499956224114,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7183064222335815,
        "B": -1.7183064222335815,
        "C": -0.8433064222335815,
        "D": -1.5933064222335815
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "14次",
        "C": "13次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v1",
      "invalid": false,
      "latency_ms": 24.26730003207922,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5239708423614502,
        "B": -1.8989708423614502,
        "C": -0.8989707827568054,
        "D": -1.5239708423614502
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "11次",
        "C": "12次",
        "D": "13次"
      },
      "correct": true,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v2",
      "invalid": false,
      "latency_ms": 24.61520000360906,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4229189157485962,
        "B": -1.6729189157485962,
        "C": -0.9229189157485962,
        "D": -1.7979189157485962
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v1",
      "invalid": false,
      "latency_ms": 36.722999997437,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6168172359466553,
        "B": -1.7418172359466553,
        "C": -0.8668172359466553,
        "D": -1.6168172359466553
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v2",
      "invalid": false,
      "latency_ms": 31.79979999549687,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5662078857421875,
        "B": -1.6912078857421875,
        "C": -0.9412078261375427,
        "D": -1.5662078857421875
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "11次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v1",
      "invalid": false,
      "latency_ms": 28.86190003482625,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4005215167999268,
        "B": -1.7755215167999268,
        "C": -0.900521457195282,
        "D": -1.7755215167999268
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "11次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v2",
      "invalid": false,
      "latency_ms": 40.91569996671751,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4235955476760864,
        "B": -1.5485955476760864,
        "C": -1.0485955476760864,
        "D": -1.6735955476760864
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v1",
      "invalid": false,
      "latency_ms": 31.352700025308877,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.617635726928711,
        "B": -1.742635726928711,
        "C": -0.8676357269287109,
        "D": -1.617635726928711
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v2",
      "invalid": false,
      "latency_ms": 26.29580005304888,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5915679931640625,
        "B": -1.5915679931640625,
        "C": -0.9665679931640625,
        "D": -1.5915679931640625
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v1",
      "invalid": false,
      "latency_ms": 33.29009999288246,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4936171770095825,
        "B": -1.6186171770095825,
        "C": -0.9936171770095825,
        "D": -1.6186171770095825
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v2",
      "invalid": false,
      "latency_ms": 30.853900010697544,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6659996509552002,
        "B": -1.6659996509552002,
        "C": -0.915999710559845,
        "D": -1.5409996509552002
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v1",
      "invalid": false,
      "latency_ms": 35.15979996882379,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.61830735206604,
        "B": -1.74330735206604,
        "C": -0.8683074116706848,
        "D": -1.61830735206604
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v2",
      "invalid": false,
      "latency_ms": 30.901000020094216,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6171241998672485,
        "B": -1.7421241998672485,
        "C": -0.8671241998672485,
        "D": -1.6171241998672485
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "10次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v1",
      "invalid": false,
      "latency_ms": 30.681900039780885,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5722588300704956,
        "B": -1.6972588300704956,
        "C": -0.8222588300704956,
        "D": -1.8222588300704956
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v2",
      "invalid": false,
      "latency_ms": 31.3608999713324,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6170644760131836,
        "B": -1.7420644760131836,
        "C": -0.8670644760131836,
        "D": -1.6170644760131836
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "11次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v1",
      "invalid": false,
      "latency_ms": 39.25620001973584,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4230538606643677,
        "B": -1.6730538606643677,
        "C": -0.9230538606643677,
        "D": -1.7980538606643677
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v2",
      "invalid": false,
      "latency_ms": 27.20049995696172,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4763143062591553,
        "B": -1.4763143062591553,
        "C": -0.9763142466545105,
        "D": -1.8513143062591553
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v1",
      "invalid": false,
      "latency_ms": 31.699899991508573,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.618023157119751,
        "B": -1.618023157119751,
        "C": -0.8680232167243958,
        "D": -1.743023157119751
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v2",
      "invalid": false,
      "latency_ms": 27.441899990662932,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6659586429595947,
        "B": -1.6659586429595947,
        "C": -0.9159587025642395,
        "D": -1.5409586429595947
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v1",
      "invalid": false,
      "latency_ms": 23.825999989639968,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6402745246887207,
        "B": -1.6402745246887207,
        "C": -0.8902745246887207,
        "D": -1.6402745246887207
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v2",
      "invalid": false,
      "latency_ms": 22.86259998800233,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5191363096237183,
        "B": -1.5191363096237183,
        "C": -1.0191363096237183,
        "D": -1.6441363096237183
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3次",
        "B": "5次",
        "C": "4次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v1",
      "invalid": false,
      "latency_ms": 31.57729998929426,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.616758108139038,
        "B": -1.741758108139038,
        "C": -0.8667581081390381,
        "D": -1.616758108139038
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4次",
        "B": "3次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v2",
      "invalid": false,
      "latency_ms": 25.921499996911734,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5653407573699951,
        "B": -1.6903407573699951,
        "C": -0.9403407573699951,
        "D": -1.5653407573699951
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v1",
      "invalid": false,
      "latency_ms": 34.82190001523122,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5409560203552246,
        "B": -1.6659560203552246,
        "C": -0.9159560203552246,
        "D": -1.6659560203552246
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "10次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v2",
      "invalid": false,
      "latency_ms": 28.392700012773275,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.8213285207748413,
        "B": -1.6963285207748413,
        "C": -0.8213285207748413,
        "D": -1.5713285207748413
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v1",
      "invalid": false,
      "latency_ms": 26.041199977044016,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4698476791381836,
        "B": -1.5948476791381836,
        "C": -0.9698476195335388,
        "D": -1.7198476791381836
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "5次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v2",
      "invalid": false,
      "latency_ms": 25.988199980929494,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5444637537002563,
        "B": -1.5444637537002563,
        "C": -1.0444637537002563,
        "D": -1.5444637537002563
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v1",
      "invalid": false,
      "latency_ms": 25.673000025562942,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4702141284942627,
        "B": -1.5952141284942627,
        "C": -0.9702141284942627,
        "D": -1.7202141284942627
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v2",
      "invalid": false,
      "latency_ms": 24.882800003979355,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.640984296798706,
        "B": -1.640984296798706,
        "C": -0.8909843564033508,
        "D": -1.640984296798706
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v1",
      "invalid": false,
      "latency_ms": 28.327200037892908,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6173336505889893,
        "B": -1.6173336505889893,
        "C": -0.8673336505889893,
        "D": -1.7423336505889893
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v2",
      "invalid": false,
      "latency_ms": 28.238700004294515,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6663472652435303,
        "B": -1.6663472652435303,
        "C": -0.9163472652435303,
        "D": -1.5413472652435303
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v1",
      "invalid": false,
      "latency_ms": 27.10569999180734,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.640237808227539,
        "B": -1.640237808227539,
        "C": -0.8902378082275391,
        "D": -1.640237808227539
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v2",
      "invalid": false,
      "latency_ms": 24.441400018986315,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.641525149345398,
        "B": -1.641525149345398,
        "C": -0.891525149345398,
        "D": -1.641525149345398
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v1",
      "invalid": false,
      "latency_ms": 27.212100045289844,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5518362522125244,
        "B": -1.9268362522125244,
        "C": -0.8018361926078796,
        "D": -1.6768362522125244
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "13次",
        "C": "12次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v2",
      "invalid": false,
      "latency_ms": 36.5363999735564,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4228546619415283,
        "B": -1.6728546619415283,
        "C": -0.9228546619415283,
        "D": -1.7978546619415283
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v1",
      "invalid": false,
      "latency_ms": 47.16499999631196,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7448766231536865,
        "B": -1.7448766231536865,
        "C": -0.8698765635490417,
        "D": -1.4948766231536865
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v2",
      "invalid": false,
      "latency_ms": 52.468699985183775,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.542306661605835,
        "B": -1.667306661605835,
        "C": -0.9173067212104797,
        "D": -1.667306661605835
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v1",
      "invalid": false,
      "latency_ms": 29.836200003046542,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6966440677642822,
        "B": -1.8216440677642822,
        "C": -0.8216440677642822,
        "D": -1.5716440677642822
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v2",
      "invalid": false,
      "latency_ms": 27.496499998960644,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6180384159088135,
        "B": -1.6180384159088135,
        "C": -0.8680383563041687,
        "D": -1.7430384159088135
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v1",
      "invalid": false,
      "latency_ms": 28.103299962822348,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6407511234283447,
        "B": -1.6407511234283447,
        "C": -0.8907511234283447,
        "D": -1.6407511234283447
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v2",
      "invalid": false,
      "latency_ms": 26.36070002336055,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5913645029067993,
        "B": -1.5913645029067993,
        "C": -0.9663645029067993,
        "D": -1.5913645029067993
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v1",
      "invalid": false,
      "latency_ms": 27.785199985373765,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5905284881591797,
        "B": -1.5905284881591797,
        "C": -0.9655284881591797,
        "D": -1.5905284881591797
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v2",
      "invalid": false,
      "latency_ms": 34.563599969260395,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4232375621795654,
        "B": -1.6732375621795654,
        "C": -1.0482375621795654,
        "D": -1.5482375621795654
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v1",
      "invalid": false,
      "latency_ms": 35.76850000536069,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6662487983703613,
        "B": -1.6662487983703613,
        "C": -0.9162488579750061,
        "D": -1.5412487983703613
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v2",
      "invalid": false,
      "latency_ms": 36.54030000325292,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5671753883361816,
        "B": -1.5671753883361816,
        "C": -0.9421754479408264,
        "D": -1.6921753883361816
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v1",
      "invalid": false,
      "latency_ms": 33.60830002930015,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.718125343322754,
        "B": -1.718125343322754,
        "C": -0.8431253433227539,
        "D": -1.593125343322754
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v2",
      "invalid": false,
      "latency_ms": 28.419099980965257,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7185055017471313,
        "B": -1.7185055017471313,
        "C": -0.8435055017471313,
        "D": -1.5935055017471313
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "3次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v1",
      "invalid": false,
      "latency_ms": 35.8241000212729,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6179327964782715,
        "B": -1.7429327964782715,
        "C": -0.8679327368736267,
        "D": -1.6179327964782715
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "4次",
        "C": "3次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v2",
      "invalid": false,
      "latency_ms": 37.183000007644296,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6666460037231445,
        "B": -1.6666460037231445,
        "C": -0.9166460037231445,
        "D": -1.5416460037231445
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v1",
      "invalid": false,
      "latency_ms": 24.88659997470677,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5197609663009644,
        "B": -1.6447609663009644,
        "C": -0.8947609663009644,
        "D": -1.7697609663009644
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v2",
      "invalid": false,
      "latency_ms": 25.564100011251867,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6405456066131592,
        "B": -1.6405456066131592,
        "C": -0.8905456066131592,
        "D": -1.6405456066131592
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v1",
      "invalid": false,
      "latency_ms": 29.405100038275123,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5182700157165527,
        "B": -1.6432700157165527,
        "C": -0.8932700753211975,
        "D": -1.7682700157165527
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "11次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v2",
      "invalid": false,
      "latency_ms": 28.19949999684468,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6937892436981201,
        "B": -1.6937892436981201,
        "C": -0.8187892436981201,
        "D": -1.6937892436981201
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v1",
      "invalid": false,
      "latency_ms": 34.78510002605617,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6405982971191406,
        "B": -1.6405982971191406,
        "C": -0.8905982971191406,
        "D": -1.6405982971191406
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v2",
      "invalid": false,
      "latency_ms": 26.035699993371964,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5677995681762695,
        "B": -1.5677995681762695,
        "C": -0.9427996277809143,
        "D": -1.6927995681762695
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v1",
      "invalid": false,
      "latency_ms": 27.87330001592636,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6179935932159424,
        "B": -1.6179935932159424,
        "C": -0.8679935932159424,
        "D": -1.7429935932159424
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v2",
      "invalid": false,
      "latency_ms": 26.395699998829514,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5915600061416626,
        "B": -1.5915600061416626,
        "C": -0.9665600061416626,
        "D": -1.5915600061416626
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v1",
      "invalid": false,
      "latency_ms": 27.117400022689253,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6183184385299683,
        "B": -1.6183184385299683,
        "C": -0.8683184385299683,
        "D": -1.7433184385299683
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v2",
      "invalid": false,
      "latency_ms": 23.38719996623695,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5667805671691895,
        "B": -1.5667805671691895,
        "C": -0.9417805671691895,
        "D": -1.6917805671691895
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v1",
      "invalid": false,
      "latency_ms": 26.26460004830733,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6659471988677979,
        "B": -1.6659471988677979,
        "C": -0.9159472584724426,
        "D": -1.5409471988677979
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v2",
      "invalid": false,
      "latency_ms": 26.94449998671189,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4965894222259521,
        "B": -1.4965894222259521,
        "C": -0.9965894222259521,
        "D": -1.7465894222259521
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "4次",
        "C": "7次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v1",
      "invalid": false,
      "latency_ms": 29.82749999500811,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4961808919906616,
        "B": -1.7461808919906616,
        "C": -0.8711808919906616,
        "D": -1.7461808919906616
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": false,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v2",
      "invalid": false,
      "latency_ms": 38.90350001165643,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.616943120956421,
        "B": -1.741943120956421,
        "C": -0.8669431209564209,
        "D": -1.616943120956421
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v1",
      "invalid": false,
      "latency_ms": 24.343400029465556,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6168746948242188,
        "B": -1.7418746948242188,
        "C": -0.866874635219574,
        "D": -1.6168746948242188
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v2",
      "invalid": false,
      "latency_ms": 24.195200006943196,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5418260097503662,
        "B": -1.6668260097503662,
        "C": -0.9168260097503662,
        "D": -1.6668260097503662
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v1",
      "invalid": false,
      "latency_ms": 26.940600015223026,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5190719366073608,
        "B": -1.6440719366073608,
        "C": -0.8940719366073608,
        "D": -1.7690719366073608
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v2",
      "invalid": false,
      "latency_ms": 26.012899994384497,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5652061700820923,
        "B": -1.6902061700820923,
        "C": -0.9402061700820923,
        "D": -1.5652061700820923
      },
      "prediction": "C",
      "prompt_tokens": 143,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v1",
      "invalid": false,
      "latency_ms": 28.066699975170195,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6414180994033813,
        "B": -1.6414180994033813,
        "C": -0.8914180994033813,
        "D": -1.6414180994033813
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v2",
      "invalid": false,
      "latency_ms": 23.172699962742627,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7187939882278442,
        "B": -1.7187939882278442,
        "C": -0.8437939882278442,
        "D": -1.5937939882278442
      },
      "prediction": "C",
      "prompt_tokens": 141,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v1",
      "invalid": false,
      "latency_ms": 31.274700013455003,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6733295917510986,
        "B": -1.6733295917510986,
        "C": -0.7983295321464539,
        "D": -1.7983295917510986
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v2",
      "invalid": false,
      "latency_ms": 28.38139998493716,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6411972045898438,
        "B": -1.6411972045898438,
        "C": -0.8911972641944885,
        "D": -1.6411972045898438
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "9次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v1",
      "invalid": false,
      "latency_ms": 54.42180001409724,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4953867197036743,
        "B": -1.7453867197036743,
        "C": -0.8703867197036743,
        "D": -1.7453867197036743
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v2",
      "invalid": false,
      "latency_ms": 24.54429998761043,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4301023483276367,
        "B": -1.4301023483276367,
        "C": -1.0551023483276367,
        "D": -1.8051023483276367
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "4次"
      },
      "correct": false,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v1",
      "invalid": false,
      "latency_ms": 34.00909999618307,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5939826965332031,
        "B": -1.7189826965332031,
        "C": -0.8439827561378479,
        "D": -1.7189826965332031
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "4次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v2",
      "invalid": false,
      "latency_ms": 27.19770005205646,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5197396278381348,
        "B": -1.6447396278381348,
        "C": -1.0197396278381348,
        "D": -1.5197396278381348
      },
      "prediction": "C",
      "prompt_tokens": 139,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v1",
      "invalid": false,
      "latency_ms": 26.95470000617206,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6432206630706787,
        "B": -1.7682206630706787,
        "C": -0.8932206630706787,
        "D": -1.5182206630706787
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v2",
      "invalid": false,
      "latency_ms": 26.70589997433126,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.591458797454834,
        "B": -1.591458797454834,
        "C": -0.9664588570594788,
        "D": -1.591458797454834
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v1",
      "invalid": false,
      "latency_ms": 27.38169999793172,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6443644762039185,
        "B": -1.5193644762039185,
        "C": -1.0193644762039185,
        "D": -1.5193644762039185
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v2",
      "invalid": false,
      "latency_ms": 27.524899982381612,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6182410717010498,
        "B": -1.6182410717010498,
        "C": -0.8682410717010498,
        "D": -1.7432410717010498
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v1",
      "invalid": false,
      "latency_ms": 33.468800014816225,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6170625686645508,
        "B": -1.6170625686645508,
        "C": -0.8670625686645508,
        "D": -1.7420625686645508
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v2",
      "invalid": false,
      "latency_ms": 27.088900038506836,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6660003662109375,
        "B": -1.6660003662109375,
        "C": -0.9160003662109375,
        "D": -1.5410003662109375
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v1",
      "invalid": false,
      "latency_ms": 30.68240004358813,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5187146663665771,
        "B": -1.7687146663665771,
        "C": -0.8937146663665771,
        "D": -1.6437146663665771
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "6次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v2",
      "invalid": false,
      "latency_ms": 30.866899993270636,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5909247398376465,
        "B": -1.5909247398376465,
        "C": -0.9659246802330017,
        "D": -1.5909247398376465
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "12次",
        "C": "10次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v1",
      "invalid": false,
      "latency_ms": 26.593699993100017,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6404688358306885,
        "B": -1.6404688358306885,
        "C": -0.8904688358306885,
        "D": -1.6404688358306885
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "11次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v2",
      "invalid": false,
      "latency_ms": 26.044300000648946,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3813387155532837,
        "B": -1.5063387155532837,
        "C": -1.1313387155532837,
        "D": -1.6313387155532837
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v1",
      "invalid": false,
      "latency_ms": 28.33120001014322,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5672600269317627,
        "B": -1.5672600269317627,
        "C": -0.9422600865364075,
        "D": -1.6922600269317627
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v2",
      "invalid": false,
      "latency_ms": 31.462299986742437,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5196516513824463,
        "B": -1.6446516513824463,
        "C": -1.0196516513824463,
        "D": -1.5196516513824463
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": false,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v1",
      "invalid": false,
      "latency_ms": 29.210600012447685,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5421950817108154,
        "B": -1.6671950817108154,
        "C": -0.9171950817108154,
        "D": -1.6671950817108154
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": false,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v2",
      "invalid": false,
      "latency_ms": 24.962799972854555,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7182193994522095,
        "B": -1.5932193994522095,
        "C": -0.8432193994522095,
        "D": -1.7182193994522095
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "5次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v1",
      "invalid": false,
      "latency_ms": 30.263699998613447,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4685231447219849,
        "B": -1.7185231447219849,
        "C": -0.9685231447219849,
        "D": -1.5935231447219849
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v2",
      "invalid": false,
      "latency_ms": 29.657699982635677,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.42388117313385,
        "B": -1.54888117313385,
        "C": -1.04888117313385,
        "D": -1.67388117313385
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v1",
      "invalid": false,
      "latency_ms": 34.487899974919856,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7683782577514648,
        "B": -1.6433782577514648,
        "C": -0.8933781981468201,
        "D": -1.5183782577514648
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "5次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v2",
      "invalid": false,
      "latency_ms": 25.84229997592047,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6484589576721191,
        "B": -1.3984589576721191,
        "C": -1.0234589576721191,
        "D": -1.6484589576721191
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "12次",
        "D": "11次"
      },
      "correct": false,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v1",
      "invalid": false,
      "latency_ms": 24.82589997816831,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4745290279388428,
        "B": -1.7245290279388428,
        "C": -0.849528968334198,
        "D": -1.8495290279388428
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": false,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v2",
      "invalid": false,
      "latency_ms": 23.641199979465455,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.452970027923584,
        "B": -1.452970027923584,
        "C": -1.077970027923584,
        "D": -1.702970027923584
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": false,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v1",
      "invalid": false,
      "latency_ms": 30.309499998111278,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5409126281738281,
        "B": -1.6659126281738281,
        "C": -0.9159126281738281,
        "D": -1.6659126281738281
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": false,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v2",
      "invalid": false,
      "latency_ms": 26.674200023990124,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7178773880004883,
        "B": -1.7178773880004883,
        "C": -0.8428773880004883,
        "D": -1.5928773880004883
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v1",
      "invalid": false,
      "latency_ms": 36.89479996683076,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5661563873291016,
        "B": -1.6911563873291016,
        "C": -0.9411563873291016,
        "D": -1.5661563873291016
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "4次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v2",
      "invalid": false,
      "latency_ms": 28.5137000028044,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5192912817001343,
        "B": -1.6442912817001343,
        "C": -1.0192912817001343,
        "D": -1.5192912817001343
      },
      "prediction": "C",
      "prompt_tokens": 149,
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v1",
      "invalid": false,
      "latency_ms": 0.016200006939470768,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.0a872db5298a52e02cf6",
      "id": "paging.0a872db5298a52e02cf6.v2",
      "invalid": false,
      "latency_ms": 0.015400000847876072,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,2,6,3,0,5,5,5,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v1",
      "invalid": false,
      "latency_ms": 0.015600002370774746,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.0e3706edb3f3b89fc2ac",
      "id": "paging.0e3706edb3f3b89fc2ac.v2",
      "invalid": false,
      "latency_ms": 0.015099998563528061,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,1,1,3,2,3,1,5,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v1",
      "invalid": false,
      "latency_ms": 0.018899969290941954,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.0fb46b63ea8fa5701514",
      "id": "paging.0fb46b63ea8fa5701514.v2",
      "invalid": false,
      "latency_ms": 0.020200037397444248,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,5,3,5,3,1,3,0,2,6,5,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v1",
      "invalid": false,
      "latency_ms": 0.02529995981603861,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "11次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.1010b5b0bd174546c73f",
      "id": "paging.1010b5b0bd174546c73f.v2",
      "invalid": false,
      "latency_ms": 0.02829998265951872,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,3,5,2,6,3,0,1,5,2,6,1,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v1",
      "invalid": false,
      "latency_ms": 0.022299995180219412,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.11addaad6d826edd8513",
      "id": "paging.11addaad6d826edd8513.v2",
      "invalid": false,
      "latency_ms": 0.0219999928958714,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,2,6,6,5,3,5,0,0,2,1,4,3,4,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v1",
      "invalid": false,
      "latency_ms": 0.022599997464567423,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.13acb566737bd2b51082",
      "id": "paging.13acb566737bd2b51082.v2",
      "invalid": false,
      "latency_ms": 0.021300045773386955,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,6,1,4,3,0,4,5,4,5,1,5,1,4,4,6]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v1",
      "invalid": false,
      "latency_ms": 0.017000013031065464,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.145f1cab673904417b2e",
      "id": "paging.145f1cab673904417b2e.v2",
      "invalid": false,
      "latency_ms": 0.017799960914999247,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,3,3,3,1,5,3,5,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v1",
      "invalid": false,
      "latency_ms": 0.025099958293139935,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.14bfc03bd00c273562f7",
      "id": "paging.14bfc03bd00c273562f7.v2",
      "invalid": false,
      "latency_ms": 0.02400000812485814,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,0,1,2,4,4,1,3,3,3,4,2,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v1",
      "invalid": false,
      "latency_ms": 0.022899999748915434,
      "mode": "reference-solver",
      "output": "FIFO faults=9",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.17f0d0100831f60e4f8a",
      "id": "paging.17f0d0100831f60e4f8a.v2",
      "invalid": false,
      "latency_ms": 0.022299995180219412,
      "mode": "reference-solver",
      "output": "FIFO faults=9",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,4,4,1,3,5,3,2,3,0,5,3,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "10次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v1",
      "invalid": false,
      "latency_ms": 0.022599997464567423,
      "mode": "reference-solver",
      "output": "LRU faults=9",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.2bfc4e63ad38ab3d2b25",
      "id": "paging.2bfc4e63ad38ab3d2b25.v2",
      "invalid": false,
      "latency_ms": 0.021899992134422064,
      "mode": "reference-solver",
      "output": "LRU faults=9",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,4,2,5,4,0,0,2,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v1",
      "invalid": false,
      "latency_ms": 0.01379998866468668,
      "mode": "reference-solver",
      "output": "FIFO faults=4",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "4次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.2c7f215d2555d324b042",
      "id": "paging.2c7f215d2555d324b042.v2",
      "invalid": false,
      "latency_ms": 0.014200049918144941,
      "mode": "reference-solver",
      "output": "LRU faults=5",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,1,2,3,3,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "14次",
        "C": "13次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v1",
      "invalid": false,
      "latency_ms": 0.02500001573935151,
      "mode": "reference-solver",
      "output": "FIFO faults=13",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "11次",
        "C": "12次",
        "D": "13次"
      },
      "correct": true,
      "family_id": "paging.30f8602318aebfdda3a9",
      "id": "paging.30f8602318aebfdda3a9.v2",
      "invalid": false,
      "latency_ms": 0.037999998312443495,
      "mode": "reference-solver",
      "output": "LRU faults=12",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,3,0,4,5,4,2,1,5,4,5,2,5,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v1",
      "invalid": false,
      "latency_ms": 0.03130000550299883,
      "mode": "reference-solver",
      "output": "FIFO faults=5",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.314999920bfb1e0c71d1",
      "id": "paging.314999920bfb1e0c71d1.v2",
      "invalid": false,
      "latency_ms": 0.03190001007169485,
      "mode": "reference-solver",
      "output": "LRU faults=4",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,0,3,4,0,0,4,3,3,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "11次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v1",
      "invalid": false,
      "latency_ms": 0.02269999822601676,
      "mode": "reference-solver",
      "output": "FIFO faults=11",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "11次",
        "B": "9次",
        "C": "10次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.38244122da3edc55afd8",
      "id": "paging.38244122da3edc55afd8.v2",
      "invalid": false,
      "latency_ms": 0.023300002794712782,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,5,3,4,2,3,0,3,4,3,3,4,1,3,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v1",
      "invalid": false,
      "latency_ms": 0.02440001117065549,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.39b8187679cb9e662c69",
      "id": "paging.39b8187679cb9e662c69.v2",
      "invalid": false,
      "latency_ms": 0.014999997802078724,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,3,2,3,5,1,2,2,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v1",
      "invalid": false,
      "latency_ms": 0.018799968529492617,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.41bf436e85f3f8d0bdeb",
      "id": "paging.41bf436e85f3f8d0bdeb.v2",
      "invalid": false,
      "latency_ms": 0.019899976905435324,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,4,3,4,5,0,5,3,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v1",
      "invalid": false,
      "latency_ms": 0.044199987314641476,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.47695f4b0aa8b7c77f91",
      "id": "paging.47695f4b0aa8b7c77f91.v2",
      "invalid": false,
      "latency_ms": 0.028499984182417393,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[6,1,2,6,4,0,2,3,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "10次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v1",
      "invalid": false,
      "latency_ms": 0.018199963960796595,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "A",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.48d8fefb2bb0b4ee0d22",
      "id": "paging.48d8fefb2bb0b4ee0d22.v2",
      "invalid": false,
      "latency_ms": 0.0171000137925148,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "B",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,6,5,3,5,2,1,0,2,1,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "11次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v1",
      "invalid": false,
      "latency_ms": 0.023900007363408804,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.4a087501a1d68bd10632",
      "id": "paging.4a087501a1d68bd10632.v2",
      "invalid": false,
      "latency_ms": 0.023600005079060793,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,2,5,1,2,6,4,6,1,3,0,5,4,3,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v1",
      "invalid": false,
      "latency_ms": 0.018099963199347258,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.4a278f1626a9a2b023b4",
      "id": "paging.4a278f1626a9a2b023b4.v2",
      "invalid": false,
      "latency_ms": 0.016599951777607203,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,4,5,3,0,4,2,4,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "8次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v1",
      "invalid": false,
      "latency_ms": 0.024999957531690598,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.57fe70264e9b3178a765",
      "id": "paging.57fe70264e9b3178a765.v2",
      "invalid": false,
      "latency_ms": 0.019599974621087313,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,0,3,1,3,4,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "3次",
        "B": "5次",
        "C": "4次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v1",
      "invalid": false,
      "latency_ms": 0.014399993233382702,
      "mode": "reference-solver",
      "output": "FIFO faults=3",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4次",
        "B": "3次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.59e5444f65cfb39a588f",
      "id": "paging.59e5444f65cfb39a588f.v2",
      "invalid": false,
      "latency_ms": 0.015099998563528061,
      "mode": "reference-solver",
      "output": "FIFO faults=3",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,2,1,1,0,0,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "10次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v1",
      "invalid": false,
      "latency_ms": 0.019199971575289965,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "10次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.5ea65872b2d1b5b4b8e3",
      "id": "paging.5ea65872b2d1b5b4b8e3.v2",
      "invalid": false,
      "latency_ms": 0.017900019884109497,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,5,1,3,2,6,2,5,1,1,0,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v1",
      "invalid": false,
      "latency_ms": 0.0219999928958714,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "5次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.619e820cda10255e03cc",
      "id": "paging.619e820cda10255e03cc.v2",
      "invalid": false,
      "latency_ms": 0.021499989088624716,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,2,1,2,2,1,1,1,0,1,2,0,1,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v1",
      "invalid": false,
      "latency_ms": 0.02169999061152339,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.65a0c522b6e7589f0d17",
      "id": "paging.65a0c522b6e7589f0d17.v2",
      "invalid": false,
      "latency_ms": 0.02139998832717538,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,5,0,3,2,2,4,0,2,0,0,1,3,1,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v1",
      "invalid": false,
      "latency_ms": 0.03359996480867267,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.6e18a5a0d737cd0d381f",
      "id": "paging.6e18a5a0d737cd0d381f.v2",
      "invalid": false,
      "latency_ms": 0.035800039768218994,
      "mode": "reference-solver",
      "output": "LRU faults=9",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,2,4,6,0,3,6,6,5,0,3,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v1",
      "invalid": false,
      "latency_ms": 0.01580000389367342,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.735a77f0ee0cd5b9fefb",
      "id": "paging.735a77f0ee0cd5b9fefb.v2",
      "invalid": false,
      "latency_ms": 0.014599994756281376,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[6,1,4,3,6,1,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "12次",
        "B": "10次",
        "C": "11次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v1",
      "invalid": false,
      "latency_ms": 0.022499996703118086,
      "mode": "reference-solver",
      "output": "FIFO faults=11",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "10次",
        "B": "13次",
        "C": "12次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.7456a137ba9ffe5fc622",
      "id": "paging.7456a137ba9ffe5fc622.v2",
      "invalid": false,
      "latency_ms": 0.023500004317611456,
      "mode": "reference-solver",
      "output": "LRU faults=12",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,4,0,5,1,3,3,1,5,0,4,0,3,4,2,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v1",
      "invalid": false,
      "latency_ms": 0.02169999061152339,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.77b241a543d4c8564c34",
      "id": "paging.77b241a543d4c8564c34.v2",
      "invalid": false,
      "latency_ms": 0.023500004317611456,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,0,1,4,6,4,4,2,5,2,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v1",
      "invalid": false,
      "latency_ms": 0.01780001912266016,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "9次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.7bc568f51e7e1019c149",
      "id": "paging.7bc568f51e7e1019c149.v2",
      "invalid": false,
      "latency_ms": 0.015700003132224083,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,3,5,0,2,0,4,0,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v1",
      "invalid": false,
      "latency_ms": 0.026499968953430653,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.7f87cc1b52f933eb2127",
      "id": "paging.7f87cc1b52f933eb2127.v2",
      "invalid": false,
      "latency_ms": 0.02670002868399024,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,4,3,2,2,2,0,6,4,5,4,0,4,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v1",
      "invalid": false,
      "latency_ms": 0.0192999723367393,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.80f4d00f42d0b5c620df",
      "id": "paging.80f4d00f42d0b5c620df.v2",
      "invalid": false,
      "latency_ms": 0.019000028260052204,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,5,1,2,4,5,4,2,5,2,2,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v1",
      "invalid": false,
      "latency_ms": 0.017499958630651236,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "A",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.866ba56c34342623666c",
      "id": "paging.866ba56c34342623666c.v2",
      "invalid": false,
      "latency_ms": 0.018600025214254856,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "B",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,2,0,3,0,0,1,4,2,1,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v1",
      "invalid": false,
      "latency_ms": 0.019199971575289965,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "A",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.86b9fa3fed9f8d501ca3",
      "id": "paging.86b9fa3fed9f8d501ca3.v2",
      "invalid": false,
      "latency_ms": 0.01839996548369527,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "B",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,3,2,5,0,4,4,4,0,1,1,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "3次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v1",
      "invalid": false,
      "latency_ms": 0.021900050342082977,
      "mode": "reference-solver",
      "output": "FIFO faults=4",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "4次",
        "C": "3次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.8adc9806a68b922e4d64",
      "id": "paging.8adc9806a68b922e4d64.v2",
      "invalid": false,
      "latency_ms": 0.013699987903237343,
      "mode": "reference-solver",
      "output": "LRU faults=3",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,0,0,1,1,2,2,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v1",
      "invalid": false,
      "latency_ms": 0.01880002673715353,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "6次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.8b379e8930ba0f983c95",
      "id": "paging.8b379e8930ba0f983c95.v2",
      "invalid": false,
      "latency_ms": 0.019799976143985987,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,1,5,2,0,3,4,3,4,3,4,0,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "8次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v1",
      "invalid": false,
      "latency_ms": 0.04629994509741664,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "10次",
        "C": "11次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.8c9d80e967156b2d7c2e",
      "id": "paging.8c9d80e967156b2d7c2e.v2",
      "invalid": false,
      "latency_ms": 0.03940000897273421,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,1,1,3,1,5,0,1,5,4,5,2,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v1",
      "invalid": false,
      "latency_ms": 0.021199986804276705,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.8e3618e32734ab1683bc",
      "id": "paging.8e3618e32734ab1683bc.v2",
      "invalid": false,
      "latency_ms": 0.021600048057734966,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,5,3,0,3,5,3,5,1,3,2,3,0,0,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v1",
      "invalid": false,
      "latency_ms": 0.01769996015354991,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "9次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.93ad0cfa5947913ea634",
      "id": "paging.93ad0cfa5947913ea634.v2",
      "invalid": false,
      "latency_ms": 0.028500042390078306,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "C",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,0,1,0,4,2,4,4,5,0,3,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v1",
      "invalid": false,
      "latency_ms": 0.017000013031065464,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.994622a60aa4cea248d2",
      "id": "paging.994622a60aa4cea248d2.v2",
      "invalid": false,
      "latency_ms": 0.016900012269616127,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,6,1,0,0,5,0,1,0,5,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "5次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v1",
      "invalid": false,
      "latency_ms": 0.015300000086426735,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "7次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.994ce7b745daca76fe64",
      "id": "paging.994ce7b745daca76fe64.v2",
      "invalid": false,
      "latency_ms": 0.01580000389367342,
      "mode": "reference-solver",
      "output": "LRU faults=5",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,1,5,3,1,2,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "4次",
        "C": "7次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v1",
      "invalid": false,
      "latency_ms": 0.018400023691356182,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "4次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.9d2f45c7dd24d67b77c1",
      "id": "paging.9d2f45c7dd24d67b77c1.v2",
      "invalid": false,
      "latency_ms": 0.01850002445280552,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,1,2,3,2,1,0,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v1",
      "invalid": false,
      "latency_ms": 0.01750001683831215,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.9d943ee6ab7d8d42dfd7",
      "id": "paging.9d943ee6ab7d8d42dfd7.v2",
      "invalid": false,
      "latency_ms": 0.016900012269616127,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,4,1,0,1,4,3,4,4,3,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "7次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v1",
      "invalid": false,
      "latency_ms": 0.0171000137925148,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "6次",
        "D": "5次"
      },
      "correct": true,
      "family_id": "paging.a4d99f8cf49d47475802",
      "id": "paging.a4d99f8cf49d47475802.v2",
      "invalid": false,
      "latency_ms": 0.0173999578692019,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,4,0,2,0,2,0,3,4,3,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "8次",
        "B": "7次",
        "C": "6次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v1",
      "invalid": false,
      "latency_ms": 0.014399993233382702,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.a62445e9680a1d7c1d76",
      "id": "paging.a62445e9680a1d7c1d76.v2",
      "invalid": false,
      "latency_ms": 0.013499986380338669,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,3,1,0,6,2,1,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "9次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v1",
      "invalid": false,
      "latency_ms": 0.014899997040629387,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "8次",
        "B": "6次",
        "C": "9次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.a8e89f75b268dfcfdff3",
      "id": "paging.a8e89f75b268dfcfdff3.v2",
      "invalid": false,
      "latency_ms": 0.014499993994832039,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,3,4,2,4,2,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "12次",
        "C": "9次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v1",
      "invalid": false,
      "latency_ms": 0.02239999594166875,
      "mode": "reference-solver",
      "output": "FIFO faults=11",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.add294bfb5fafaef74bd",
      "id": "paging.add294bfb5fafaef74bd.v2",
      "invalid": false,
      "latency_ms": 0.022899999748915434,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,0,5,1,4,4,2,1,3,3,5,1,0,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v1",
      "invalid": false,
      "latency_ms": 0.015099998563528061,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "4次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.b1739662cd57365c2f9a",
      "id": "paging.b1739662cd57365c2f9a.v2",
      "invalid": false,
      "latency_ms": 0.014399993233382702,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,3,2,0,2,1,0,1,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v1",
      "invalid": false,
      "latency_ms": 0.017200014553964138,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "6次",
        "B": "7次",
        "C": "5次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.b6d27fcb0c05dec61d15",
      "id": "paging.b6d27fcb0c05dec61d15.v2",
      "invalid": false,
      "latency_ms": 0.017600017599761486,
      "mode": "reference-solver",
      "output": "LRU faults=5",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,2,1,2,1,4,3,0,0,3,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v1",
      "invalid": false,
      "latency_ms": 0.01650000922381878,
      "mode": "reference-solver",
      "output": "FIFO faults=5",
      "prediction": "A",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "7次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.bbb3a1a14a8c2d30f839",
      "id": "paging.bbb3a1a14a8c2d30f839.v2",
      "invalid": false,
      "latency_ms": 0.015400000847876072,
      "mode": "reference-solver",
      "output": "FIFO faults=5",
      "prediction": "B",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,3,1,3,1,0,3,1,1,4,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v1",
      "invalid": false,
      "latency_ms": 0.026500027161091566,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.ccb15fdc9529861e669c",
      "id": "paging.ccb15fdc9529861e669c.v2",
      "invalid": false,
      "latency_ms": 0.027999980375170708,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "C",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[4,1,1,3,4,0,1,4,0,3,3,2,5,4,3]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "8次",
        "C": "9次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v1",
      "invalid": false,
      "latency_ms": 0.022199994418770075,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "7次",
        "C": "6次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.d1268ac127cdfe93886b",
      "id": "paging.d1268ac127cdfe93886b.v2",
      "invalid": false,
      "latency_ms": 0.025099958293139935,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "D",
      "question": "页框初始为空，共5个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,3,5,5,0,1,2,1,3,2,4,2,4,5,0,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "9次",
        "B": "12次",
        "C": "10次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v1",
      "invalid": false,
      "latency_ms": 0.02099998528137803,
      "mode": "reference-solver",
      "output": "FIFO faults=11",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "11次",
        "B": "8次",
        "C": "9次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.d213ef702c345074adce",
      "id": "paging.d213ef702c345074adce.v2",
      "invalid": false,
      "latency_ms": 0.021799991372972727,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,4,3,4,2,4,0,4,3,1,3,0,4,4]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6次",
        "B": "5次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v1",
      "invalid": false,
      "latency_ms": 0.017900019884109497,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "A",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "5次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.d3220609f6cb16fee069",
      "id": "paging.d3220609f6cb16fee069.v2",
      "invalid": false,
      "latency_ms": 0.0173999578692019,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "B",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,4,1,5,2,5,1,4,4,4,1,5]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "6次",
        "B": "8次",
        "C": "9次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v1",
      "invalid": false,
      "latency_ms": 0.018200022168457508,
      "mode": "reference-solver",
      "output": "FIFO faults=7",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按FIFO置换（命中不改变入队顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "9次",
        "C": "8次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.d60c16c8f3772a4f1674",
      "id": "paging.d60c16c8f3772a4f1674.v2",
      "invalid": false,
      "latency_ms": 0.01839996548369527,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "D",
      "question": "页框初始为空，共4个页框。按LRU置换（命中更新最近使用顺序），引用串为[3,2,4,0,3,2,4,2,5,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "4次",
        "B": "7次",
        "C": "5次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v1",
      "invalid": false,
      "latency_ms": 0.021599989850074053,
      "mode": "reference-solver",
      "output": "FIFO faults=5",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "8次",
        "C": "7次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.e3bd32eb38b817cb083f",
      "id": "paging.e3bd32eb38b817cb083f.v2",
      "invalid": false,
      "latency_ms": 0.023300002794712782,
      "mode": "reference-solver",
      "output": "LRU faults=7",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[1,1,2,2,3,1,0,3,0,2,0,2,3,3,1,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "9次",
        "B": "6次",
        "C": "8次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v1",
      "invalid": false,
      "latency_ms": 0.017600017599761486,
      "mode": "reference-solver",
      "output": "FIFO faults=8",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "8次",
        "B": "5次",
        "C": "6次",
        "D": "7次"
      },
      "correct": true,
      "family_id": "paging.e50637db6bbacc2d1ac8",
      "id": "paging.e50637db6bbacc2d1ac8.v2",
      "invalid": false,
      "latency_ms": 0.018000020645558834,
      "mode": "reference-solver",
      "output": "LRU faults=6",
      "prediction": "C",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,1,0,0,3,0,1,0,1,2,1]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "9次",
        "C": "12次",
        "D": "11次"
      },
      "correct": true,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v1",
      "invalid": false,
      "latency_ms": 0.019799976143985987,
      "mode": "reference-solver",
      "output": "FIFO faults=11",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按FIFO置换（命中不改变入队顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "8次",
        "B": "11次",
        "C": "9次",
        "D": "10次"
      },
      "correct": true,
      "family_id": "paging.f0bd7a720ba1725d98b3",
      "id": "paging.f0bd7a720ba1725d98b3.v2",
      "invalid": false,
      "latency_ms": 0.02039998071268201,
      "mode": "reference-solver",
      "output": "LRU faults=10",
      "prediction": "D",
      "question": "页框初始为空，共2个页框。按LRU置换（命中更新最近使用顺序），引用串为[5,4,3,4,2,1,0,6,6,3,6,5,6,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "10次",
        "B": "7次",
        "C": "8次",
        "D": "9次"
      },
      "correct": true,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v1",
      "invalid": false,
      "latency_ms": 0.017700018361210823,
      "mode": "reference-solver",
      "output": "FIFO faults=9",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "D",
      "choices": {
        "A": "7次",
        "B": "6次",
        "C": "9次",
        "D": "8次"
      },
      "correct": true,
      "family_id": "paging.f6d4f3c308e6c006e742",
      "id": "paging.f6d4f3c308e6c006e742.v2",
      "invalid": false,
      "latency_ms": 0.017900019884109497,
      "mode": "reference-solver",
      "output": "LRU faults=8",
      "prediction": "D",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[2,2,5,3,0,5,4,3,5,3,1,2]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "7次",
        "B": "5次",
        "C": "6次",
        "D": "4次"
      },
      "correct": true,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v1",
      "invalid": false,
      "latency_ms": 0.019499973859637976,
      "mode": "reference-solver",
      "output": "FIFO faults=6",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按FIFO置换（命中不改变入队顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "5次",
        "B": "7次",
        "C": "4次",
        "D": "6次"
      },
      "correct": true,
      "family_id": "paging.f96ea061b86e08e66ddc",
      "id": "paging.f96ea061b86e08e66ddc.v2",
      "invalid": false,
      "latency_ms": 0.019300030544400215,
      "mode": "reference-solver",
      "output": "LRU faults=4",
      "prediction": "C",
      "question": "页框初始为空，共3个页框。按LRU置换（命中更新最近使用顺序），引用串为[0,2,3,0,2,1,1,0,1,2,0,2,0,0]。整个引用串共发生几次缺页？首次装入也计缺页。",
      "topic": "page_replacement"
    }
