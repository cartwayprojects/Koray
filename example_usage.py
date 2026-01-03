#!/usr/bin/env python3
"""
Example usage script for Koray SEO Auditor
Demonstrates programmatic usage of the auditor
"""

from seo_auditor import (
    ScreamingFrogParser,
    EntityAnalyzer,
    SemanticAnalyzer,
    TopicalAnalyzer,
    ContentAnalyzer,
    ReportGenerator
)


def basic_example(csv_file: str):
    """
    Basic usage example: Complete audit workflow

    Args:
        csv_file: Path to Screaming Frog CSV export
    """
    print("=" * 80)
    print("BASIC EXAMPLE: Complete Audit Workflow")
    print("=" * 80)

    # Step 1: Parse CSV
    print("\n[1] Parsing Screaming Frog CSV...")
    parser = ScreamingFrogParser(csv_file)
    data = parser.parse()
    content_pages = parser.get_content_pages()

    print(f"✓ Parsed {len(data)} URLs")
    print(f"✓ Found {len(content_pages)} content pages")

    # Step 2: Run analyses
    print("\n[2] Running entity analysis...")
    entity_analyzer = EntityAnalyzer()
    entity_results = entity_analyzer.analyze_entity_coverage(content_pages)
    print(f"✓ Found {entity_results['total_unique_entities']} unique entities")

    print("\n[3] Running semantic analysis...")
    semantic_analyzer = SemanticAnalyzer()
    semantic_results = semantic_analyzer.analyze_site(content_pages)
    print(f"✓ Average semantic score: {semantic_results['average_score']:.1f}%")

    print("\n[4] Running topical authority analysis...")
    topical_analyzer = TopicalAnalyzer()
    topical_results = topical_analyzer.assess_topical_authority(content_pages)
    print(f"✓ Topical authority: {topical_results['authority_score']}/100")

    print("\n[5] Running content structure analysis...")
    content_analyzer = ContentAnalyzer()
    content_results = content_analyzer.analyze_site_content(content_pages)
    avg_words = content_results['content_depth_stats']['avg_word_count']
    print(f"✓ Average word count: {avg_words:.0f}")

    # Step 3: Generate reports
    print("\n[6] Generating reports...")
    report = ReportGenerator('reports/basic_example/')
    report.add_analysis('entity_analysis', entity_results)
    report.add_analysis('semantic_analysis', semantic_results)
    report.add_analysis('topical_authority', topical_results)
    report.add_analysis('content_analysis', content_results)

    saved_files = report.save_all_reports()
    print(f"✓ Generated {sum(len(files) for files in saved_files.values())} report files")

    print("\n" + "=" * 80)
    print("✓ Basic example completed!")
    print("=" * 80)


def single_page_example(csv_file: str, url: str):
    """
    Analyze a single page in detail

    Args:
        csv_file: Path to Screaming Frog CSV
        url: URL to analyze
    """
    print("=" * 80)
    print("SINGLE PAGE EXAMPLE")
    print("=" * 80)

    # Parse and extract page data
    parser = ScreamingFrogParser(csv_file)
    parser.parse()
    page_data = parser.extract_page_data(url)

    if not page_data:
        print(f"✗ URL not found: {url}")
        return

    print(f"\nAnalyzing: {url}\n")

    # Semantic analysis
    semantic_analyzer = SemanticAnalyzer()
    results = semantic_analyzer.analyze_page(page_data)

    print(f"Semantic Score: {results['score']:.1f}%")
    print(f"\nViolations ({len(results['violations'])}):")
    for violation in results['violations'][:5]:
        print(f"  ✗ {violation}")

    print(f"\nWarnings ({len(results['warnings'])}):")
    for warning in results['warnings'][:5]:
        print(f"  ⚠ {warning}")

    print(f"\nPassed Checks ({len(results['passed'])}):")
    for passed in results['passed'][:5]:
        print(f"  ✓ {passed}")

    print(f"\nRecommendations:")
    for rec in results['recommendations'][:5]:
        print(f"  → {rec}")

    # Content structure
    content_analyzer = ContentAnalyzer()
    content_results = content_analyzer.analyze_content_structure(page_data)

    print(f"\nContent Structure:")
    print(f"  Word Count: {content_results['content_depth']['word_count']}")
    print(f"  Depth Level: {content_results['content_depth']['depth_level']}")
    print(f"  Has H1: {content_results['heading_structure']['has_h1']}")
    print(f"  H2 Count: {content_results['heading_structure']['h2_count']}")
    print(f"  Question Format: {content_results['question_answer_format']['question_ratio']:.1f}%")


def topical_map_example(csv_file: str):
    """
    Create and display topical map

    Args:
        csv_file: Path to Screaming Frog CSV
    """
    print("=" * 80)
    print("TOPICAL MAP EXAMPLE")
    print("=" * 80)

    # Parse
    parser = ScreamingFrogParser(csv_file)
    parser.parse()
    content_pages = parser.get_content_pages()

    # Create topical map
    topical_analyzer = TopicalAnalyzer()
    topical_map = topical_analyzer.create_topical_map(content_pages)

    print(f"\nTotal Pages: {topical_map['total_pages']}")
    print(f"\nCore Topics ({len(topical_map['topic_layers']['core'])}):")
    for topic_data in topical_map['topic_layers']['core'][:10]:
        print(f"  • {topic_data['topic']} ({topic_data['count']} mentions)")

    print(f"\nContent Groups ({len(topical_map['content_groups'])}):")
    for group in topical_map['content_groups'][:5]:
        print(f"\n  Group {topical_map['content_groups'].index(group) + 1}:")
        print(f"    Main URL: {group['main_url']}")
        print(f"    Size: {group['size']} pages")
        print(f"    Topics: {', '.join(group['topics'][:3])}")


def entity_analysis_example(csv_file: str):
    """
    Detailed entity analysis

    Args:
        csv_file: Path to Screaming Frog CSV
    """
    print("=" * 80)
    print("ENTITY ANALYSIS EXAMPLE")
    print("=" * 80)

    # Parse
    parser = ScreamingFrogParser(csv_file)
    parser.parse()
    content_pages = parser.get_content_pages()

    # Entity analysis
    entity_analyzer = EntityAnalyzer()
    results = entity_analyzer.analyze_entity_coverage(content_pages)

    print(f"\nTotal Unique Entities: {results['total_unique_entities']}")
    print(f"Average Entities per Page: {results['avg_entities_per_page']:.1f}")

    print(f"\nTop Entities by Type:")
    for entity_type, entities in list(results['top_entities'].items())[:3]:
        print(f"\n  {entity_type}:")
        for entity, count in entities[:5]:
            print(f"    • {entity} ({count} mentions)")

    # Core entities
    core_entities = entity_analyzer.identify_core_entities(content_pages, top_n=10)
    print(f"\nCore Entities (most frequently mentioned):")
    for entity, count in core_entities:
        print(f"  • {entity} ({count} mentions)")

    # Entity coherence
    coherence = entity_analyzer.assess_entity_coherence(content_pages)
    print(f"\nEntity Coherence:")
    print(f"  Coherence Score: {coherence['coherence_score']:.2f}")
    print(f"  Shared Entities: {', '.join(coherence['shared_entities'][:5])}")


def main():
    """Main example runner"""
    print("\n" + "=" * 80)
    print("KORAY TUGBERK GUBUR SEO AUDITOR - USAGE EXAMPLES")
    print("=" * 80)

    # You need to provide a valid Screaming Frog CSV file
    csv_file = 'sample_crawl.csv'

    # Uncomment the examples you want to run:

    # Example 1: Complete audit workflow
    # basic_example(csv_file)

    # Example 2: Analyze single page
    # single_page_example(csv_file, 'https://example.com/page')

    # Example 3: Create topical map
    # topical_map_example(csv_file)

    # Example 4: Entity analysis
    # entity_analysis_example(csv_file)

    print("\n✓ All examples completed!")
    print("\nTo use these examples:")
    print("1. Export a CSV from Screaming Frog")
    print("2. Update csv_file variable with your CSV path")
    print("3. Uncomment the example(s) you want to run")
    print("4. Run: python example_usage.py")


if __name__ == '__main__':
    main()
