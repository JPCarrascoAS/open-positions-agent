import argparse

from src.scrap_requirements import ScrapRequirements
from src.groq_service import GroqService
from src.requirements_analyzer import RequirementsAnalyzer


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="python -m src",
        description="Scrape AssureSoft open positions and analyze requirements with an LLM.",
        epilog=(
            'Example: python -m src analyze -m '
            '"Give me a top 5 of the most required skills for Full Stack Developer roles."'
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Scrape job pages and answer a question about the collected requirements.",
    )
    analyze_parser.add_argument(
        "-m",
        "--message",
        type=str,
        required=True,
        help="Natural-language question about the scraped job requirements.",
    )

    args = parser.parse_args()

    if args.command == "analyze":
        scrap_requirements = ScrapRequirements()
        jobs_info = scrap_requirements.get_jobs_info()
        groq_service = GroqService()
        requirements_analyzer = RequirementsAnalyzer(groq_service)
        print(requirements_analyzer.analyze(jobs_info, args.message))


if __name__ == "__main__":
    main()
