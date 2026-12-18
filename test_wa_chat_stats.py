import unittest

from wa_chat_stats import parse, summarise

ANDROID = """31/12/26, 21.41 - Messages are end-to-end encrypted
31/12/26, 21.42 - Ani: Halo, besok jadi?
31/12/26, 21.43 - Budi: Jadi. Aku bawa
dokumennya sekalian.
31/12/26, 21.44 - Ani: <Media omitted>
"""
IOS = """[31/12/26, 21.42.00] Ani: Halo
[31/12/26, 21.43.00] Budi: Hai juga
"""


class TestWaChatStats(unittest.TestCase):
    def test_android_multiline_and_system(self):
        messages = parse(ANDROID)
        summary = summarise(messages)
        self.assertEqual(summary["total_messages"], 3)
        self.assertEqual(summary["system_notices"], 1)
        self.assertEqual(summary["media_omitted"], 1)
        self.assertEqual(summary["per_sender"], {"Ani": 2, "Budi": 1})
        self.assertIn("dokumennya", messages[2]["text"])

    def test_ios_format(self):
        summary = summarise(parse(IOS))
        self.assertEqual(summary["total_messages"], 2)


if __name__ == "__main__":
    unittest.main()
