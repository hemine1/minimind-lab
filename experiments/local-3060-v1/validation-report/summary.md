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
| base-likelihood | Likelihood ranking of candidate answers | 48 | 16 | 8 | 16.67% | &#91;8.33, 25.00&#93;% | 16.67% | 0 | 0.00% | 17.510 | N/A | 0 |
| qkvo-r8-likelihood | Likelihood ranking of candidate answers | 48 | 16 | 15 | 31.25% | &#91;20.83, 41.67&#93;% | 31.25% | 0 | 0.00% | 23.989 | N/A | 0 |
| qo-r4-likelihood | Likelihood ranking of candidate answers | 48 | 16 | 8 | 16.67% | &#91;8.33, 27.08&#93;% | 16.67% | 0 | 0.00% | 20.749 | N/A | 0 |
| qo-r8-likelihood | Likelihood ranking of candidate answers | 48 | 16 | 12 | 25.00% | &#91;12.50, 37.50&#93;% | 25.00% | 0 | 0.00% | 21.146 | N/A | 0 |

## Topic measurements

| Mode | Topic | Rows | Families | Accuracy | Invalid | Invalid rate |
| --- | --- | --- | --- | --- | --- | --- |
| base-likelihood | cpu&#95;cache | 6 | 2 | 16.67% | 0 | 0.00% |
| base-likelihood | files&#95;io | 6 | 2 | 0.00% | 0 | 0.00% |
| base-likelihood | page&#95;replacement | 6 | 2 | 16.67% | 0 | 0.00% |
| base-likelihood | processes&#95;threads | 6 | 2 | 0.00% | 0 | 0.00% |
| base-likelihood | scheduling | 6 | 2 | 33.33% | 0 | 0.00% |
| base-likelihood | storage | 6 | 2 | 33.33% | 0 | 0.00% |
| base-likelihood | synchronization&#95;deadlock | 6 | 2 | 0.00% | 0 | 0.00% |
| base-likelihood | virtual&#95;memory | 6 | 2 | 33.33% | 0 | 0.00% |
| qkvo-r8-likelihood | cpu&#95;cache | 6 | 2 | 50.00% | 0 | 0.00% |
| qkvo-r8-likelihood | files&#95;io | 6 | 2 | 16.67% | 0 | 0.00% |
| qkvo-r8-likelihood | page&#95;replacement | 6 | 2 | 33.33% | 0 | 0.00% |
| qkvo-r8-likelihood | processes&#95;threads | 6 | 2 | 16.67% | 0 | 0.00% |
| qkvo-r8-likelihood | scheduling | 6 | 2 | 16.67% | 0 | 0.00% |
| qkvo-r8-likelihood | storage | 6 | 2 | 50.00% | 0 | 0.00% |
| qkvo-r8-likelihood | synchronization&#95;deadlock | 6 | 2 | 16.67% | 0 | 0.00% |
| qkvo-r8-likelihood | virtual&#95;memory | 6 | 2 | 50.00% | 0 | 0.00% |
| qo-r4-likelihood | cpu&#95;cache | 6 | 2 | 16.67% | 0 | 0.00% |
| qo-r4-likelihood | files&#95;io | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r4-likelihood | page&#95;replacement | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r4-likelihood | processes&#95;threads | 6 | 2 | 16.67% | 0 | 0.00% |
| qo-r4-likelihood | scheduling | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r4-likelihood | storage | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r4-likelihood | synchronization&#95;deadlock | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r4-likelihood | virtual&#95;memory | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | cpu&#95;cache | 6 | 2 | 50.00% | 0 | 0.00% |
| qo-r8-likelihood | files&#95;io | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r8-likelihood | page&#95;replacement | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r8-likelihood | processes&#95;threads | 6 | 2 | 0.00% | 0 | 0.00% |
| qo-r8-likelihood | scheduling | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | storage | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | synchronization&#95;deadlock | 6 | 2 | 33.33% | 0 | 0.00% |
| qo-r8-likelihood | virtual&#95;memory | 6 | 2 | 50.00% | 0 | 0.00% |

## Paired accuracy deltas

| Mode A | Mode B | Paired rows | Families | Delta B minus A | 95% paired family CI | Improved | Regressed | Both correct | Both incorrect |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base-likelihood | qkvo-r8-likelihood | 48 | 16 | +14.58 pp | &#91;4.17, 25.00&#93; pp | 9 | 2 | 6 | 31 |
| base-likelihood | qo-r4-likelihood | 48 | 16 | +0.00 pp | &#91;-12.50, 12.50&#93; pp | 6 | 6 | 2 | 34 |
| base-likelihood | qo-r8-likelihood | 48 | 16 | +8.33 pp | &#91;-2.08, 18.75&#93; pp | 6 | 2 | 6 | 34 |
| qkvo-r8-likelihood | qo-r4-likelihood | 48 | 16 | -14.58 pp | &#91;-27.08, -4.11&#93; pp | 3 | 10 | 5 | 30 |
| qkvo-r8-likelihood | qo-r8-likelihood | 48 | 16 | -6.25 pp | &#91;-16.67, 4.17&#93; pp | 4 | 7 | 8 | 29 |
| qo-r4-likelihood | qo-r8-likelihood | 48 | 16 | +8.33 pp | &#91;-2.08, 20.83&#93; pp | 6 | 2 | 6 | 34 |

## Interval cautions

- base-likelihood — Intervals describe resampling uncertainty for these observed families only.
- base-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qkvo-r8-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qkvo-r8-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r4-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qo-r4-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.
- qo-r8-likelihood — Intervals describe resampling uncertainty for these observed families only.
- qo-r8-likelihood — No statistical significance claim is made. Limited independent family groups can give unstable or degenerate intervals.

## Prediction review

All supplied fields follow as JSON for error analysis.

    {
      "answer": "B",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "空间局部性",
        "C": "线程退出顺序",
        "D": "进程标识的唯一性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v1",
      "invalid": false,
      "latency_ms": 16.520900011528283,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4482070207595825,
        "B": -3.448206901550293,
        "C": -2.010706901550293,
        "D": -2.010706901550293
      },
      "prediction": "A",
      "prompt_tokens": 145,
      "question": "程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "进程标识的唯一性",
        "B": "每个字节都必须使用单独磁盘",
        "C": "空间局部性",
        "D": "线程退出顺序"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v2",
      "invalid": false,
      "latency_ms": 16.125099966302514,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.393018126487732,
        "B": -3.5805182456970215,
        "C": -2.0805182456970215,
        "D": -1.893018126487732
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "请分析以下实验情境。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "线程退出顺序",
        "C": "进程标识的唯一性",
        "D": "空间局部性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v3",
      "invalid": false,
      "latency_ms": 15.619799960404634,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.48722505569458,
        "B": -3.79972505569458,
        "C": -2.42472505569458,
        "D": -1.86222505569458
      },
      "prediction": "A",
      "prompt_tokens": 160,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "62纳秒",
        "B": "3纳秒",
        "C": "5纳秒",
        "D": "60纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v1",
      "invalid": false,
      "latency_ms": 17.21489999908954,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.405884861946106,
        "B": -2.9683847427368164,
        "C": -2.0933847427368164,
        "D": -2.2808847427368164
      },
      "prediction": "A",
      "prompt_tokens": 121,
      "question": "单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "62纳秒",
        "B": "60纳秒",
        "C": "3纳秒",
        "D": "5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v2",
      "invalid": false,
      "latency_ms": 15.70059999357909,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3834891319274902,
        "B": -2.9459891319274902,
        "C": -2.5084891319274902,
        "D": -2.3834891319274902
      },
      "prediction": "A",
      "prompt_tokens": 129,
      "question": "请分析以下实验情境。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5纳秒",
        "B": "62纳秒",
        "C": "60纳秒",
        "D": "3纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v3",
      "invalid": false,
      "latency_ms": 15.637999982573092,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3475561141967773,
        "B": -2.9100561141967773,
        "C": -2.4725561141967773,
        "D": -2.4100561141967773
      },
      "prediction": "A",
      "prompt_tokens": 136,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "路径解析找不到目标，形成悬空符号链接",
        "B": "符号链接自动变成目标文件完整内容副本",
        "C": "链接必定保留目标inode直到链接删除",
        "D": "系统会自动创建一个同内容的新目标文件"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v1",
      "invalid": false,
      "latency_ms": 15.722899988759309,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6617980003356934,
        "B": -3.7867980003356934,
        "C": -2.2867980003356934,
        "D": -1.2867980003356934
      },
      "prediction": "D",
      "prompt_tokens": 153,
      "question": "符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "符号链接自动变成目标文件完整内容副本",
        "B": "路径解析找不到目标，形成悬空符号链接",
        "C": "系统会自动创建一个同内容的新目标文件",
        "D": "链接必定保留目标inode直到链接删除"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v2",
      "invalid": false,
      "latency_ms": 15.553599980194122,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6421103477478027,
        "B": -3.9546103477478027,
        "C": -2.7671103477478027,
        "D": -1.5171103477478027
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "请分析以下实验情境。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "系统会自动创建一个同内容的新目标文件",
        "B": "链接必定保留目标inode直到链接删除",
        "C": "路径解析找不到目标，形成悬空符号链接",
        "D": "符号链接自动变成目标文件完整内容副本"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v3",
      "invalid": false,
      "latency_ms": 15.73159999679774,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4410470724105835,
        "B": -4.003547191619873,
        "C": -2.503547191619873,
        "D": -1.5035470724105835
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "立即变成1100字节",
        "B": "仍为100字节，单纯移动偏移不扩展文件",
        "C": "立即缩短为0字节",
        "D": "立即变成1000字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v1",
      "invalid": false,
      "latency_ms": 15.425899997353554,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.3169571161270142,
        "B": -3.1919569969177246,
        "C": -2.0669569969177246,
        "D": -1.6294571161270142
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "立即变成1000字节",
        "B": "立即缩短为0字节",
        "C": "仍为100字节，单纯移动偏移不扩展文件",
        "D": "立即变成1100字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v2",
      "invalid": false,
      "latency_ms": 15.94960002694279,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4355405569076538,
        "B": -3.3730406761169434,
        "C": -3.1230406761169434,
        "D": -1.6855405569076538
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "立即变成1100字节",
        "B": "立即缩短为0字节",
        "C": "立即变成1000字节",
        "D": "仍为100字节，单纯移动偏移不扩展文件"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v3",
      "invalid": false,
      "latency_ms": 16.073100036010146,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.357729196548462,
        "B": -3.607729196548462,
        "C": -2.795229196548462,
        "D": -1.920229196548462
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "没有页面能被淘汰",
        "B": "页丙",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v1",
      "invalid": false,
      "latency_ms": 15.661699988413602,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.6819732189178467,
        "B": -3.9319732189178467,
        "C": -1.9944732189178467,
        "D": -2.9319732189178467
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": true,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v2",
      "invalid": false,
      "latency_ms": 17.074499977752566,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.8421705961227417,
        "B": -4.279670715332031,
        "C": -2.5296707153320312,
        "D": -2.1546707153320312
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页甲",
        "B": "页乙",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v3",
      "invalid": false,
      "latency_ms": 15.793099999427795,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.82988440990448,
        "B": -4.4548845291137695,
        "C": -2.3923845291137695,
        "D": -2.0173845291137695
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "把需要保留的新内容写入交换空间等后备存储",
        "B": "仅清除引用位就等同于保存数据",
        "C": "直接丢弃新内容并假定以后能恢复",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v1",
      "invalid": false,
      "latency_ms": 16.13050000742078,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.8162310123443604,
        "B": -3.8787310123443604,
        "C": -1.8787310123443604,
        "D": -0.8787310123443604
      },
      "prediction": "D",
      "prompt_tokens": 158,
      "question": "内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅清除引用位就等同于保存数据",
        "B": "把需要保留的新内容写入交换空间等后备存储",
        "C": "只删除进程名称即可保存页面",
        "D": "直接丢弃新内容并假定以后能恢复"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v2",
      "invalid": false,
      "latency_ms": 15.968499996233732,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5061094760894775,
        "B": -3.6936094760894775,
        "C": -2.0686094760894775,
        "D": -1.3186094760894775
      },
      "prediction": "D",
      "prompt_tokens": 166,
      "question": "请分析以下实验情境。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "直接丢弃新内容并假定以后能恢复",
        "B": "仅清除引用位就等同于保存数据",
        "C": "把需要保留的新内容写入交换空间等后备存储",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v3",
      "invalid": false,
      "latency_ms": 15.272499993443489,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4983322620391846,
        "B": -3.8108322620391846,
        "C": -1.9358322620391846,
        "D": -1.1233322620391846
      },
      "prediction": "D",
      "prompt_tokens": 173,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "程序计数器、寄存器和栈指针",
        "C": "所有线程共用且数值必须相同的程序计数器",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v1",
      "invalid": false,
      "latency_ms": 15.893500007223338,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6198320388793945,
        "B": -3.4948320388793945,
        "C": -1.7448320388793945,
        "D": -2.2448320388793945
      },
      "prediction": "A",
      "prompt_tokens": 147,
      "question": "调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "程序计数器、寄存器和栈指针",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v2",
      "invalid": false,
      "latency_ms": 15.600999991875142,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.484904408454895,
        "B": -3.7974042892456055,
        "C": -2.2974042892456055,
        "D": -1.984904408454895
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "机器上全部磁盘分区表",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "整个进程唯一的一份可执行文件路径",
        "D": "程序计数器、寄存器和栈指针"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v3",
      "invalid": false,
      "latency_ms": 16.221600002609193,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6905217170715332,
        "B": -3.940521717071533,
        "C": -2.253021717071533,
        "D": -2.190521717071533
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "管道提供字节流，读取边界不保证等于两次写入边界",
        "B": "子进程只能看到父进程的变量名",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v1",
      "invalid": false,
      "latency_ms": 15.376899973489344,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.939253807067871,
        "B": -3.564253807067871,
        "C": -1.439253807067871,
        "D": -0.9392538666725159
      },
      "prediction": "D",
      "prompt_tokens": 171,
      "question": "父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每次读取必定恰好对应一次写入",
        "B": "管道提供字节流，读取边界不保证等于两次写入边界",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "子进程只能看到父进程的变量名"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v2",
      "invalid": false,
      "latency_ms": 15.562999993562698,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6225826740264893,
        "B": -3.7475826740264893,
        "C": -1.5600826740264893,
        "D": -1.3100826740264893
      },
      "prediction": "D",
      "prompt_tokens": 179,
      "question": "请分析以下实验情境。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "子进程只能看到父进程的变量名",
        "B": "管道中的字节会自动变成两个带长度的对象",
        "C": "管道提供字节流，读取边界不保证等于两次写入边界",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v3",
      "invalid": false,
      "latency_ms": 15.514600032474846,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.6702022552490234,
        "B": -3.7327022552490234,
        "C": -1.6077022552490234,
        "D": -1.1077022552490234
      },
      "prediction": "D",
      "prompt_tokens": 186,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "甲必须运行到时刻9",
        "B": "CPU空闲到甲乙剩余时间相等",
        "C": "让甲乙在同一核心同时执行",
        "D": "暂停剩余7毫秒的甲，先运行乙"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v1",
      "invalid": false,
      "latency_ms": 15.387499995995313,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9749763011932373,
        "B": -3.5999763011932373,
        "C": -1.5374763011932373,
        "D": -2.2249763011932373
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "暂停剩余7毫秒的甲，先运行乙",
        "B": "让甲乙在同一核心同时执行",
        "C": "甲必须运行到时刻9",
        "D": "CPU空闲到甲乙剩余时间相等"
      },
      "correct": true,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v2",
      "invalid": false,
      "latency_ms": 15.779899957124144,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0889208316802979,
        "B": -3.651420831680298,
        "C": -1.7764208316802979,
        "D": -1.6514208316802979
      },
      "prediction": "A",
      "prompt_tokens": 176,
      "question": "请分析以下实验情境。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "让甲乙在同一核心同时执行",
        "B": "暂停剩余7毫秒的甲，先运行乙",
        "C": "CPU空闲到甲乙剩余时间相等",
        "D": "甲必须运行到时刻9"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v3",
      "invalid": false,
      "latency_ms": 15.544599969871342,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0127348899841309,
        "B": -3.762734889984131,
        "C": -1.7002348899841309,
        "D": -1.7002348899841309
      },
      "prediction": "A",
      "prompt_tokens": 183,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6毫秒",
        "B": "3毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": true,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v1",
      "invalid": false,
      "latency_ms": 39.41039997152984,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0978355407714844,
        "B": -2.7853355407714844,
        "C": -1.5978355407714844,
        "D": -1.9728355407714844
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3毫秒",
        "B": "6毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v2",
      "invalid": false,
      "latency_ms": 40.938799967989326,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.095036506652832,
        "B": -3.032536506652832,
        "C": -1.845036506652832,
        "D": -2.157536506652832
      },
      "prediction": "A",
      "prompt_tokens": 159,
      "question": "请分析以下实验情境。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "0毫秒",
        "B": "9毫秒",
        "C": "6毫秒",
        "D": "3毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v3",
      "invalid": false,
      "latency_ms": 24.00069998111576,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.0957849025726318,
        "B": -3.033284902572632,
        "C": -1.9082849025726318,
        "D": -2.033284902572632
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件链接计数",
        "B": "页内偏移",
        "C": "CPU译码时间",
        "D": "寻道时间"
      },
      "correct": true,
      "family_id": "storage.001",
      "id": "storage.001.v1",
      "invalid": false,
      "latency_ms": 15.891399991232902,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5307912826538086,
        "B": -3.0307912826538086,
        "C": -1.7807912826538086,
        "D": -1.4682912826538086
      },
      "prediction": "D",
      "prompt_tokens": 119,
      "question": "机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "寻道时间",
        "B": "CPU译码时间",
        "C": "文件链接计数",
        "D": "页内偏移"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v2",
      "invalid": false,
      "latency_ms": 17.072000016923994,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4462212324142456,
        "B": -3.196221351623535,
        "C": -2.633721351623535,
        "D": -1.2587212324142456
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页内偏移",
        "B": "寻道时间",
        "C": "文件链接计数",
        "D": "CPU译码时间"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v3",
      "invalid": false,
      "latency_ms": 15.71090001380071,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5146392583847046,
        "B": -3.389639377593994,
        "C": -2.139639377593994,
        "D": -1.3271392583847046
      },
      "prediction": "D",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "先永久删除提交记录，再开始描述事务",
        "B": "先覆盖正式元数据，再决定是否保存任何日志",
        "C": "先持久化日志内容及提交记录，再写正式元数据位置",
        "D": "日志只存在于用户缓冲区就算已经持久提交"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v1",
      "invalid": false,
      "latency_ms": 15.349799999967217,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7773141860961914,
        "B": -3.7773141860961914,
        "C": -1.7773141860961914,
        "D": -1.4023141860961914
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "日志只存在于用户缓冲区就算已经持久提交",
        "B": "先永久删除提交记录，再开始描述事务",
        "C": "先覆盖正式元数据，再决定是否保存任何日志",
        "D": "先持久化日志内容及提交记录，再写正式元数据位置"
      },
      "correct": true,
      "family_id": "storage.011",
      "id": "storage.011.v2",
      "invalid": false,
      "latency_ms": 16.308899968862534,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.8477765321731567,
        "B": -3.722776412963867,
        "C": -2.535276412963867,
        "D": -1.4102765321731567
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "请分析以下实验情境。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "先持久化日志内容及提交记录，再写正式元数据位置",
        "B": "日志只存在于用户缓冲区就算已经持久提交",
        "C": "先永久删除提交记录，再开始描述事务",
        "D": "先覆盖正式元数据，再决定是否保存任何日志"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v3",
      "invalid": false,
      "latency_ms": 15.76869998825714,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5958126783370972,
        "B": -3.6583127975463867,
        "C": -2.0333127975463867,
        "D": -1.4708126783370972
      },
      "prediction": "D",
      "prompt_tokens": 176,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "2",
        "B": "1",
        "C": "4",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v1",
      "invalid": false,
      "latency_ms": 17.022399988491088,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5576351881027222,
        "B": -3.6201353073120117,
        "C": -2.8076353073120117,
        "D": -2.9326353073120117
      },
      "prediction": "A",
      "prompt_tokens": 118,
      "question": "教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "2",
        "B": "0",
        "C": "1",
        "D": "4"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v2",
      "invalid": false,
      "latency_ms": 28.384900011587888,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.7430355548858643,
        "B": -3.7430355548858643,
        "C": -3.4305355548858643,
        "D": -3.6805355548858643
      },
      "prediction": "A",
      "prompt_tokens": 126,
      "question": "请分析以下实验情境。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4",
        "B": "0",
        "C": "2",
        "D": "1"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v3",
      "invalid": false,
      "latency_ms": 21.628800022881478,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.1871119737625122,
        "B": -3.0621118545532227,
        "C": -3.0621118545532227,
        "D": -3.3746118545532227
      },
      "prediction": "A",
      "prompt_tokens": 133,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "使用与等待线程毫无关联的另一把锁",
        "B": "把通知视为以后任何时刻都可消费的永久消息",
        "C": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "D": "永远不更新ready，只不断发送通知"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v1",
      "invalid": false,
      "latency_ms": 15.963199955876917,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.8259199857711792,
        "B": -4.013420104980469,
        "C": -1.5134199857711792,
        "D": -1.4509199857711792
      },
      "prediction": "D",
      "prompt_tokens": 166,
      "question": "等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "把通知视为以后任何时刻都可消费的永久消息",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v2",
      "invalid": false,
      "latency_ms": 15.769499994348735,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4176173210144043,
        "B": -4.042617321014404,
        "C": -1.9801173210144043,
        "D": -1.4176173210144043
      },
      "prediction": "A",
      "prompt_tokens": 174,
      "question": "请分析以下实验情境。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "把通知视为以后任何时刻都可消费的永久消息"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v3",
      "invalid": false,
      "latency_ms": 16.182999999728054,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.359971046447754,
        "B": -3.922471046447754,
        "C": -1.859971046447754,
        "D": -1.297471046447754
      },
      "prediction": "D",
      "prompt_tokens": 181,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4KiB",
        "B": "128KiB",
        "C": "8KiB",
        "D": "32KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v1",
      "invalid": false,
      "latency_ms": 16.057000029832125,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5289294719696045,
        "B": -2.2789294719696045,
        "C": -1.9664294719696045,
        "D": -1.9039294719696045
      },
      "prediction": "A",
      "prompt_tokens": 125,
      "question": "一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "32KiB",
        "B": "128KiB",
        "C": "4KiB",
        "D": "8KiB"
      },
      "correct": true,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v2",
      "invalid": false,
      "latency_ms": 15.856399957556278,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.5344247817993164,
        "B": -2.5344247817993164,
        "C": -2.4719247817993164,
        "D": -2.0344247817993164
      },
      "prediction": "A",
      "prompt_tokens": 133,
      "question": "请分析以下实验情境。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4KiB",
        "B": "32KiB",
        "C": "128KiB",
        "D": "8KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v3",
      "invalid": false,
      "latency_ms": 15.762399998493493,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.4985471963882446,
        "B": -2.623547077178955,
        "C": -2.623547077178955,
        "D": -1.9985471963882446
      },
      "prediction": "A",
      "prompt_tokens": 140,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页内偏移将不再需要任何位",
        "B": "虚拟页号相同保证物理页也相同",
        "C": "乙可能错误使用甲的物理页映射",
        "D": "旧翻译会自动变成乙的正确映射"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v1",
      "invalid": false,
      "latency_ms": 16.423899971414357,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.2829420566558838,
        "B": -3.720442056655884,
        "C": -1.7204420566558838,
        "D": -1.1579420566558838
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "虚拟页号相同保证物理页也相同",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "页内偏移将不再需要任何位",
        "D": "乙可能错误使用甲的物理页映射"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v2",
      "invalid": false,
      "latency_ms": 16.077400010544807,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -0.9568055868148804,
        "B": -3.76930570602417,
        "C": -2.08180570602417,
        "D": -1.4568055868148804
      },
      "prediction": "A",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "乙可能错误使用甲的物理页映射",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "虚拟页号相同保证物理页也相同",
        "D": "页内偏移将不再需要任何位"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v3",
      "invalid": false,
      "latency_ms": 16.82200003415346,
      "mode": "base-likelihood",
      "option_scores": {
        "A": -1.076442837715149,
        "B": -3.8889427185058594,
        "C": -2.0139427185058594,
        "D": -1.326442837715149
      },
      "prediction": "A",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "空间局部性",
        "C": "线程退出顺序",
        "D": "进程标识的唯一性"
      },
      "correct": true,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v1",
      "invalid": false,
      "latency_ms": 22.389099991414696,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4583895206451416,
        "B": -1.3333895206451416,
        "C": -1.3333895206451416,
        "D": -1.4583895206451416
      },
      "prediction": "B",
      "prompt_tokens": 145,
      "question": "程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "进程标识的唯一性",
        "B": "每个字节都必须使用单独磁盘",
        "C": "空间局部性",
        "D": "线程退出顺序"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v2",
      "invalid": false,
      "latency_ms": 24.572900030761957,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3343584537506104,
        "B": -1.4593584537506104,
        "C": -1.3343584537506104,
        "D": -1.4593584537506104
      },
      "prediction": "A",
      "prompt_tokens": 153,
      "question": "请分析以下实验情境。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "线程退出顺序",
        "C": "进程标识的唯一性",
        "D": "空间局部性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v3",
      "invalid": false,
      "latency_ms": 22.14979997370392,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3059723377227783,
        "B": -1.4309723377227783,
        "C": -1.3059723377227783,
        "D": -1.5559723377227783
      },
      "prediction": "A",
      "prompt_tokens": 160,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "62纳秒",
        "B": "3纳秒",
        "C": "5纳秒",
        "D": "60纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v1",
      "invalid": false,
      "latency_ms": 22.443800000473857,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5706599950790405,
        "B": -1.5706599950790405,
        "C": -1.0706599950790405,
        "D": -1.4456599950790405
      },
      "prediction": "C",
      "prompt_tokens": 121,
      "question": "单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "62纳秒",
        "B": "60纳秒",
        "C": "3纳秒",
        "D": "5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v2",
      "invalid": false,
      "latency_ms": 22.666300006676465,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4743328094482422,
        "B": -1.5993328094482422,
        "C": -1.0993328094482422,
        "D": -1.4743328094482422
      },
      "prediction": "C",
      "prompt_tokens": 129,
      "question": "请分析以下实验情境。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5纳秒",
        "B": "62纳秒",
        "C": "60纳秒",
        "D": "3纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v3",
      "invalid": false,
      "latency_ms": 23.2446999871172,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3043627738952637,
        "B": -1.4293627738952637,
        "C": -1.3043627738952637,
        "D": -1.5543627738952637
      },
      "prediction": "A",
      "prompt_tokens": 136,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "路径解析找不到目标，形成悬空符号链接",
        "B": "符号链接自动变成目标文件完整内容副本",
        "C": "链接必定保留目标inode直到链接删除",
        "D": "系统会自动创建一个同内容的新目标文件"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v1",
      "invalid": false,
      "latency_ms": 23.442999983672053,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.450423240661621,
        "B": -1.325423240661621,
        "C": -1.325423240661621,
        "D": -1.512923240661621
      },
      "prediction": "B",
      "prompt_tokens": 153,
      "question": "符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "符号链接自动变成目标文件完整内容副本",
        "B": "路径解析找不到目标，形成悬空符号链接",
        "C": "系统会自动创建一个同内容的新目标文件",
        "D": "链接必定保留目标inode直到链接删除"
      },
      "correct": true,
      "family_id": "files_io.005",
      "id": "files_io.005.v2",
      "invalid": false,
      "latency_ms": 21.71739999903366,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3590596914291382,
        "B": -1.2965596914291382,
        "C": -1.5465596914291382,
        "D": -1.4215596914291382
      },
      "prediction": "B",
      "prompt_tokens": 161,
      "question": "请分析以下实验情境。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "系统会自动创建一个同内容的新目标文件",
        "B": "链接必定保留目标inode直到链接删除",
        "C": "路径解析找不到目标，形成悬空符号链接",
        "D": "符号链接自动变成目标文件完整内容副本"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v3",
      "invalid": false,
      "latency_ms": 21.935699973255396,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2722654342651367,
        "B": -1.2722654342651367,
        "C": -1.4597654342651367,
        "D": -1.6472654342651367
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "立即变成1100字节",
        "B": "仍为100字节，单纯移动偏移不扩展文件",
        "C": "立即缩短为0字节",
        "D": "立即变成1000字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v1",
      "invalid": false,
      "latency_ms": 21.89660002477467,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2440345287322998,
        "B": -1.2440345287322998,
        "C": -1.5565345287322998,
        "D": -1.6190345287322998
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "立即变成1000字节",
        "B": "立即缩短为0字节",
        "C": "仍为100字节，单纯移动偏移不扩展文件",
        "D": "立即变成1100字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v2",
      "invalid": false,
      "latency_ms": 22.326800040900707,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.148005485534668,
        "B": -1.273005485534668,
        "C": -1.523005485534668,
        "D": -1.773005485534668
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "立即变成1100字节",
        "B": "立即缩短为0字节",
        "C": "立即变成1000字节",
        "D": "仍为100字节，单纯移动偏移不扩展文件"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v3",
      "invalid": false,
      "latency_ms": 21.580300002824515,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.0721698999404907,
        "B": -1.3221698999404907,
        "C": -1.6971698999404907,
        "D": -1.6346698999404907
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "没有页面能被淘汰",
        "B": "页丙",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v1",
      "invalid": false,
      "latency_ms": 22.613199951592833,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2840408086776733,
        "B": -1.7840408086776733,
        "C": -1.0340408086776733,
        "D": -1.6590408086776733
      },
      "prediction": "C",
      "prompt_tokens": 148,
      "question": "简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": true,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v2",
      "invalid": false,
      "latency_ms": 22.3767000134103,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3030251264572144,
        "B": -1.7405251264572144,
        "C": -1.3030251264572144,
        "D": -1.3030251264572144
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页甲",
        "B": "页乙",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v3",
      "invalid": false,
      "latency_ms": 51.39350000536069,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2808128595352173,
        "B": -1.8433128595352173,
        "C": -1.2808128595352173,
        "D": -1.2808128595352173
      },
      "prediction": "A",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "把需要保留的新内容写入交换空间等后备存储",
        "B": "仅清除引用位就等同于保存数据",
        "C": "直接丢弃新内容并假定以后能恢复",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v1",
      "invalid": false,
      "latency_ms": 22.663099982310086,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4377427101135254,
        "B": -1.4377427101135254,
        "C": -1.1877427101135254,
        "D": -1.5627427101135254
      },
      "prediction": "C",
      "prompt_tokens": 158,
      "question": "内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅清除引用位就等同于保存数据",
        "B": "把需要保留的新内容写入交换空间等后备存储",
        "C": "只删除进程名称即可保存页面",
        "D": "直接丢弃新内容并假定以后能恢复"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v2",
      "invalid": false,
      "latency_ms": 22.52200001385063,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3973816633224487,
        "B": -1.3973816633224487,
        "C": -1.3973816633224487,
        "D": -1.3973816633224487
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "请分析以下实验情境。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "直接丢弃新内容并假定以后能恢复",
        "B": "仅清除引用位就等同于保存数据",
        "C": "把需要保留的新内容写入交换空间等后备存储",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": true,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v3",
      "invalid": false,
      "latency_ms": 21.87279995996505,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4006625413894653,
        "B": -1.4006625413894653,
        "C": -1.2756625413894653,
        "D": -1.5256625413894653
      },
      "prediction": "C",
      "prompt_tokens": 173,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "程序计数器、寄存器和栈指针",
        "C": "所有线程共用且数值必须相同的程序计数器",
        "D": "机器上全部磁盘分区表"
      },
      "correct": true,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v1",
      "invalid": false,
      "latency_ms": 22.38979999674484,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3544431924819946,
        "B": -1.2294431924819946,
        "C": -1.2294431924819946,
        "D": -1.9169431924819946
      },
      "prediction": "B",
      "prompt_tokens": 147,
      "question": "调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "程序计数器、寄存器和栈指针",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v2",
      "invalid": false,
      "latency_ms": 21.56030002515763,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2722879648208618,
        "B": -1.2722879648208618,
        "C": -1.3972879648208618,
        "D": -1.7097879648208618
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "机器上全部磁盘分区表",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "整个进程唯一的一份可执行文件路径",
        "D": "程序计数器、寄存器和栈指针"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v3",
      "invalid": false,
      "latency_ms": 22.029099985957146,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2307487726211548,
        "B": -1.2307487726211548,
        "C": -1.4807487726211548,
        "D": -1.7307487726211548
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "管道提供字节流，读取边界不保证等于两次写入边界",
        "B": "子进程只能看到父进程的变量名",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v1",
      "invalid": false,
      "latency_ms": 29.69549997942522,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4926334619522095,
        "B": -1.4926334619522095,
        "C": -1.2426334619522095,
        "D": -1.3676334619522095
      },
      "prediction": "C",
      "prompt_tokens": 171,
      "question": "父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每次读取必定恰好对应一次写入",
        "B": "管道提供字节流，读取边界不保证等于两次写入边界",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "子进程只能看到父进程的变量名"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v2",
      "invalid": false,
      "latency_ms": 23.70699995663017,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3961328268051147,
        "B": -1.3961328268051147,
        "C": -1.3961328268051147,
        "D": -1.3961328268051147
      },
      "prediction": "A",
      "prompt_tokens": 179,
      "question": "请分析以下实验情境。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "子进程只能看到父进程的变量名",
        "B": "管道中的字节会自动变成两个带长度的对象",
        "C": "管道提供字节流，读取边界不保证等于两次写入边界",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v3",
      "invalid": false,
      "latency_ms": 21.960999991279095,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2435815334320068,
        "B": -1.3685815334320068,
        "C": -1.4935815334320068,
        "D": -1.4935815334320068
      },
      "prediction": "A",
      "prompt_tokens": 186,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "甲必须运行到时刻9",
        "B": "CPU空闲到甲乙剩余时间相等",
        "C": "让甲乙在同一核心同时执行",
        "D": "暂停剩余7毫秒的甲，先运行乙"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v1",
      "invalid": false,
      "latency_ms": 22.725499991793185,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1415212154388428,
        "B": -1.5165212154388428,
        "C": -1.2665212154388428,
        "D": -1.7665212154388428
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "暂停剩余7毫秒的甲，先运行乙",
        "B": "让甲乙在同一核心同时执行",
        "C": "甲必须运行到时刻9",
        "D": "CPU空闲到甲乙剩余时间相等"
      },
      "correct": true,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v2",
      "invalid": false,
      "latency_ms": 32.711500010918826,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.139370322227478,
        "B": -1.389370322227478,
        "C": -1.389370322227478,
        "D": -1.764370322227478
      },
      "prediction": "A",
      "prompt_tokens": 176,
      "question": "请分析以下实验情境。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "让甲乙在同一核心同时执行",
        "B": "暂停剩余7毫秒的甲，先运行乙",
        "C": "CPU空闲到甲乙剩余时间相等",
        "D": "甲必须运行到时刻9"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v3",
      "invalid": false,
      "latency_ms": 29.985399974975735,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.120947241783142,
        "B": -1.495947241783142,
        "C": -1.245947241783142,
        "D": -1.870947241783142
      },
      "prediction": "A",
      "prompt_tokens": 183,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6毫秒",
        "B": "3毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v1",
      "invalid": false,
      "latency_ms": 25.875099992845207,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3169913291931152,
        "B": -1.6919913291931152,
        "C": -1.1919913291931152,
        "D": -1.4419913291931152
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3毫秒",
        "B": "6毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v2",
      "invalid": false,
      "latency_ms": 22.868899977765977,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2949663400650024,
        "B": -1.7949663400650024,
        "C": -1.1699663400650024,
        "D": -1.4199663400650024
      },
      "prediction": "C",
      "prompt_tokens": 159,
      "question": "请分析以下实验情境。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "0毫秒",
        "B": "9毫秒",
        "C": "6毫秒",
        "D": "3毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v3",
      "invalid": false,
      "latency_ms": 22.491400013677776,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1635754108428955,
        "B": -1.6635754108428955,
        "C": -1.2885754108428955,
        "D": -1.5385754108428955
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件链接计数",
        "B": "页内偏移",
        "C": "CPU译码时间",
        "D": "寻道时间"
      },
      "correct": true,
      "family_id": "storage.001",
      "id": "storage.001.v1",
      "invalid": false,
      "latency_ms": 22.206900001037866,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.8437861204147339,
        "B": -1.8437861204147339,
        "C": -1.2187861204147339,
        "D": -0.9687861204147339
      },
      "prediction": "D",
      "prompt_tokens": 119,
      "question": "机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "寻道时间",
        "B": "CPU译码时间",
        "C": "文件链接计数",
        "D": "页内偏移"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v2",
      "invalid": false,
      "latency_ms": 23.91320001333952,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6743230819702148,
        "B": -1.6743230819702148,
        "C": -1.4243230819702148,
        "D": -0.9868230223655701
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页内偏移",
        "B": "寻道时间",
        "C": "文件链接计数",
        "D": "CPU译码时间"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v3",
      "invalid": false,
      "latency_ms": 21.79299999261275,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.7549294233322144,
        "B": -1.7549294233322144,
        "C": -1.1299294233322144,
        "D": -1.1299294233322144
      },
      "prediction": "C",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "先永久删除提交记录，再开始描述事务",
        "B": "先覆盖正式元数据，再决定是否保存任何日志",
        "C": "先持久化日志内容及提交记录，再写正式元数据位置",
        "D": "日志只存在于用户缓冲区就算已经持久提交"
      },
      "correct": true,
      "family_id": "storage.011",
      "id": "storage.011.v1",
      "invalid": false,
      "latency_ms": 22.073499974794686,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5581564903259277,
        "B": -1.4331564903259277,
        "C": -1.3081564903259277,
        "D": -1.3081564903259277
      },
      "prediction": "C",
      "prompt_tokens": 161,
      "question": "一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "日志只存在于用户缓冲区就算已经持久提交",
        "B": "先永久删除提交记录，再开始描述事务",
        "C": "先覆盖正式元数据，再决定是否保存任何日志",
        "D": "先持久化日志内容及提交记录，再写正式元数据位置"
      },
      "correct": true,
      "family_id": "storage.011",
      "id": "storage.011.v2",
      "invalid": false,
      "latency_ms": 21.621800027787685,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4553048610687256,
        "B": -1.4553048610687256,
        "C": -1.5178048610687256,
        "D": -1.2053048610687256
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "请分析以下实验情境。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "先持久化日志内容及提交记录，再写正式元数据位置",
        "B": "日志只存在于用户缓冲区就算已经持久提交",
        "C": "先永久删除提交记录，再开始描述事务",
        "D": "先覆盖正式元数据，再决定是否保存任何日志"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v3",
      "invalid": false,
      "latency_ms": 21.815399988554418,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4969466924667358,
        "B": -1.2469466924667358,
        "C": -1.3719466924667358,
        "D": -1.4969466924667358
      },
      "prediction": "B",
      "prompt_tokens": 176,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "2",
        "B": "1",
        "C": "4",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v1",
      "invalid": false,
      "latency_ms": 22.997099964413792,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1521180868148804,
        "B": -1.6521180868148804,
        "C": -1.1521180868148804,
        "D": -1.7771180868148804
      },
      "prediction": "A",
      "prompt_tokens": 118,
      "question": "教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "2",
        "B": "0",
        "C": "1",
        "D": "4"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v2",
      "invalid": false,
      "latency_ms": 25.3175999969244,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1634105443954468,
        "B": -1.5384105443954468,
        "C": -1.2884105443954468,
        "D": -1.6634105443954468
      },
      "prediction": "A",
      "prompt_tokens": 126,
      "question": "请分析以下实验情境。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4",
        "B": "0",
        "C": "2",
        "D": "1"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v3",
      "invalid": false,
      "latency_ms": 24.246300046797842,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.037277102470398,
        "B": -1.537277102470398,
        "C": -1.287277102470398,
        "D": -1.912277102470398
      },
      "prediction": "A",
      "prompt_tokens": 133,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "使用与等待线程毫无关联的另一把锁",
        "B": "把通知视为以后任何时刻都可消费的永久消息",
        "C": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "D": "永远不更新ready，只不断发送通知"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v1",
      "invalid": false,
      "latency_ms": 23.45079998485744,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.280050277709961,
        "B": -1.530050277709961,
        "C": -1.280050277709961,
        "D": -1.530050277709961
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "把通知视为以后任何时刻都可消费的永久消息",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v2",
      "invalid": false,
      "latency_ms": 24.78120004525408,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1886674165725708,
        "B": -1.5011674165725708,
        "C": -1.5011674165725708,
        "D": -1.4386674165725708
      },
      "prediction": "A",
      "prompt_tokens": 174,
      "question": "请分析以下实验情境。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "把通知视为以后任何时刻都可消费的永久消息"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v3",
      "invalid": false,
      "latency_ms": 25.124100036919117,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.14413321018219,
        "B": -1.26913321018219,
        "C": -1.58163321018219,
        "D": -1.70663321018219
      },
      "prediction": "A",
      "prompt_tokens": 181,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4KiB",
        "B": "128KiB",
        "C": "8KiB",
        "D": "32KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v1",
      "invalid": false,
      "latency_ms": 23.364000022411346,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.6235147714614868,
        "B": -1.3735147714614868,
        "C": -1.2485147714614868,
        "D": -1.3735147714614868
      },
      "prediction": "C",
      "prompt_tokens": 125,
      "question": "一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "32KiB",
        "B": "128KiB",
        "C": "4KiB",
        "D": "8KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v2",
      "invalid": false,
      "latency_ms": 23.42689997749403,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.5260117053985596,
        "B": -1.4010117053985596,
        "C": -1.2760117053985596,
        "D": -1.4010117053985596
      },
      "prediction": "C",
      "prompt_tokens": 133,
      "question": "请分析以下实验情境。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4KiB",
        "B": "32KiB",
        "C": "128KiB",
        "D": "8KiB"
      },
      "correct": true,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v3",
      "invalid": false,
      "latency_ms": 24.493000004440546,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.4610815048217773,
        "B": -1.3360815048217773,
        "C": -1.3360815048217773,
        "D": -1.4610815048217773
      },
      "prediction": "B",
      "prompt_tokens": 140,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页内偏移将不再需要任何位",
        "B": "虚拟页号相同保证物理页也相同",
        "C": "乙可能错误使用甲的物理页映射",
        "D": "旧翻译会自动变成乙的正确映射"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v1",
      "invalid": false,
      "latency_ms": 23.613500001374632,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.3548989295959473,
        "B": -1.6048989295959473,
        "C": -1.1048989295959473,
        "D": -1.6048989295959473
      },
      "prediction": "C",
      "prompt_tokens": 163,
      "question": "进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "虚拟页号相同保证物理页也相同",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "页内偏移将不再需要任何位",
        "D": "乙可能错误使用甲的物理页映射"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v2",
      "invalid": false,
      "latency_ms": 23.423100006766617,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.2192461490631104,
        "B": -1.5942461490631104,
        "C": -1.3442461490631104,
        "D": -1.4692461490631104
      },
      "prediction": "A",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "乙可能错误使用甲的物理页映射",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "虚拟页号相同保证物理页也相同",
        "D": "页内偏移将不再需要任何位"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v3",
      "invalid": false,
      "latency_ms": 22.008600004483014,
      "mode": "qkvo-r8-likelihood",
      "option_scores": {
        "A": -1.1514805555343628,
        "B": -1.4014805555343628,
        "C": -1.4014805555343628,
        "D": -1.7139805555343628
      },
      "prediction": "A",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "空间局部性",
        "C": "线程退出顺序",
        "D": "进程标识的唯一性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v1",
      "invalid": false,
      "latency_ms": 30.112600012216717,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7055938243865967,
        "B": -1.5805938243865967,
        "C": -1.0805938243865967,
        "D": -1.3305938243865967
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "进程标识的唯一性",
        "B": "每个字节都必须使用单独磁盘",
        "C": "空间局部性",
        "D": "线程退出顺序"
      },
      "correct": true,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v2",
      "invalid": false,
      "latency_ms": 28.484900016337633,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5826287269592285,
        "B": -1.7076287269592285,
        "C": -1.0826287269592285,
        "D": -1.3326287269592285
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "请分析以下实验情境。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "线程退出顺序",
        "C": "进程标识的唯一性",
        "D": "空间局部性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v3",
      "invalid": false,
      "latency_ms": 20.57049999712035,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5747073888778687,
        "B": -1.5747073888778687,
        "C": -1.0747073888778687,
        "D": -1.4497073888778687
      },
      "prediction": "C",
      "prompt_tokens": 160,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "62纳秒",
        "B": "3纳秒",
        "C": "5纳秒",
        "D": "60纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v1",
      "invalid": false,
      "latency_ms": 20.3915000311099,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6237105131149292,
        "B": -1.2487105131149292,
        "C": -1.3737105131149292,
        "D": -1.3737105131149292
      },
      "prediction": "B",
      "prompt_tokens": 121,
      "question": "单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "62纳秒",
        "B": "60纳秒",
        "C": "3纳秒",
        "D": "5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v2",
      "invalid": false,
      "latency_ms": 24.315099988598377,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4682787656784058,
        "B": -1.2182787656784058,
        "C": -1.3432787656784058,
        "D": -1.5932787656784058
      },
      "prediction": "B",
      "prompt_tokens": 129,
      "question": "请分析以下实验情境。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5纳秒",
        "B": "62纳秒",
        "C": "60纳秒",
        "D": "3纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v3",
      "invalid": false,
      "latency_ms": 20.544899976812303,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.37051260471344,
        "B": -1.24551260471344,
        "C": -1.49551260471344,
        "D": -1.49551260471344
      },
      "prediction": "B",
      "prompt_tokens": 136,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "路径解析找不到目标，形成悬空符号链接",
        "B": "符号链接自动变成目标文件完整内容副本",
        "C": "链接必定保留目标inode直到链接删除",
        "D": "系统会自动创建一个同内容的新目标文件"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v1",
      "invalid": false,
      "latency_ms": 19.83589999144897,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5237524509429932,
        "B": -1.4612524509429932,
        "C": -1.4612524509429932,
        "D": -1.2112524509429932
      },
      "prediction": "D",
      "prompt_tokens": 153,
      "question": "符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "符号链接自动变成目标文件完整内容副本",
        "B": "路径解析找不到目标，形成悬空符号链接",
        "C": "系统会自动创建一个同内容的新目标文件",
        "D": "链接必定保留目标inode直到链接删除"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v2",
      "invalid": false,
      "latency_ms": 19.222100032493472,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.541946291923523,
        "B": -1.416946291923523,
        "C": -1.479446291923523,
        "D": -1.229446291923523
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "请分析以下实验情境。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "系统会自动创建一个同内容的新目标文件",
        "B": "链接必定保留目标inode直到链接删除",
        "C": "路径解析找不到目标，形成悬空符号链接",
        "D": "符号链接自动变成目标文件完整内容副本"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v3",
      "invalid": false,
      "latency_ms": 19.519099965691566,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3800551891326904,
        "B": -1.4425551891326904,
        "C": -1.5050551891326904,
        "D": -1.3175551891326904
      },
      "prediction": "D",
      "prompt_tokens": 168,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "立即变成1100字节",
        "B": "仍为100字节，单纯移动偏移不扩展文件",
        "C": "立即缩短为0字节",
        "D": "立即变成1000字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v1",
      "invalid": false,
      "latency_ms": 18.855099973734468,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3167413473129272,
        "B": -1.3167413473129272,
        "C": -1.5667413473129272,
        "D": -1.4417413473129272
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "立即变成1000字节",
        "B": "立即缩短为0字节",
        "C": "仍为100字节，单纯移动偏移不扩展文件",
        "D": "立即变成1100字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v2",
      "invalid": false,
      "latency_ms": 19.11850000033155,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.263668417930603,
        "B": -1.263668417930603,
        "C": -1.576168417930603,
        "D": -1.576168417930603
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "立即变成1100字节",
        "B": "立即缩短为0字节",
        "C": "立即变成1000字节",
        "D": "仍为100字节，单纯移动偏移不扩展文件"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v3",
      "invalid": false,
      "latency_ms": 21.433499990962446,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.184879183769226,
        "B": -1.184879183769226,
        "C": -1.809879183769226,
        "D": -1.559879183769226
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "没有页面能被淘汰",
        "B": "页丙",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v1",
      "invalid": false,
      "latency_ms": 22.119499975815415,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.1089434623718262,
        "B": -1.6089434623718262,
        "C": -1.4214434623718262,
        "D": -1.5464434623718262
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v2",
      "invalid": false,
      "latency_ms": 18.830600020010024,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2695329189300537,
        "B": -1.7695329189300537,
        "C": -1.6445329189300537,
        "D": -1.0820329189300537
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页甲",
        "B": "页乙",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v3",
      "invalid": false,
      "latency_ms": 18.40269996318966,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2777154445648193,
        "B": -1.8402154445648193,
        "C": -1.6527154445648193,
        "D": -1.0277154445648193
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "把需要保留的新内容写入交换空间等后备存储",
        "B": "仅清除引用位就等同于保存数据",
        "C": "直接丢弃新内容并假定以后能恢复",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v1",
      "invalid": false,
      "latency_ms": 19.093699986115098,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8022161722183228,
        "B": -1.8022161722183228,
        "C": -1.1772161722183228,
        "D": -1.0522161722183228
      },
      "prediction": "D",
      "prompt_tokens": 158,
      "question": "内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅清除引用位就等同于保存数据",
        "B": "把需要保留的新内容写入交换空间等后备存储",
        "C": "只删除进程名称即可保存页面",
        "D": "直接丢弃新内容并假定以后能恢复"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v2",
      "invalid": false,
      "latency_ms": 18.881299998611212,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5815173387527466,
        "B": -1.6440173387527466,
        "C": -1.3940173387527466,
        "D": -1.0815173387527466
      },
      "prediction": "D",
      "prompt_tokens": 166,
      "question": "请分析以下实验情境。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "直接丢弃新内容并假定以后能恢复",
        "B": "仅清除引用位就等同于保存数据",
        "C": "把需要保留的新内容写入交换空间等后备存储",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v3",
      "invalid": false,
      "latency_ms": 20.364199997857213,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6196056604385376,
        "B": -1.7446056604385376,
        "C": -1.2446056604385376,
        "D": -1.1196056604385376
      },
      "prediction": "D",
      "prompt_tokens": 173,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "程序计数器、寄存器和栈指针",
        "C": "所有线程共用且数值必须相同的程序计数器",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v1",
      "invalid": false,
      "latency_ms": 19.118600001093,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5408523082733154,
        "B": -1.3533523082733154,
        "C": -0.9783523082733154,
        "D": -1.9783523082733154
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "程序计数器、寄存器和栈指针",
        "D": "机器上全部磁盘分区表"
      },
      "correct": true,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v2",
      "invalid": false,
      "latency_ms": 19.09209997393191,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3628571033477783,
        "B": -1.3628571033477783,
        "C": -1.3003571033477783,
        "D": -1.6128571033477783
      },
      "prediction": "C",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "机器上全部磁盘分区表",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "整个进程唯一的一份可执行文件路径",
        "D": "程序计数器、寄存器和栈指针"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v3",
      "invalid": false,
      "latency_ms": 18.644899944774806,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3623690605163574,
        "B": -1.4248690605163574,
        "C": -1.2373690605163574,
        "D": -1.6123690605163574
      },
      "prediction": "C",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "管道提供字节流，读取边界不保证等于两次写入边界",
        "B": "子进程只能看到父进程的变量名",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v1",
      "invalid": false,
      "latency_ms": 19.95300000999123,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.93464994430542,
        "B": -1.68464994430542,
        "C": -0.9346499443054199,
        "D": -1.30964994430542
      },
      "prediction": "C",
      "prompt_tokens": 171,
      "question": "父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每次读取必定恰好对应一次写入",
        "B": "管道提供字节流，读取边界不保证等于两次写入边界",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "子进程只能看到父进程的变量名"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v2",
      "invalid": false,
      "latency_ms": 19.486400007735938,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.668130874633789,
        "B": -1.543130874633789,
        "C": -1.168130874633789,
        "D": -1.293130874633789
      },
      "prediction": "C",
      "prompt_tokens": 179,
      "question": "请分析以下实验情境。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "子进程只能看到父进程的变量名",
        "B": "管道中的字节会自动变成两个带长度的对象",
        "C": "管道提供字节流，读取边界不保证等于两次写入边界",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v3",
      "invalid": false,
      "latency_ms": 19.82849999330938,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.4948949813842773,
        "B": -1.4948949813842773,
        "C": -1.3698949813842773,
        "D": -1.2448949813842773
      },
      "prediction": "D",
      "prompt_tokens": 186,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "甲必须运行到时刻9",
        "B": "CPU空闲到甲乙剩余时间相等",
        "C": "让甲乙在同一核心同时执行",
        "D": "暂停剩余7毫秒的甲，先运行乙"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v1",
      "invalid": false,
      "latency_ms": 20.28459997382015,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2469884157180786,
        "B": -1.4969884157180786,
        "C": -1.1219884157180786,
        "D": -1.8719884157180786
      },
      "prediction": "C",
      "prompt_tokens": 168,
      "question": "单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "暂停剩余7毫秒的甲，先运行乙",
        "B": "让甲乙在同一核心同时执行",
        "C": "甲必须运行到时刻9",
        "D": "CPU空闲到甲乙剩余时间相等"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v2",
      "invalid": false,
      "latency_ms": 18.67429999401793,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.32120680809021,
        "B": -1.44620680809021,
        "C": -1.19620680809021,
        "D": -1.69620680809021
      },
      "prediction": "C",
      "prompt_tokens": 176,
      "question": "请分析以下实验情境。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "让甲乙在同一核心同时执行",
        "B": "暂停剩余7毫秒的甲，先运行乙",
        "C": "CPU空闲到甲乙剩余时间相等",
        "D": "甲必须运行到时刻9"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v3",
      "invalid": false,
      "latency_ms": 18.919299996923655,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.246553659439087,
        "B": -1.496553659439087,
        "C": -1.121553659439087,
        "D": -1.871553659439087
      },
      "prediction": "C",
      "prompt_tokens": 183,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6毫秒",
        "B": "3毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v1",
      "invalid": false,
      "latency_ms": 19.489600032102317,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.43099045753479,
        "B": -1.43099045753479,
        "C": -1.30599045753479,
        "D": -1.43099045753479
      },
      "prediction": "C",
      "prompt_tokens": 151,
      "question": "单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3毫秒",
        "B": "6毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v2",
      "invalid": false,
      "latency_ms": 18.9393000327982,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3724753856658936,
        "B": -1.4974753856658936,
        "C": -1.2474753856658936,
        "D": -1.4974753856658936
      },
      "prediction": "C",
      "prompt_tokens": 159,
      "question": "请分析以下实验情境。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "0毫秒",
        "B": "9毫秒",
        "C": "6毫秒",
        "D": "3毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v3",
      "invalid": false,
      "latency_ms": 19.215500040445477,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.305135726928711,
        "B": -1.430135726928711,
        "C": -1.430135726928711,
        "D": -1.430135726928711
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件链接计数",
        "B": "页内偏移",
        "C": "CPU译码时间",
        "D": "寻道时间"
      },
      "correct": true,
      "family_id": "storage.001",
      "id": "storage.001.v1",
      "invalid": false,
      "latency_ms": 19.966399995610118,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.9716603755950928,
        "B": -1.7841603755950928,
        "C": -1.2841603755950928,
        "D": -0.9091603755950928
      },
      "prediction": "D",
      "prompt_tokens": 119,
      "question": "机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "寻道时间",
        "B": "CPU译码时间",
        "C": "文件链接计数",
        "D": "页内偏移"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v2",
      "invalid": false,
      "latency_ms": 20.089900004677474,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.923052191734314,
        "B": -1.673052191734314,
        "C": -1.610552191734314,
        "D": -0.798052191734314
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页内偏移",
        "B": "寻道时间",
        "C": "文件链接计数",
        "D": "CPU译码时间"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v3",
      "invalid": false,
      "latency_ms": 19.129999971482903,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8162832260131836,
        "B": -1.7537832260131836,
        "C": -1.2537832260131836,
        "D": -1.0037832260131836
      },
      "prediction": "D",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "先永久删除提交记录，再开始描述事务",
        "B": "先覆盖正式元数据，再决定是否保存任何日志",
        "C": "先持久化日志内容及提交记录，再写正式元数据位置",
        "D": "日志只存在于用户缓冲区就算已经持久提交"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v1",
      "invalid": false,
      "latency_ms": 20.5763999838382,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.7436939477920532,
        "B": -1.6186939477920532,
        "C": -1.2436939477920532,
        "D": -1.1186939477920532
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "日志只存在于用户缓冲区就算已经持久提交",
        "B": "先永久删除提交记录，再开始描述事务",
        "C": "先覆盖正式元数据，再决定是否保存任何日志",
        "D": "先持久化日志内容及提交记录，再写正式元数据位置"
      },
      "correct": true,
      "family_id": "storage.011",
      "id": "storage.011.v2",
      "invalid": false,
      "latency_ms": 18.762700026854873,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.734701156616211,
        "B": -1.547201156616211,
        "C": -1.422201156616211,
        "D": -1.047201156616211
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "请分析以下实验情境。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "先持久化日志内容及提交记录，再写正式元数据位置",
        "B": "日志只存在于用户缓冲区就算已经持久提交",
        "C": "先永久删除提交记录，再开始描述事务",
        "D": "先覆盖正式元数据，再决定是否保存任何日志"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v3",
      "invalid": false,
      "latency_ms": 19.37370002269745,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.6476930379867554,
        "B": -1.4601930379867554,
        "C": -1.3351930379867554,
        "D": -1.2101930379867554
      },
      "prediction": "D",
      "prompt_tokens": 176,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "2",
        "B": "1",
        "C": "4",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v1",
      "invalid": false,
      "latency_ms": 36.446699989028275,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2303438186645508,
        "B": -1.4803438186645508,
        "C": -1.2303438186645508,
        "D": -1.7303438186645508
      },
      "prediction": "A",
      "prompt_tokens": 118,
      "question": "教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "2",
        "B": "0",
        "C": "1",
        "D": "4"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v2",
      "invalid": false,
      "latency_ms": 19.723500008694828,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2526750564575195,
        "B": -1.3776750564575195,
        "C": -1.3776750564575195,
        "D": -1.6276750564575195
      },
      "prediction": "A",
      "prompt_tokens": 126,
      "question": "请分析以下实验情境。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4",
        "B": "0",
        "C": "2",
        "D": "1"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v3",
      "invalid": false,
      "latency_ms": 19.356700009666383,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.1719143390655518,
        "B": -1.1719143390655518,
        "C": -1.4219143390655518,
        "D": -2.0469143390655518
      },
      "prediction": "A",
      "prompt_tokens": 133,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "使用与等待线程毫无关联的另一把锁",
        "B": "把通知视为以后任何时刻都可消费的永久消息",
        "C": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "D": "永远不更新ready，只不断发送通知"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v1",
      "invalid": false,
      "latency_ms": 20.670600002631545,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5304365158081055,
        "B": -1.7804365158081055,
        "C": -1.0304365158081055,
        "D": -1.4054365158081055
      },
      "prediction": "C",
      "prompt_tokens": 166,
      "question": "等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "把通知视为以后任何时刻都可消费的永久消息",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v2",
      "invalid": false,
      "latency_ms": 19.129799969960004,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.2755471467971802,
        "B": -1.7130471467971802,
        "C": -1.3380471467971802,
        "D": -1.3380471467971802
      },
      "prediction": "A",
      "prompt_tokens": 174,
      "question": "请分析以下实验情境。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "把通知视为以后任何时刻都可消费的永久消息"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v3",
      "invalid": false,
      "latency_ms": 19.03550000861287,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.1658782958984375,
        "B": -1.6033782958984375,
        "C": -1.4158782958984375,
        "D": -1.4783782958984375
      },
      "prediction": "A",
      "prompt_tokens": 181,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4KiB",
        "B": "128KiB",
        "C": "8KiB",
        "D": "32KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v1",
      "invalid": false,
      "latency_ms": 19.426000013481826,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.9734222888946533,
        "B": -1.2234222888946533,
        "C": -1.3484222888946533,
        "D": -1.2234222888946533
      },
      "prediction": "B",
      "prompt_tokens": 125,
      "question": "一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "32KiB",
        "B": "128KiB",
        "C": "4KiB",
        "D": "8KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v2",
      "invalid": false,
      "latency_ms": 18.597899994347245,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.770909309387207,
        "B": -1.145909309387207,
        "C": -1.395909309387207,
        "D": -1.395909309387207
      },
      "prediction": "B",
      "prompt_tokens": 133,
      "question": "请分析以下实验情境。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4KiB",
        "B": "32KiB",
        "C": "128KiB",
        "D": "8KiB"
      },
      "correct": true,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v3",
      "invalid": false,
      "latency_ms": 18.951800011564046,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.8007773160934448,
        "B": -1.1757773160934448,
        "C": -1.4257773160934448,
        "D": -1.3007773160934448
      },
      "prediction": "B",
      "prompt_tokens": 140,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页内偏移将不再需要任何位",
        "B": "虚拟页号相同保证物理页也相同",
        "C": "乙可能错误使用甲的物理页映射",
        "D": "旧翻译会自动变成乙的正确映射"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v1",
      "invalid": false,
      "latency_ms": 37.193199968896806,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.5080188512802124,
        "B": -1.6330188512802124,
        "C": -1.1330188512802124,
        "D": -1.3830188512802124
      },
      "prediction": "C",
      "prompt_tokens": 163,
      "question": "进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "虚拟页号相同保证物理页也相同",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "页内偏移将不再需要任何位",
        "D": "乙可能错误使用甲的物理页映射"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v2",
      "invalid": false,
      "latency_ms": 19.058500009123236,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3650132417678833,
        "B": -1.6775132417678833,
        "C": -1.2400132417678833,
        "D": -1.3650132417678833
      },
      "prediction": "C",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "乙可能错误使用甲的物理页映射",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "虚拟页号相同保证物理页也相同",
        "D": "页内偏移将不再需要任何位"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v3",
      "invalid": false,
      "latency_ms": 18.743200052995235,
      "mode": "qo-r4-likelihood",
      "option_scores": {
        "A": -1.3736212253570557,
        "B": -1.4986212253570557,
        "C": -1.2486212253570557,
        "D": -1.4986212253570557
      },
      "prediction": "C",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "空间局部性",
        "C": "线程退出顺序",
        "D": "进程标识的唯一性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v1",
      "invalid": false,
      "latency_ms": 21.0609000059776,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.561521053314209,
        "B": -1.436521053314209,
        "C": -1.186521053314209,
        "D": -1.436521053314209
      },
      "prediction": "C",
      "prompt_tokens": 145,
      "question": "程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "进程标识的唯一性",
        "B": "每个字节都必须使用单独磁盘",
        "C": "空间局部性",
        "D": "线程退出顺序"
      },
      "correct": true,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v2",
      "invalid": false,
      "latency_ms": 22.90130004985258,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5081576108932495,
        "B": -1.6331576108932495,
        "C": -1.1331576108932495,
        "D": -1.3831576108932495
      },
      "prediction": "C",
      "prompt_tokens": 153,
      "question": "请分析以下实验情境。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "每个字节都必须使用单独磁盘",
        "B": "线程退出顺序",
        "C": "进程标识的唯一性",
        "D": "空间局部性"
      },
      "correct": false,
      "family_id": "cpu_cache.002",
      "id": "cpu_cache.002.v3",
      "invalid": false,
      "latency_ms": 20.71740000974387,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4363404512405396,
        "B": -1.5613404512405396,
        "C": -1.1863404512405396,
        "D": -1.4363404512405396
      },
      "prediction": "C",
      "prompt_tokens": 160,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n程序顺序扫描按地址连续存放的字节数组。缓存每次装入64字节行，首次读取行内第一个字节后，随后读取同一行的相邻字节常能命中，主要利用什么？",
      "topic": "cpu_cache"
    }

    {
      "answer": "C",
      "choices": {
        "A": "62纳秒",
        "B": "3纳秒",
        "C": "5纳秒",
        "D": "60纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v1",
      "invalid": false,
      "latency_ms": 20.808400004170835,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5573360919952393,
        "B": -1.4323360919952393,
        "C": -1.3073360919952393,
        "D": -1.3073360919952393
      },
      "prediction": "C",
      "prompt_tokens": 121,
      "question": "单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "D",
      "choices": {
        "A": "62纳秒",
        "B": "60纳秒",
        "C": "3纳秒",
        "D": "5纳秒"
      },
      "correct": false,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v2",
      "invalid": false,
      "latency_ms": 20.92330000596121,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.366927146911621,
        "B": -1.491927146911621,
        "C": -1.366927146911621,
        "D": -1.366927146911621
      },
      "prediction": "A",
      "prompt_tokens": 129,
      "question": "请分析以下实验情境。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "5纳秒",
        "B": "62纳秒",
        "C": "60纳秒",
        "D": "3纳秒"
      },
      "correct": true,
      "family_id": "cpu_cache.005",
      "id": "cpu_cache.005.v3",
      "invalid": false,
      "latency_ms": 30.416599998716265,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3360332250595093,
        "B": -1.3360332250595093,
        "C": -1.4610332250595093,
        "D": -1.4610332250595093
      },
      "prediction": "A",
      "prompt_tokens": 136,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单级缓存每次访问先花2纳秒查缓存，命中率为95%，未命中再额外花60纳秒取数据。不考虑重叠，平均访问时间是多少？",
      "topic": "cpu_cache"
    }

    {
      "answer": "A",
      "choices": {
        "A": "路径解析找不到目标，形成悬空符号链接",
        "B": "符号链接自动变成目标文件完整内容副本",
        "C": "链接必定保留目标inode直到链接删除",
        "D": "系统会自动创建一个同内容的新目标文件"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v1",
      "invalid": false,
      "latency_ms": 20.631899998988956,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.379525899887085,
        "B": -1.504525899887085,
        "C": -1.442025899887085,
        "D": -1.317025899887085
      },
      "prediction": "D",
      "prompt_tokens": 153,
      "question": "符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "符号链接自动变成目标文件完整内容副本",
        "B": "路径解析找不到目标，形成悬空符号链接",
        "C": "系统会自动创建一个同内容的新目标文件",
        "D": "链接必定保留目标inode直到链接删除"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v2",
      "invalid": false,
      "latency_ms": 19.90979997208342,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3856226205825806,
        "B": -1.4481226205825806,
        "C": -1.5731226205825806,
        "D": -1.2606226205825806
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "请分析以下实验情境。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "系统会自动创建一个同内容的新目标文件",
        "B": "链接必定保留目标inode直到链接删除",
        "C": "路径解析找不到目标，形成悬空符号链接",
        "D": "符号链接自动变成目标文件完整内容副本"
      },
      "correct": false,
      "family_id": "files_io.005",
      "id": "files_io.005.v3",
      "invalid": false,
      "latency_ms": 19.242400012444705,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2270007133483887,
        "B": -1.4770007133483887,
        "C": -1.4770007133483887,
        "D": -1.4770007133483887
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n符号链接link保存路径target，target原指向一个普通文件。随后target文件名被删除且没有创建替代项。尝试按link打开目标通常会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "B",
      "choices": {
        "A": "立即变成1100字节",
        "B": "仍为100字节，单纯移动偏移不扩展文件",
        "C": "立即缩短为0字节",
        "D": "立即变成1000字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v1",
      "invalid": false,
      "latency_ms": 18.77810002770275,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2364461421966553,
        "B": -1.2364461421966553,
        "C": -1.6739461421966553,
        "D": -1.5489461421966553
      },
      "prediction": "A",
      "prompt_tokens": 141,
      "question": "普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "C",
      "choices": {
        "A": "立即变成1000字节",
        "B": "立即缩短为0字节",
        "C": "仍为100字节，单纯移动偏移不扩展文件",
        "D": "立即变成1100字节"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v2",
      "invalid": false,
      "latency_ms": 20.50230000168085,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2008754014968872,
        "B": -1.3258754014968872,
        "C": -1.5758754014968872,
        "D": -1.5758754014968872
      },
      "prediction": "A",
      "prompt_tokens": 149,
      "question": "请分析以下实验情境。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "立即变成1100字节",
        "B": "立即缩短为0字节",
        "C": "立即变成1000字节",
        "D": "仍为100字节，单纯移动偏移不扩展文件"
      },
      "correct": false,
      "family_id": "files_io.012",
      "id": "files_io.012.v3",
      "invalid": false,
      "latency_ms": 19.466500030830503,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.160946011543274,
        "B": -1.285946011543274,
        "C": -1.723446011543274,
        "D": -1.535946011543274
      },
      "prediction": "A",
      "prompt_tokens": 156,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n普通文件当前大小100字节。程序仅成功执行lseek，把偏移移动到1000字节位置，之后没有写入。文件逻辑大小会怎样？",
      "topic": "files_io"
    }

    {
      "answer": "D",
      "choices": {
        "A": "没有页面能被淘汰",
        "B": "页丙",
        "C": "页甲",
        "D": "页乙"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v1",
      "invalid": false,
      "latency_ms": 21.65819995570928,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.0577125549316406,
        "B": -1.8077125549316406,
        "C": -1.2452125549316406,
        "D": -1.6827125549316406
      },
      "prediction": "A",
      "prompt_tokens": 148,
      "question": "简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "页乙",
        "B": "页甲",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v2",
      "invalid": false,
      "latency_ms": 27.384899964090437,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2776068449020386,
        "B": -1.8401068449020386,
        "C": -1.4651068449020386,
        "D": -1.1526068449020386
      },
      "prediction": "D",
      "prompt_tokens": 156,
      "question": "请分析以下实验情境。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页甲",
        "B": "页乙",
        "C": "页丙",
        "D": "没有页面能被淘汰"
      },
      "correct": false,
      "family_id": "page_replacement.004",
      "id": "page_replacement.004.v3",
      "invalid": false,
      "latency_ms": 20.285400038119406,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2321412563323975,
        "B": -1.9821412563323975,
        "C": -1.4821412563323975,
        "D": -1.1071412563323975
      },
      "prediction": "D",
      "prompt_tokens": 163,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n简化Clock算法的环顺序为甲、乙、丙，指针当前在甲。引用位依次为1、0、1。规则为遇1清零并前进，遇0淘汰，扫描期间无访问。此次淘汰谁？",
      "topic": "page_replacement"
    }

    {
      "answer": "A",
      "choices": {
        "A": "把需要保留的新内容写入交换空间等后备存储",
        "B": "仅清除引用位就等同于保存数据",
        "C": "直接丢弃新内容并假定以后能恢复",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v1",
      "invalid": false,
      "latency_ms": 20.756499958224595,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5928603410720825,
        "B": -1.6553603410720825,
        "C": -1.2178603410720825,
        "D": -1.2178603410720825
      },
      "prediction": "C",
      "prompt_tokens": 158,
      "question": "内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "仅清除引用位就等同于保存数据",
        "B": "把需要保留的新内容写入交换空间等后备存储",
        "C": "只删除进程名称即可保存页面",
        "D": "直接丢弃新内容并假定以后能恢复"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v2",
      "invalid": false,
      "latency_ms": 20.994799968320876,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.423008680343628,
        "B": -1.548008680343628,
        "C": -1.423008680343628,
        "D": -1.235508680343628
      },
      "prediction": "D",
      "prompt_tokens": 166,
      "question": "请分析以下实验情境。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "C",
      "choices": {
        "A": "直接丢弃新内容并假定以后能恢复",
        "B": "仅清除引用位就等同于保存数据",
        "C": "把需要保留的新内容写入交换空间等后备存储",
        "D": "只删除进程名称即可保存页面"
      },
      "correct": false,
      "family_id": "page_replacement.005",
      "id": "page_replacement.005.v3",
      "invalid": false,
      "latency_ms": 30.1405000500381,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4307254552841187,
        "B": -1.6807254552841187,
        "C": -1.3682254552841187,
        "D": -1.1807254552841187
      },
      "prediction": "D",
      "prompt_tokens": 173,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n内核准备回收一个已修改的匿名页面，页面的新内容尚无其他副本，进程以后还需要它，且交换空间可用。复用该页框前必须保证什么？",
      "topic": "page_replacement"
    }

    {
      "answer": "B",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "程序计数器、寄存器和栈指针",
        "C": "所有线程共用且数值必须相同的程序计数器",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v1",
      "invalid": false,
      "latency_ms": 19.907099951524287,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.3971750736236572,
        "B": -1.3971750736236572,
        "C": -1.0221750736236572,
        "D": -2.0221750736236572
      },
      "prediction": "C",
      "prompt_tokens": 147,
      "question": "调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "整个进程唯一的一份可执行文件路径",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "程序计数器、寄存器和栈指针",
        "D": "机器上全部磁盘分区表"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v2",
      "invalid": false,
      "latency_ms": 22.39009999902919,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2388228178024292,
        "B": -1.4263228178024292,
        "C": -1.3638228178024292,
        "D": -1.6138228178024292
      },
      "prediction": "A",
      "prompt_tokens": 155,
      "question": "请分析以下实验情境。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "机器上全部磁盘分区表",
        "B": "所有线程共用且数值必须相同的程序计数器",
        "C": "整个进程唯一的一份可执行文件路径",
        "D": "程序计数器、寄存器和栈指针"
      },
      "correct": false,
      "family_id": "processes_threads.003",
      "id": "processes_threads.003.v3",
      "invalid": false,
      "latency_ms": 20.05970000755042,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1875970363616943,
        "B": -1.4375970363616943,
        "C": -1.3125970363616943,
        "D": -1.7500970363616943
      },
      "prediction": "A",
      "prompt_tokens": 162,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n调试器暂停同一进程中的两个线程，发现它们正在不同函数中执行。为了让二者分别恢复，哪组状态通常需要按线程分别保存？",
      "topic": "processes_threads"
    }

    {
      "answer": "A",
      "choices": {
        "A": "管道提供字节流，读取边界不保证等于两次写入边界",
        "B": "子进程只能看到父进程的变量名",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v1",
      "invalid": false,
      "latency_ms": 19.27750004688278,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.7830926179885864,
        "B": -1.6580926179885864,
        "C": -1.0330926179885864,
        "D": -1.2830926179885864
      },
      "prediction": "C",
      "prompt_tokens": 171,
      "question": "父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "B",
      "choices": {
        "A": "每次读取必定恰好对应一次写入",
        "B": "管道提供字节流，读取边界不保证等于两次写入边界",
        "C": "管道中的字节会自动变成两个带长度的对象",
        "D": "子进程只能看到父进程的变量名"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v2",
      "invalid": false,
      "latency_ms": 20.044000004418194,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5807723999023438,
        "B": -1.5182723999023438,
        "C": -1.2682723999023438,
        "D": -1.2682723999023438
      },
      "prediction": "C",
      "prompt_tokens": 179,
      "question": "请分析以下实验情境。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "C",
      "choices": {
        "A": "子进程只能看到父进程的变量名",
        "B": "管道中的字节会自动变成两个带长度的对象",
        "C": "管道提供字节流，读取边界不保证等于两次写入边界",
        "D": "每次读取必定恰好对应一次写入"
      },
      "correct": false,
      "family_id": "processes_threads.011",
      "id": "processes_threads.011.v3",
      "invalid": false,
      "latency_ms": 20.51850000862032,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5254205465316772,
        "B": -1.4004205465316772,
        "C": -1.4004205465316772,
        "D": -1.2754205465316772
      },
      "prediction": "D",
      "prompt_tokens": 186,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n父子进程通过普通UNIX管道通信。父进程先写2字节再写3字节，子进程用足够大的缓冲区读取。没有消息分帧协议时，哪项理解正确？",
      "topic": "processes_threads"
    }

    {
      "answer": "D",
      "choices": {
        "A": "甲必须运行到时刻9",
        "B": "CPU空闲到甲乙剩余时间相等",
        "C": "让甲乙在同一核心同时执行",
        "D": "暂停剩余7毫秒的甲，先运行乙"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v1",
      "invalid": false,
      "latency_ms": 20.242400001734495,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2077375650405884,
        "B": -1.4577375650405884,
        "C": -1.2077375650405884,
        "D": -1.8327375650405884
      },
      "prediction": "A",
      "prompt_tokens": 168,
      "question": "单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "暂停剩余7毫秒的甲，先运行乙",
        "B": "让甲乙在同一核心同时执行",
        "C": "甲必须运行到时刻9",
        "D": "CPU空闲到甲乙剩余时间相等"
      },
      "correct": true,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v2",
      "invalid": false,
      "latency_ms": 21.686599997337908,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1962711811065674,
        "B": -1.4462711811065674,
        "C": -1.3212711811065674,
        "D": -1.6962711811065674
      },
      "prediction": "A",
      "prompt_tokens": 176,
      "question": "请分析以下实验情境。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "让甲乙在同一核心同时执行",
        "B": "暂停剩余7毫秒的甲，先运行乙",
        "C": "CPU空闲到甲乙剩余时间相等",
        "D": "甲必须运行到时刻9"
      },
      "correct": false,
      "family_id": "scheduling.003",
      "id": "scheduling.003.v3",
      "invalid": false,
      "latency_ms": 20.124299975577742,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.207794189453125,
        "B": -1.457794189453125,
        "C": -1.207794189453125,
        "D": -1.832794189453125
      },
      "prediction": "A",
      "prompt_tokens": 183,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核采用最短剩余时间优先且切换无开销。甲在时刻0到达，需要9毫秒CPU。时刻2只有新作业乙到达，需要3毫秒。此时应该如何调度？",
      "topic": "scheduling"
    }

    {
      "answer": "A",
      "choices": {
        "A": "6毫秒",
        "B": "3毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": true,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v1",
      "invalid": false,
      "latency_ms": 23.295699968002737,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2843912839889526,
        "B": -1.6593912839889526,
        "C": -1.2843912839889526,
        "D": -1.4093912839889526
      },
      "prediction": "A",
      "prompt_tokens": 151,
      "question": "单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "B",
      "choices": {
        "A": "3毫秒",
        "B": "6毫秒",
        "C": "0毫秒",
        "D": "9毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v2",
      "invalid": false,
      "latency_ms": 22.52020000014454,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.35188627243042,
        "B": -1.72688627243042,
        "C": -1.22688627243042,
        "D": -1.35188627243042
      },
      "prediction": "C",
      "prompt_tokens": 159,
      "question": "请分析以下实验情境。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "C",
      "choices": {
        "A": "0毫秒",
        "B": "9毫秒",
        "C": "6毫秒",
        "D": "3毫秒"
      },
      "correct": false,
      "family_id": "scheduling.004",
      "id": "scheduling.004.v3",
      "invalid": false,
      "latency_ms": 20.977399952244014,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1885989904403687,
        "B": -1.5635989904403687,
        "C": -1.4385989904403687,
        "D": -1.4385989904403687
      },
      "prediction": "A",
      "prompt_tokens": 166,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n单核轮转队列初始为甲、乙、丙，三者均在时刻0到达且各需至少10毫秒CPU。时间片为3毫秒，无切换开销。以首次获得CPU减去到达时刻定义响应时间，丙的响应时间是多少？",
      "topic": "scheduling"
    }

    {
      "answer": "D",
      "choices": {
        "A": "文件链接计数",
        "B": "页内偏移",
        "C": "CPU译码时间",
        "D": "寻道时间"
      },
      "correct": true,
      "family_id": "storage.001",
      "id": "storage.001.v1",
      "invalid": false,
      "latency_ms": 19.29790002759546,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.8059258460998535,
        "B": -1.8059258460998535,
        "C": -1.2434258460998535,
        "D": -0.9934259057044983
      },
      "prediction": "D",
      "prompt_tokens": 119,
      "question": "机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "寻道时间",
        "B": "CPU译码时间",
        "C": "文件链接计数",
        "D": "页内偏移"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v2",
      "invalid": false,
      "latency_ms": 20.11570002650842,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.7941542863845825,
        "B": -1.7941542863845825,
        "C": -1.6066542863845825,
        "D": -0.7941542863845825
      },
      "prediction": "D",
      "prompt_tokens": 127,
      "question": "请分析以下实验情境。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "页内偏移",
        "B": "寻道时间",
        "C": "文件链接计数",
        "D": "CPU译码时间"
      },
      "correct": false,
      "family_id": "storage.001",
      "id": "storage.001.v3",
      "invalid": false,
      "latency_ms": 20.069199963472784,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6615562438964844,
        "B": -1.7865562438964844,
        "C": -1.2865562438964844,
        "D": -1.0365562438964844
      },
      "prediction": "D",
      "prompt_tokens": 134,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n机械硬盘要读取另一个柱面上的扇区，磁头组件必须先移动到对应磁道。这段由磁头移动产生的时间称为什么？",
      "topic": "storage"
    }

    {
      "answer": "C",
      "choices": {
        "A": "先永久删除提交记录，再开始描述事务",
        "B": "先覆盖正式元数据，再决定是否保存任何日志",
        "C": "先持久化日志内容及提交记录，再写正式元数据位置",
        "D": "日志只存在于用户缓冲区就算已经持久提交"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v1",
      "invalid": false,
      "latency_ms": 24.137900036294013,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6448416709899902,
        "B": -1.6448416709899902,
        "C": -1.2698416709899902,
        "D": -1.1448416709899902
      },
      "prediction": "D",
      "prompt_tokens": 161,
      "question": "一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "D",
      "choices": {
        "A": "日志只存在于用户缓冲区就算已经持久提交",
        "B": "先永久删除提交记录，再开始描述事务",
        "C": "先覆盖正式元数据，再决定是否保存任何日志",
        "D": "先持久化日志内容及提交记录，再写正式元数据位置"
      },
      "correct": true,
      "family_id": "storage.011",
      "id": "storage.011.v2",
      "invalid": false,
      "latency_ms": 21.346300025470555,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5364824533462524,
        "B": -1.5364824533462524,
        "C": -1.5364824533462524,
        "D": -1.0989824533462524
      },
      "prediction": "D",
      "prompt_tokens": 169,
      "question": "请分析以下实验情境。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "A",
      "choices": {
        "A": "先持久化日志内容及提交记录，再写正式元数据位置",
        "B": "日志只存在于用户缓冲区就算已经持久提交",
        "C": "先永久删除提交记录，再开始描述事务",
        "D": "先覆盖正式元数据，再决定是否保存任何日志"
      },
      "correct": false,
      "family_id": "storage.011",
      "id": "storage.011.v3",
      "invalid": false,
      "latency_ms": 20.732400007545948,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.5963773727416992,
        "B": -1.4088773727416992,
        "C": -1.3463773727416992,
        "D": -1.2838773727416992
      },
      "prediction": "D",
      "prompt_tokens": 176,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个简化预写日志文件系统要提交元数据事务。日志协议要求提交记录持久化后才覆盖正式元数据块，底层写屏障有效。正确的主要顺序是什么？",
      "topic": "storage"
    }

    {
      "answer": "B",
      "choices": {
        "A": "2",
        "B": "1",
        "C": "4",
        "D": "0"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v1",
      "invalid": false,
      "latency_ms": 19.415299990214407,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2038954496383667,
        "B": -1.7038954496383667,
        "C": -1.2038954496383667,
        "D": -1.5788954496383667
      },
      "prediction": "A",
      "prompt_tokens": 118,
      "question": "教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "2",
        "B": "0",
        "C": "1",
        "D": "4"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v2",
      "invalid": false,
      "latency_ms": 20.105800009332597,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1081912517547607,
        "B": -1.6081912517547607,
        "C": -1.3581912517547607,
        "D": -1.6081912517547607
      },
      "prediction": "A",
      "prompt_tokens": 126,
      "question": "请分析以下实验情境。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4",
        "B": "0",
        "C": "2",
        "D": "1"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.001",
      "id": "synchronization_deadlock.001.v3",
      "invalid": false,
      "latency_ms": 22.8552000480704,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.0190763473510742,
        "B": -1.3940763473510742,
        "C": -1.3940763473510742,
        "D": -2.019076347351074
      },
      "prediction": "A",
      "prompt_tokens": 133,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n教学计数器初值为0。两线程各用分开的读、加1、写操作更新一次，执行顺序明确为甲读0、乙读0、甲写1、乙写1。结束值是多少？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "C",
      "choices": {
        "A": "使用与等待线程毫无关联的另一把锁",
        "B": "把通知视为以后任何时刻都可消费的永久消息",
        "C": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "D": "永远不更新ready，只不断发送通知"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v1",
      "invalid": false,
      "latency_ms": 22.02870004111901,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.282909631729126,
        "B": -1.720409631729126,
        "C": -1.157909631729126,
        "D": -1.532909631729126
      },
      "prediction": "C",
      "prompt_tokens": 166,
      "question": "等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "把通知视为以后任何时刻都可消费的永久消息",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者"
      },
      "correct": false,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v2",
      "invalid": false,
      "latency_ms": 20.118199987336993,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.195594310760498,
        "B": -1.633094310760498,
        "C": -1.445594310760498,
        "D": -1.383094310760498
      },
      "prediction": "A",
      "prompt_tokens": 174,
      "question": "请分析以下实验情境。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "A",
      "choices": {
        "A": "用保护谓词的同一互斥锁更新ready，并按协议通知等待者",
        "B": "永远不更新ready，只不断发送通知",
        "C": "使用与等待线程毫无关联的另一把锁",
        "D": "把通知视为以后任何时刻都可消费的永久消息"
      },
      "correct": true,
      "family_id": "synchronization_deadlock.008",
      "id": "synchronization_deadlock.008.v3",
      "invalid": false,
      "latency_ms": 19.772799976635724,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1221776008605957,
        "B": -1.5596776008605957,
        "C": -1.4971776008605957,
        "D": -1.4971776008605957
      },
      "prediction": "A",
      "prompt_tokens": 181,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n等待线程按谓词ready决定是否睡眠。为配合条件变量避免检查与睡眠之间丢失通知，写线程应怎样更新ready？",
      "topic": "synchronization_deadlock"
    }

    {
      "answer": "D",
      "choices": {
        "A": "4KiB",
        "B": "128KiB",
        "C": "8KiB",
        "D": "32KiB"
      },
      "correct": true,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v1",
      "invalid": false,
      "latency_ms": 20.16469999216497,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.9172322750091553,
        "B": -1.5422322750091553,
        "C": -1.2922322750091553,
        "D": -1.0422322750091553
      },
      "prediction": "D",
      "prompt_tokens": 125,
      "question": "一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "32KiB",
        "B": "128KiB",
        "C": "4KiB",
        "D": "8KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v2",
      "invalid": false,
      "latency_ms": 19.533100014086813,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.7214045524597168,
        "B": -1.5339045524597168,
        "C": -1.2839045524597168,
        "D": -1.1589045524597168
      },
      "prediction": "D",
      "prompt_tokens": 133,
      "question": "请分析以下实验情境。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "B",
      "choices": {
        "A": "4KiB",
        "B": "32KiB",
        "C": "128KiB",
        "D": "8KiB"
      },
      "correct": false,
      "family_id": "virtual_memory.005",
      "id": "virtual_memory.005.v3",
      "invalid": false,
      "latency_ms": 19.085499981883913,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.6357789039611816,
        "B": -1.5107789039611816,
        "C": -1.3857789039611816,
        "D": -1.1357789039611816
      },
      "prediction": "D",
      "prompt_tokens": 140,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n一个教学机虚拟地址为24位、按字节寻址，页大小4KiB，使用覆盖整个虚拟空间的单级页表，每项8字节。该页表大小是多少？",
      "topic": "virtual_memory"
    }

    {
      "answer": "C",
      "choices": {
        "A": "页内偏移将不再需要任何位",
        "B": "虚拟页号相同保证物理页也相同",
        "C": "乙可能错误使用甲的物理页映射",
        "D": "旧翻译会自动变成乙的正确映射"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v1",
      "invalid": false,
      "latency_ms": 19.228700024541467,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.4262661933898926,
        "B": -1.6762661933898926,
        "C": -1.0512661933898926,
        "D": -1.5512661933898926
      },
      "prediction": "C",
      "prompt_tokens": 163,
      "question": "进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "D",
      "choices": {
        "A": "虚拟页号相同保证物理页也相同",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "页内偏移将不再需要任何位",
        "D": "乙可能错误使用甲的物理页映射"
      },
      "correct": false,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v2",
      "invalid": false,
      "latency_ms": 19.84309998806566,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.2624602317810059,
        "B": -1.7624602317810059,
        "C": -1.2624602317810059,
        "D": -1.3874602317810059
      },
      "prediction": "A",
      "prompt_tokens": 171,
      "question": "请分析以下实验情境。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }

    {
      "answer": "A",
      "choices": {
        "A": "乙可能错误使用甲的物理页映射",
        "B": "旧翻译会自动变成乙的正确映射",
        "C": "虚拟页号相同保证物理页也相同",
        "D": "页内偏移将不再需要任何位"
      },
      "correct": true,
      "family_id": "virtual_memory.010",
      "id": "virtual_memory.010.v3",
      "invalid": false,
      "latency_ms": 19.53059999505058,
      "mode": "qo-r8-likelihood",
      "option_scores": {
        "A": -1.1369377374649048,
        "B": -1.5119377374649048,
        "C": -1.3869377374649048,
        "D": -1.6369377374649048
      },
      "prediction": "A",
      "prompt_tokens": 178,
      "question": "阅读下面的系统运行记录，再选择符合条件的一项。\n进程甲和乙的虚拟页号均为5，却映射到不同物理页。TLB无地址空间标识，系统切换进程后又保留甲的旧翻译。若直接复用旧条目，会出现什么问题？",
      "topic": "virtual_memory"
    }
