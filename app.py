
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
from datetime import timezone, timedelta
from pathlib import Path
from html import escape

from src.fees import load_members, generate_summary
from src.maintenance import (
    load_equipment,
    generate_equipment_summary
)

BASE_DIR = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))


def safe(value):
    return escape(str(value), quote=True)


def money(value):
    return f"₹{value:,.0f}"


def build_dashboard():
    today = datetime.now(IST).date()

    members, errors = load_members(
        BASE_DIR / "data.csv",
        today=today
    )

    summary = generate_summary(members)

    equipment = load_equipment(
        BASE_DIR / "equipment.csv"
    )

    equipment_summary = generate_equipment_summary(
        equipment
    )

    member_rows = ""

    for member in members:
        status = member["status"]
        status_class = status.lower().replace(" ", "-")

        member_rows += f"""
        <tr data-status="{safe(status)}">
            <td>{safe(member['member_id'])}</td>
            <td>{member['payment_date']:%d %b %Y}</td>
            <td>{member['renewal_date']:%d %b %Y}</td>
            <td>{money(member['monthly_fee'])}</td>
            <td>{member['days_remaining']}</td>
            <td>
                <span class="status {status_class}">
                    {safe(status)}
                </span>
            </td>
        </tr>
        """

    equipment_rows = ""

    for machine in equipment:
        equipment_rows += f"""
        <tr>
            <td>{safe(machine['equipment_id'])}</td>
            <td>{safe(machine['equipment_name'])}</td>
            <td>{safe(machine['reported_issue'])}</td>
            <td>{safe(machine['status'])}</td>
        </tr>
        """

    error_html = ""

    if errors:
        error_items = "".join(
            f"<li>{safe(error)}</li>"
            for error in errors
        )

        error_html = f"""
        <section class="panel warning">
            <h2>Data validation warnings</h2>
            <ul>{error_items}</ul>
        </section>
        """

    cards = [
        ("Total Members", summary["total_members"], "blue"),
        (
            "Recorded Fees",
            money(summary["total_recorded_fees"]),
            "green"
        ),
        (
            "Active Memberships",
            summary["active_members"],
            "green"
        ),
        (
            "Due Today",
            summary["due_today"],
            "yellow"
        ),
        (
            "Overdue Renewals",
            summary["overdue_members"],
            "red"
        ),
        (
            "Faulty Equipment",
            equipment_summary["faulty_equipment"],
            "red"
        )
    ]

    cards_html = "".join(
        f"""
        <div class="card">
            <p>{safe(label)}</p>
            <h2 class="{color}">{safe(value)}</h2>
        </div>
        """
        for label, value, color in cards
    )

    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <title>GymCare | R.A. FITNESS</title>

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            background: #0b1120;
            color: #e2e8f0;
            font-family: Arial, sans-serif;
        }}

        header {{
            background: #111827;
            border-bottom: 1px solid #263449;
            padding: 24px 5%;
        }}

        header h1 {{
            margin: 0;
            color: #60a5fa;
            font-size: 32px;
        }}

        header p {{
            color: #94a3b8;
            margin-bottom: 0;
        }}

        main {{
            max-width: 1400px;
            margin: auto;
            padding: 30px 24px;
        }}

        .heading {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
        }}

        .muted {{
            color: #94a3b8;
            font-size: 14px;
        }}

        .cards {{
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(180px, 1fr));
            gap: 18px;
            margin: 25px 0;
        }}

        .card, .panel {{
            background: #172033;
            border: 1px solid #263449;
            border-radius: 14px;
            padding: 22px;
        }}

        .card p {{
            color: #94a3b8;
            margin-top: 0;
        }}

        .card h2 {{
            font-size: 32px;
            margin-bottom: 0;
        }}

        .blue {{ color: #60a5fa; }}
        .green {{ color: #4ade80; }}
        .yellow {{ color: #fbbf24; }}
        .red {{ color: #f87171; }}

        .panel {{
            margin-bottom: 24px;
        }}

        .panel h2 {{
            margin-top: 0;
        }}

        .filters {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            margin: 20px 0;
        }}

        input, select, button {{
            background: #0f172a;
            color: #e2e8f0;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 12px;
            font-size: 14px;
        }}

        input {{
            flex: 1;
            min-width: 180px;
        }}

        button {{
            cursor: pointer;
        }}

        button:hover {{
            background: #263449;
        }}

        .table-wrapper {{
            overflow-x: auto;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            white-space: nowrap;
        }}

        th, td {{
            padding: 15px 12px;
            text-align: left;
            border-bottom: 1px solid #263449;
        }}

        th {{
            color: #94a3b8;
            background: #111827;
        }}

        tr:hover {{
            background: #1e293b;
        }}

        .status {{
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: bold;
        }}

        .active {{
            background: #14532d;
            color: #86efac;
        }}

        .due-today {{
            background: #713f12;
            color: #fde68a;
        }}

        .overdue {{
            background: #7f1d1d;
            color: #fecaca;
        }}

        .warning {{
            border-color: #d97706;
        }}

        footer {{
            text-align: center;
            color: #94a3b8;
            padding: 24px;
            font-size: 13px;
        }}

        @media (max-width: 600px) {{
            main {{
                padding: 15px;
            }}

            .card, .panel {{
                padding: 15px;
            }}
        }}
    </style>
</head>

<body>

<header>
    <h1>GymCare</h1>
    <p>R.A. FITNESS | Membership and Maintenance Tracker</p>
</header>

<main>

    <div class="heading">
        <div>
            <h2>Management Overview</h2>
            <p class="muted">
                Dashboard date: {today:%d %B %Y} (IST)
            </p>
        </div>

        <button onclick="location.reload()">
            Refresh Dashboard
        </button>
    </div>

    <div class="cards">
        {cards_html}
    </div>

    {error_html}

    <section class="panel">
        <h2>Membership Renewals</h2>

        <p class="muted">
            Expected renewal amount today:
            {money(summary['due_today_amount'])}
        </p>

        <p class="muted">
            Overdue renewal amount:
            {money(summary['overdue_renewal_amount'])}
        </p>

        <div class="filters">
            <input
                id="search"
                type="search"
                placeholder="Search member ID..."
                oninput="filterMembers()"
            >

            <select id="statusFilter"
                    onchange="filterMembers()">
                <option value="All">All Statuses</option>
                <option value="Active">Active</option>
                <option value="Due Today">Due Today</option>
                <option value="Overdue">Overdue</option>
            </select>
        </div>

        <p id="resultCount" class="muted"></p>

        <div class="table-wrapper">
            <table id="membersTable">
                <thead>
                    <tr>
                        <th>Member ID</th>
                        <th>Payment Date</th>
                        <th>Next Renewal</th>
                        <th>Monthly Fee</th>
                        <th>Days Remaining</th>
                        <th>Status</th>
                    </tr>
                </thead>

                <tbody>
                    {member_rows}
                </tbody>
            </table>
        </div>

        <p class="muted">
            Overdue renewals are not necessarily unpaid debts.
        </p>
    </section>

    <section class="panel">
        <h2>Equipment Maintenance</h2>

        <p class="muted">
            Reported total gym machines: 18
            |
            Individually tracked equipment:
            {equipment_summary['tracked_equipment']}
            |
            Faulty:
            {equipment_summary['faulty_equipment']}
            |
            Repaired:
            {equipment_summary['repaired_equipment']}
        </p>

        <div class="table-wrapper">
            <table>
                <thead>
                    <tr>
                        <th>Equipment ID</th>
                        <th>Machine</th>
                        <th>Reported Issue</th>
                        <th>Status</th>
                    </tr>
                </thead>

                <tbody>
                    {equipment_rows}
                </tbody>
            </table>
        </div>

        <p class="muted">
            Equipment status is based on reported complaints.
            Professional inspection is required before
            faulty equipment is returned to use.
        </p>
    </section>

</main>

<footer>
    GymCare | Local Gym Management Prototype
</footer>

<script>
    function filterMembers() {{
        const search = document
            .getElementById("search")
            .value.toLowerCase();

        const status = document
            .getElementById("statusFilter")
            .value;

        const rows = document.querySelectorAll(
            "#membersTable tbody tr"
        );

        let visible = 0;

        rows.forEach(row => {{
            const memberId = row.cells[0]
                .textContent.toLowerCase();

            const rowStatus = row.dataset.status;

            const matchesSearch =
                memberId.includes(search);

            const matchesStatus =
                status === "All" || rowStatus === status;

            const show =
                matchesSearch && matchesStatus;

            row.style.display = show ? "" : "none";

            if (show) visible++;
        }});

        document.getElementById(
            "resultCount"
        ).textContent =
            "Showing " + visible + " of " +
            rows.length + " members";
    }}

    filterMembers();
</script>

</body>
</html>
"""


class DashboardHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return

        try:
            content = build_dashboard().encode("utf-8")

        except (OSError, ValueError) as error:
            self.send_error(
                500,
                "Unable to load dashboard data"
            )
            print("Dashboard error:", error)
            return

        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(content))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        try:
            self.end_headers()
            self.wfile.write(content)
        except (BrokenPipeError, ConnectionResetError):
            return


if __name__ == "__main__":

    host = "127.0.0.1"
    port = 8000

    server = HTTPServer(
        (host, port),
        DashboardHandler
    )

    print("=" * 45)
    print("GymCare Dashboard Started")
    print("URL: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    print("=" * 45)

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nGymCare server stopped.")

    finally:
        server.server_close()
