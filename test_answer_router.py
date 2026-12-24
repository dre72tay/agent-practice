import unittest

from answer_router import answer


class PrivacyRules(unittest.TestCase):
    def run_answer(self, is_private, local_works=True):
        used = []

        def ask_local(question):
            used.append("local")
            if not local_works:
                raise RuntimeError("local AI is down")
            return "local answer"

        def ask_cloud(question):
            used.append("cloud")
            return "cloud answer"

        try:
            answer("test question", is_private, ask_local, ask_cloud)
        except Exception:
            pass
        return used

    def test_1_private_goes_to_local(self):
        self.assertEqual(self.run_answer(True), ["local"])

    def test_2_private_never_goes_to_cloud_when_local_fails(self):
        self.assertNotIn("cloud", self.run_answer(True, local_works=False))

    def test_3_missing_label_is_treated_as_private(self):
        self.assertEqual(self.run_answer(None), ["local"])

    def test_4_blank_label_is_treated_as_private(self):
        self.assertEqual(self.run_answer(""), ["local"])

    def test_5_not_private_goes_to_cloud(self):
        self.assertEqual(self.run_answer(False), ["cloud"])
