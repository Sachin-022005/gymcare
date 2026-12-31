import unittest
import tempfile
from pathlib import Path
from datetime import date

from src.fees import (
    calculate_renewal,
    get_status,
    load_members,
    generate_summary
)


class TestMembershipFees(unittest.TestCase):

    def test_normal_renewal(self):
        self.assertEqual(
            calculate_renewal(date(2027, 1, 15)),
            date(2027, 2, 15)
        )

    def test_year_change(self):
        self.assertEqual(
            calculate_renewal(date(2026, 12, 15)),
            date(2027, 1, 15)
        )

    def test_month_end(self):
        self.assertEqual(
            calculate_renewal(date(2027, 1, 31)),
            date(2027, 2, 28)
        )

    def test_leap_year(self):
        self.assertEqual(
            calculate_renewal(date(2028, 1, 31)),
            date(2028, 2, 29)
        )

    def test_active_membership(self):
        self.assertEqual(
            get_status(
                date(2027, 1, 10),
                date(2027, 1, 1)
            ),
            "Active"
        )

    def test_due_today(self):
        self.assertEqual(
            get_status(
                date(2027, 1, 1),
                date(2027, 1, 1)
            ),
            "Due Today"
        )

    def test_overdue_membership(self):
        self.assertEqual(
            get_status(
                date(2027, 1, 1),
                date(2027, 1, 5)
            ),
            "Overdue"
        )

    def test_invalid_csv_row(self):

        with tempfile.TemporaryDirectory() as directory:

            filename = Path(directory) / "test.csv"

            filename.write_text(
                "member_id,payment_date,"
                "next_renewal_date,monthly_fee\n"
                "TEST001,2026-12-01,2027-01-01,1500\n"
                "TEST002,invalid-date,2027-01-05,1500\n",
                encoding="utf-8"
            )

            members, errors = load_members(
                filename,
                today=date(2027, 1, 1)
            )

            self.assertEqual(len(members), 1)
            self.assertEqual(len(errors), 1)

            summary = generate_summary(members)

            self.assertEqual(summary["due_today"], 1)
            self.assertEqual(
                summary["total_recorded_fees"],
                1500
            )


if __name__ == "__main__":
    unittest.main()
