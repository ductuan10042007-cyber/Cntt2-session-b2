
import unittest
import subprocess
import sys

from hang_cho import WaitingLine, make_line


class TestWaitingLine(unittest.TestCase):

    def test_make_line(self):
        line = make_line()

        self.assertEqual(
            line.to_text(),
            "VP001 -> VP002 -> VP003 -> VP004 -> None"
        )
        self.assertEqual(line.size, 4)
        self.assertEqual(line.head.value, "VP001")
        self.assertEqual(line.tail.value, "VP004")

    def test_append(self):
        line = WaitingLine()

        line.append("VP001")
        line.append("VP002")

        self.assertEqual(line.to_text(), "VP001 -> VP002 -> None")
        self.assertEqual(line.size, 2)
        self.assertEqual(line.tail.value, "VP002")

    def test_remove_first(self):
        line = make_line()

        result = line.remove_first()

        self.assertEqual(result, "VP001")
        self.assertEqual(line.to_text(), "VP002 -> VP003 -> VP004 -> None")
        self.assertEqual(line.size, 3)
        self.assertEqual(line.head.value, "VP002")
        self.assertEqual(line.tail.value, "VP004")

    def test_remove_first_empty(self):
        line = WaitingLine()

        with self.assertRaisesRegex(
            IndexError,
            "danh sách rỗng, không có phần tử để lấy"
        ):
            line.remove_first()

        self.assertIsNone(line.head)
        self.assertIsNone(line.tail)
        self.assertEqual(line.size, 0)

    def test_remove_last(self):
        line = make_line()

        result = line.remove("VP004")

        self.assertTrue(result)
        self.assertEqual(line.to_text(), "VP001 -> VP002 -> VP003 -> None")
        self.assertEqual(line.size, 3)
        self.assertEqual(line.tail.value, "VP003")
        self.assertIsNone(line.tail.next)

        line.append("VP005")

        self.assertEqual(
            line.to_text(),
            "VP001 -> VP002 -> VP003 -> VP005 -> None"
        )
        self.assertEqual(line.tail.value, "VP005")

    def test_remove_head(self):
        line = make_line()

        self.assertTrue(line.remove("VP001"))
        self.assertEqual(line.head.value, "VP002")
        self.assertEqual(line.size, 3)

    def test_remove_middle(self):
        line = make_line()

        self.assertTrue(line.remove("VP002"))

        self.assertEqual(
            line.to_text(),
            "VP001 -> VP003 -> VP004 -> None"
        )
        self.assertEqual(line.size, 3)
        self.assertEqual(line.tail.value, "VP004")

    def test_remove_only_node(self):
        line = WaitingLine()
        line.append("VP001")

        self.assertTrue(line.remove("VP001"))

        self.assertIsNone(line.head)
        self.assertIsNone(line.tail)
        self.assertEqual(line.size, 0)

    def test_remove_not_found(self):
        line = make_line()

        self.assertFalse(line.remove("VP999"))
        self.assertEqual(line.size, 4)
        self.assertEqual(line.tail.value, "VP004")

    def test_remove_empty(self):
        line = WaitingLine()

        self.assertFalse(line.remove("VP001"))
        self.assertIsNone(line.head)
        self.assertIsNone(line.tail)
        self.assertEqual(line.size, 0)

    def test_get_number(self):
        line = make_line()

        ticket = line.get_number()

        self.assertEqual(ticket, "VP005")
        self.assertEqual(line.size, 5)
        self.assertEqual(line.tail.value, "VP005")

    def test_no_reuse_ticket(self):
        line = make_line()

        line.remove_first()
        line.remove_first()
        line.remove_first()
        line.remove_first()

        ticket = line.get_number()

        self.assertEqual(ticket, "VP005")
        self.assertEqual(line.to_text(), "VP005 -> None")
        self.assertEqual(line.head.value, "VP005")
        self.assertEqual(line.tail.value, "VP005")

    def test_find_position(self):
        line = make_line()

        self.assertEqual(line.find_position("VP001"), 1)
        self.assertEqual(line.find_position("VP003"), 3)
        self.assertEqual(line.find_position("VP999"), -1)

    def test_main_cli(self):
        inputs = "9\n1\n3\n3\n2\n4\nvp003\n5\nvp005\n5\nvp004\n1\n6\n"

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=inputs,
            text=True,
            capture_output=True,
            timeout=10
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Lựa chọn không hợp lệ", result.stdout)
        self.assertIn("Không còn khách trong hàng chờ.", result.stdout)
        self.assertIn("Đã cấp số VP005.", result.stdout)
        self.assertIn("VP003 đang ở vị trí 1", result.stdout)
        self.assertIn("Không tìm thấy số thứ tự VP005", result.stdout)
        self.assertIn("Đã xóa khách số VP004", result.stdout)


if __name__ == "__main__":
    unittest.main()
