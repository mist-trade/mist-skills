import argparse

from shared.api_contracts import API_ENDPOINTS, SOURCE_HELP_TEXT
from shared.mist_client import MistClient
from shared.script_runner import build_analysis_body, run_cli


def main(
    code: str, period: str, start_date: str, end_date: str, source: str | None = None
) -> dict:
    return MistClient().post_object(
        API_ENDPOINTS.chan("bi-channel"),
        build_analysis_body(
            code=code,
            period=period,
            start_date=start_date,
            end_date=end_date,
            source=source,
        ),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Full Chan Theory bi-level channel analysis (merge → bi → bi-channel)"
    )
    parser.add_argument("--code", required=True, help="Security code")
    parser.add_argument(
        "--period", required=True, help="Period (1min/5min/15min/30min/60min/daily)"
    )
    parser.add_argument("--start-date", required=True, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", required=True, help="End date (YYYY-MM-DD)")
    parser.add_argument("--source", help=SOURCE_HELP_TEXT)
    args = parser.parse_args()
    run_cli(lambda: main(args.code, args.period, args.start_date, args.end_date, args.source))
