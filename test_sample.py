#!/usr/bin/env python3
"""
Quick test script for the Koray SEO Auditor
Runs a complete audit on the sample dataset
"""

import sys
from pathlib import Path

# Add the package to path
sys.path.insert(0, str(Path(__file__).parent))

from seo_auditor import (
    ScreamingFrogParser,
    EntityAnalyzer,
    SemanticAnalyzer,
    TopicalAnalyzer,
    ContentAnalyzer,
    ReportGenerator
)

def main():
    print("=" * 80)
    print("KORAY SEO AUDITOR - SAMPLE DATA TEST")
    print("=" * 80)
    print()

    # Sample CSV file
    csv_file = 'sample_data/sample_crawl.csv'

    if not Path(csv_file).exists():
        print(f"❌ Error: Sample file not found: {csv_file}")
        print("Make sure you're running this from the project root directory.")
        return 1

    try:
        # Step 1: Parse
        print("📊 Step 1: Parsing sample CSV...")
        parser = ScreamingFrogParser(csv_file)
        data = parser.parse()
        content_pages = parser.get_content_pages()
        print(f"   ✓ Parsed {len(data)} URLs ({len(content_pages)} content pages)")
        print()

        # Step 2: Entity Analysis
        print("🏷️  Step 2: Analyzing entities...")
        entity_analyzer = EntityAnalyzer()
        entity_results = entity_analyzer.analyze_entity_coverage(content_pages)
        print(f"   ✓ Found {entity_results['total_unique_entities']} unique entities")
        print(f"   ✓ Average {entity_results['avg_entities_per_page']:.1f} entities per page")
        print()

        # Step 3: Semantic Analysis
        print("🎯 Step 3: Running semantic SEO analysis (41 rules)...")
        semantic_analyzer = SemanticAnalyzer()
        semantic_results = semantic_analyzer.analyze_site(content_pages)
        print(f"   ✓ Average semantic score: {semantic_results['average_score']:.1f}%")
        print(f"   ✓ Pages analyzed: {semantic_results['pages_analyzed']}")
        print()

        # Step 4: Topical Authority
        print("🏆 Step 4: Analyzing topical authority...")
        topical_analyzer = TopicalAnalyzer()
        topical_results = topical_analyzer.assess_topical_authority(content_pages)
        print(f"   ✓ Topical authority score: {topical_results['authority_score']}/100")
        print(f"   ✓ Assessment: {topical_results['assessment']}")
        print()

        # Step 5: Content Structure
        print("📝 Step 5: Analyzing content structure...")
        content_analyzer = ContentAnalyzer()
        content_results = content_analyzer.analyze_site_content(content_pages)
        avg_words = content_results['content_depth_stats']['avg_word_count']
        thin_pages = content_results['content_depth_stats']['thin_content_pages']
        print(f"   ✓ Average word count: {avg_words:.0f}")
        print(f"   ✓ Thin content pages: {thin_pages}")
        print()

        # Step 6: Generate Reports
        print("📄 Step 6: Generating reports...")
        report = ReportGenerator('reports/sample_test/')
        report.add_analysis('entity_analysis', entity_results)
        report.add_analysis('semantic_analysis', semantic_results)
        report.add_analysis('topical_authority', topical_results)
        report.add_analysis('content_analysis', content_results)

        saved_files = report.save_all_reports()
        total_files = sum(len(files) for files in saved_files.values())
        print(f"   ✓ Generated {total_files} report files")
        print()

        # Display summary
        print("=" * 80)
        print("📊 QUICK SUMMARY")
        print("=" * 80)
        print(f"Semantic SEO Score:     {semantic_results['average_score']:.1f}%")
        print(f"Topical Authority:      {topical_results['authority_score']}/100")
        print(f"Total Entities:         {entity_results['total_unique_entities']}")
        print(f"Average Word Count:     {avg_words:.0f}")
        print(f"Thin Content Pages:     {thin_pages}/{len(content_pages)}")
        print()

        # Top issues
        if semantic_results.get('common_violations'):
            print("⚠️  Top 3 Issues:")
            for violation, count in semantic_results['common_violations'][:3]:
                print(f"   • {violation} ({count} pages)")
            print()

        # Recommendations
        if topical_results.get('recommendations'):
            print("💡 Top Recommendations:")
            for rec in topical_results['recommendations'][:3]:
                print(f"   → {rec}")
            print()

        print("=" * 80)
        print(f"✅ Test completed successfully!")
        print(f"📁 Reports saved to: reports/sample_test/")
        print("=" * 80)
        print()

        # Show file locations
        print("Generated files:")
        for format_type, files in saved_files.items():
            for file_path in files:
                print(f"  • {file_path}")

        return 0

    except Exception as e:
        print(f"\n❌ Error during test: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
