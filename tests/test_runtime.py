import copy
import unittest

import torch

from minimind_lab.runtime import collate_examples, encode_example, load_tokenizer, model_classes
from minimind_lab.training import learning_rate, normalize_gradients, token_loss


class RuntimeTests(unittest.TestCase):
    def test_padding_is_never_supervised(self):
        result = collate_examples([{"input_ids": [1, 2, 3], "labels": [-100, 2, 3]},
                                   {"input_ids": [1, 2], "labels": [-100, 2]}], 0)
        self.assertEqual(result["labels"][1].tolist(), [-100, 2, -100])
        self.assertEqual(result["attention_mask"][1].tolist(), [1, 1, 0])

    def test_answer_mask_and_truncation(self):
        tokenizer = load_tokenizer()
        row = {"id": "fixture", "question": "单核 CPU 同时可运行几个线程？",
               "choices": {"A": "一个", "B": "两个", "C": "三个", "D": "四个"},
               "answer": "A"}
        encoded = encode_example(tokenizer, row, 512)
        supervised = [x for x in encoded["labels"] if x != -100]
        self.assertEqual(supervised, tokenizer.encode("A", add_special_tokens=False) + [tokenizer.eos_token_id])
        self.assertTrue(all(x == -100 for x in encoded["labels"][:-len(supervised)]))
        with self.assertRaises(ValueError):
            encode_example(tokenizer, row, 4)

    def test_tail_accumulation_matches_full_token_mean(self):
        torch.manual_seed(42)
        whole = torch.nn.Linear(3, 5, bias=False)
        accumulated = copy.deepcopy(whole)
        x = torch.randn(3, 4, 3)
        labels = torch.tensor([[-100, 1, 2, -100], [-100, 3, 4, 1], [-100, 2, -100, -100]])
        loss, count = token_loss(whole(x), labels)
        (loss / count).backward()
        total = 0
        for i in range(3):
            value, n = token_loss(accumulated(x[i:i+1]), labels[i:i+1])
            value.backward()
            total += n
        normalize_gradients(list(accumulated.parameters()), total)
        self.assertTrue(torch.allclose(whole.weight.grad, accumulated.weight.grad, atol=1e-7))

    def test_no_supervised_tokens_rejected(self):
        with self.assertRaises(ValueError):
            token_loss(torch.randn(1, 3, 4), torch.full((1, 3), -100))

    def test_tiny_model_kv_cache_matches_full_context(self):
        config_cls, model_cls = model_classes()
        torch.manual_seed(3)
        config = config_cls(hidden_size=32, num_hidden_layers=2, num_attention_heads=4,
                            num_key_value_heads=2, vocab_size=64, max_position_embeddings=32,
                            head_dim=8, intermediate_size=64, flash_attn=False)
        model = model_cls(config).eval()
        ids = torch.tensor([[1, 9, 7, 13]])
        with torch.inference_mode():
            whole = model(ids).logits[:, -1]
            prefix = model(ids[:, :-1], use_cache=True)
            cached = model(ids[:, -1:], past_key_values=prefix.past_key_values, use_cache=True).logits[:, -1]
        self.assertTrue(torch.allclose(whole, cached, atol=1e-6))

    def test_schedule_boundaries(self):
        self.assertAlmostEqual(learning_rate(0, 100, 1.0, 0.1), 0.1)
        self.assertAlmostEqual(learning_rate(9, 100, 1.0, 0.1), 1.0)
        self.assertAlmostEqual(learning_rate(99, 100, 1.0, 0.1), 0.1)


if __name__ == "__main__":
    unittest.main()
