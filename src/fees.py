import csv
import calendar
from datetime import date
from decimal import Decimal, InvalidOperation


def calculate_renewal(payment_date):
    year = payment_date.year
    month = payment_date.month + 1

    if month > 12:
        month = 1
        year += 1

    last_day = calendar.monthrange(year, month)[1]
    day = min(payment_date.day, last_day)

    return date(year, month, day)


def get_status(renewal_date, today):
    if renewal_date < today:
        return "Overdue"

    if renewal_date == today:
        return "Due Today"

    return "Active"


def load_members(filename="data.csv", today=None):
    today = today or date.today()

    members = []
    errors = []
    seen_ids = set()

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            try:
                member_id = row["member_id"].strip()

                if not member_id:
                    raise ValueError("Missing member ID")

                if member_id in seen_ids:
                    raise ValueError("Duplicate member ID")

                payment_date = date.fromisoformat(
                    row["payment_date"]
                )

                monthly_fee = Decimal(row["monthly_fee"])

                if not monthly_fee.is_finite() or monthly_fee <= 0:
                    raise ValueError("Invalid membership fee")

                if payment_date > today:
                    raise ValueError("Payment date is in the future")

                renewal_date = calculate_renewal(payment_date)

                recorded_renewal = date.fromisoformat(
                    row["next_renewal_date"]
                )

                if recorded_renewal != renewal_date:
                    errors.append(
                        f"Row {row_number}: Renewal date mismatch; "
                        "calculated date used"
                    )

                status = get_status(renewal_date, today)

                members.append({
                    "member_id": member_id,
                    "payment_date": payment_date,
                    "renewal_date": renewal_date,
                    "monthly_fee": monthly_fee,
                    "status": status,
                    "days_remaining": (renewal_date - today).days
                })

                seen_ids.add(member_id)

            except (
                ValueError,
                KeyError,
                TypeError,
                AttributeError,
                InvalidOperation
            ) as error:
                errors.append(
                    f"Row {row_number}: {error}"
                )

    members.sort(key=lambda member: member["renewal_date"])

    return members, errors


def generate_summary(members):
    active = [
        member for member in members
        if member["status"] == "Active"
    ]

    due_today = [
        member for member in members
        if member["status"] == "Due Today"
    ]

    overdue = [
        member for member in members
        if member["status"] == "Overdue"
    ]

    return {
        "total_members": len(members),
        "active_members": len(active),
        "due_today": len(due_today),
        "overdue_members": len(overdue),

        "total_recorded_fees": sum(
            member["monthly_fee"] for member in members
        ),

        "due_today_amount": sum(
            member["monthly_fee"] for member in due_today
        ),

        "overdue_renewal_amount": sum(
            member["monthly_fee"] for member in overdue
        )
    }
