#!/usr/bin/env python3
"""
Koray Tugberk GUBUR SEO Auditor CLI
Command-line interface for holistic SEO analysis
"""

import argparse
import sys
import logging
from pathlib import Path
from colorama import init, Fore, Style

from seo_auditor.parsers.screaming_frog import ScreamingFrogParser
from seo_auditor.analyzers.entity_analyzer import EntityAnalyzer
from seo_auditor.analyzers.semantic_analyzer import SemanticAnalyzer
from seo_auditor.analyzers.topical_analyzer import TopicalAnalyzer
from seo_auditor.analyzers.content_analyzer import ContentAnalyzer
from seo_auditor.reporters.report_generator import ReportGenerator

# Initialize colorama for cross-platform colored output
init(autoreset=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_banner():
    """Print application banner"""
    banner = f"""
{Fore.MAGENTA}{Style.BRIGHT}
╔═══════════════════════════════════════════════════════════════════════╗
║                                                                       ║
║        KORAY TUGBERK GUBUR HOLISTIC SEO WEBSITE AUDITOR              ║
║                                                                       ║
║        Based on Semantic SEO Framework & Topical Authority           ║
║                                                                       ║
╚═══════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(banner)


def run_audit(csv_file: str, output_dir: str = "reports", verbose: bool = False,
              skip_entities: bool = False, skip_semantic: bool = False,
              skip_topical: bool = False, skip_content: bool = False) -> bool:
    """
    Run complete SEO audit

    Args:
        csv_file: Path to Screaming Frog CSV export
        output_dir: Directory for output reports
        verbose: Enable verbose logging
        skip_entities: Skip entity analysis
        skip_semantic: Skip semantic analysis
        skip_topical: Skip topical authority analysis
        skip_content: Skip content structure analysis

    Returns:
        True if successful, False otherwise
    """
    try:
        if verbose:
            logging.getLogger().setLevel(logging.DEBUG)

        print(f"\n{Fore.CYAN}Starting SEO audit...{Style.RESET_ALL}\n")

        # Step 1: Parse CSV
        print(f"{Fore.YELLOW}[1/6] Parsing Screaming Frog CSV...{Style.RESET_ALL}")
        parser = ScreamingFrogParser(csv_file)
        data = parser.parse()

        # Get content pages
        content_pages = parser.get_content_pages()
        print(f"{Fore.GREEN}✓ Parsed {len(data)} URLs ({len(content_pages)} content pages){Style.RESET_ALL}\n")

        # Initialize report generator
        report = ReportGenerator(output_dir)

        # Step 2: Entity Analysis
        if not skip_entities:
            print(f"{Fore.YELLOW}[2/6] Analyzing entities...{Style.RESET_ALL}")
            entity_analyzer = EntityAnalyzer()
            entity_analysis = entity_analyzer.analyze_entity_coverage(content_pages)
            report.add_analysis('entity_analysis', entity_analysis)
            print(f"{Fore.GREEN}✓ Found {entity_analysis['total_unique_entities']} unique entities{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.YELLOW}[2/6] Skipping entity analysis{Style.RESET_ALL}\n")

        # Step 3: Semantic Analysis
        if not skip_semantic:
            print(f"{Fore.YELLOW}[3/6] Running semantic SEO analysis (41 rules)...{Style.RESET_ALL}")
            semantic_analyzer = SemanticAnalyzer()
            semantic_analysis = semantic_analyzer.analyze_site(content_pages)
            report.add_analysis('semantic_analysis', semantic_analysis)
            print(f"{Fore.GREEN}✓ Average semantic score: {semantic_analysis['average_score']:.1f}%{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.YELLOW}[3/6] Skipping semantic analysis{Style.RESET_ALL}\n")

        # Step 4: Topical Authority
        if not skip_topical:
            print(f"{Fore.YELLOW}[4/6] Analyzing topical authority...{Style.RESET_ALL}")
            topical_analyzer = TopicalAnalyzer()
            topical_analysis = topical_analyzer.assess_topical_authority(content_pages)
            report.add_analysis('topical_authority', topical_analysis)
            print(f"{Fore.GREEN}✓ Topical authority score: {topical_analysis['authority_score']}/100{Style.RESET_ALL}")
            print(f"{Fore.GREEN}  Assessment: {topical_analysis['assessment']}{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.YELLOW}[4/6] Skipping topical authority analysis{Style.RESET_ALL}\n")

        # Step 5: Content Structure
        if not skip_content:
            print(f"{Fore.YELLOW}[5/6] Analyzing content structure...{Style.RESET_ALL}")
            content_analyzer = ContentAnalyzer()
            content_analysis = content_analyzer.analyze_site_content(content_pages)
            report.add_analysis('content_analysis', content_analysis)
            avg_words = content_analysis['content_depth_stats']['avg_word_count']
            print(f"{Fore.GREEN}✓ Average word count: {avg_words:.0f}{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.YELLOW}[5/6] Skipping content analysis{Style.RESET_ALL}\n")

        # Step 6: Generate Reports
        print(f"{Fore.YELLOW}[6/6] Generating reports...{Style.RESET_ALL}")
        saved_files = report.save_all_reports()

        print(f"{Fore.GREEN}✓ Reports generated:{Style.RESET_ALL}")
        for format_type, files in saved_files.items():
            for file_path in files:
                print(f"  {Fore.CYAN}• {file_path}{Style.RESET_ALL}")

        print(f"\n{Fore.GREEN}{Style.BRIGHT}✓ Audit completed successfully!{Style.RESET_ALL}\n")

        # Print console report
        print(f"{Fore.CYAN}{'=' * 80}{Style.RESET_ALL}")
        report.print_report()

        return True

    except FileNotFoundError as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
        return False
    except Exception as e:
        print(f"{Fore.RED}✗ Unexpected error: {e}{Style.RESET_ALL}")
        logger.exception("Audit failed")
        return False


def main():
    """Main CLI entry point"""
    print_banner()

    parser = argparse.ArgumentParser(
        description="Koray Tugberk GUBUR Holistic SEO Website Auditor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic audit
  koray-seo audit.csv

  # Specify output directory
  koray-seo audit.csv --output reports/

  # Skip specific analyses
  koray-seo audit.csv --skip-entities --skip-topical

  # Verbose output
  koray-seo audit.csv -v

For more information, visit: https://www.holisticseo.digital/
        """
    )

    parser.add_argument(
        'csv_file',
        help='Path to Screaming Frog CSV export file'
    )

    parser.add_argument(
        '-o', '--output',
        default='reports',
        help='Output directory for reports (default: reports/)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )

    parser.add_argument(
        '--skip-entities',
        action='store_true',
        help='Skip entity analysis'
    )

    parser.add_argument(
        '--skip-semantic',
        action='store_true',
        help='Skip semantic SEO analysis'
    )

    parser.add_argument(
        '--skip-topical',
        action='store_true',
        help='Skip topical authority analysis'
    )

    parser.add_argument(
        '--skip-content',
        action='store_true',
        help='Skip content structure analysis'
    )

    parser.add_argument(
        '--version',
        action='version',
        version='Koray SEO Auditor v1.0.0'
    )

    args = parser.parse_args()

    # Validate input file
    csv_path = Path(args.csv_file)
    if not csv_path.exists():
        print(f"{Fore.RED}✗ Error: CSV file not found: {args.csv_file}{Style.RESET_ALL}")
        sys.exit(1)

    # Run audit
    success = run_audit(
        csv_file=args.csv_file,
        output_dir=args.output,
        verbose=args.verbose,
        skip_entities=args.skip_entities,
        skip_semantic=args.skip_semantic,
        skip_topical=args.skip_topical,
        skip_content=args.skip_content
    )

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
