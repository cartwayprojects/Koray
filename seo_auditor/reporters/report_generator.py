"""
Report Generator
Generates comprehensive SEO audit reports
"""

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import pandas as pd

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ReportGenerator:
    """
    Generate comprehensive SEO audit reports
    Supports multiple output formats: JSON, CSV, HTML, and console
    """

    def __init__(self, output_dir: str = "reports"):
        """
        Initialize report generator

        Args:
            output_dir: Directory to save reports
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.report_data = {}
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    def add_analysis(self, analysis_name: str, analysis_data: Dict):
        """
        Add analysis results to report

        Args:
            analysis_name: Name of the analysis
            analysis_data: Analysis results dictionary
        """
        self.report_data[analysis_name] = analysis_data

    def generate_summary(self) -> Dict:
        """
        Generate executive summary

        Returns:
            Dictionary with summary information
        """
        summary = {
            'timestamp': datetime.now().isoformat(),
            'framework': 'Koray Tugberk GUBUR Semantic SEO Framework',
            'total_analyses': len(self.report_data),
            'key_findings': [],
            'critical_issues': [],
            'recommendations': []
        }

        # Extract key findings from each analysis
        if 'semantic_analysis' in self.report_data:
            semantic = self.report_data['semantic_analysis']
            summary['key_findings'].append(
                f"Average semantic SEO score: {semantic.get('average_score', 0):.1f}%"
            )

            if semantic.get('critical_issues'):
                summary['critical_issues'].extend([
                    issue['violation'] for issue in semantic['critical_issues'][:3]
                ])

        if 'topical_authority' in self.report_data:
            topical = self.report_data['topical_authority']
            summary['key_findings'].append(
                f"Topical authority score: {topical.get('authority_score', 0):.0f}/100"
            )
            summary['key_findings'].append(
                f"Assessment: {topical.get('assessment', 'Unknown')}"
            )

        if 'entity_analysis' in self.report_data:
            entity = self.report_data['entity_analysis']
            summary['key_findings'].append(
                f"Total unique entities: {entity.get('total_unique_entities', 0)}"
            )

        if 'content_analysis' in self.report_data:
            content = self.report_data['content_analysis']
            summary['key_findings'].append(
                f"Average word count: {content.get('content_depth_stats', {}).get('avg_word_count', 0):.0f}"
            )
            thin_pages = content.get('content_depth_stats', {}).get('thin_content_pages', 0)
            if thin_pages > 0:
                summary['critical_issues'].append(f"{thin_pages} pages with thin content")

        return summary

    def generate_console_report(self) -> str:
        """
        Generate formatted console report

        Returns:
            Formatted string for console output
        """
        lines = []
        lines.append("=" * 80)
        lines.append("KORAY TUGBERK GUBUR HOLISTIC SEO AUDIT REPORT")
        lines.append("Semantic SEO Framework Analysis")
        lines.append("=" * 80)
        lines.append("")

        # Summary
        summary = self.generate_summary()
        lines.append("EXECUTIVE SUMMARY")
        lines.append("-" * 80)
        lines.append(f"Report generated: {summary['timestamp']}")
        lines.append(f"Framework: {summary['framework']}")
        lines.append("")

        lines.append("KEY FINDINGS:")
        for finding in summary['key_findings']:
            lines.append(f"  • {finding}")
        lines.append("")

        if summary['critical_issues']:
            lines.append("CRITICAL ISSUES:")
            for issue in summary['critical_issues']:
                lines.append(f"  ⚠ {issue}")
            lines.append("")

        # Semantic Analysis
        if 'semantic_analysis' in self.report_data:
            semantic = self.report_data['semantic_analysis']
            lines.append("=" * 80)
            lines.append("SEMANTIC SEO ANALYSIS")
            lines.append("=" * 80)
            lines.append(f"Pages analyzed: {semantic.get('pages_analyzed', 0)}")
            lines.append(f"Average score: {semantic.get('average_score', 0):.1f}%")
            lines.append("")

            lines.append("TOP VIOLATIONS:")
            for violation, count in semantic.get('common_violations', [])[:5]:
                lines.append(f"  • {violation} ({count} pages)")
            lines.append("")

            if semantic.get('top_performers'):
                lines.append("TOP PERFORMING PAGES:")
                for url, score in semantic['top_performers'][:3]:
                    lines.append(f"  ✓ {url} ({score:.1f}%)")
                lines.append("")

            if semantic.get('bottom_performers'):
                lines.append("NEEDS IMPROVEMENT:")
                for url, score in semantic['bottom_performers'][:3]:
                    lines.append(f"  ✗ {url} ({score:.1f}%)")
                lines.append("")

        # Topical Authority
        if 'topical_authority' in self.report_data:
            topical = self.report_data['topical_authority']
            lines.append("=" * 80)
            lines.append("TOPICAL AUTHORITY ANALYSIS")
            lines.append("=" * 80)
            lines.append(f"Authority score: {topical.get('authority_score', 0)}/100")
            lines.append(f"Assessment: {topical.get('assessment', 'Unknown')}")
            lines.append("")

            lines.append("CONTRIBUTING FACTORS:")
            for factor in topical.get('factors', []):
                lines.append(f"  • {factor}")
            lines.append("")

            if topical.get('recommendations'):
                lines.append("RECOMMENDATIONS:")
                for rec in topical['recommendations']:
                    lines.append(f"  → {rec}")
                lines.append("")

        # Entity Analysis
        if 'entity_analysis' in self.report_data:
            entity = self.report_data['entity_analysis']
            lines.append("=" * 80)
            lines.append("ENTITY ANALYSIS")
            lines.append("=" * 80)
            lines.append(f"Total unique entities: {entity.get('total_unique_entities', 0)}")
            lines.append(f"Average entities per page: {entity.get('avg_entities_per_page', 0):.1f}")
            lines.append("")

            lines.append("TOP ENTITIES:")
            top_entities = entity.get('top_entities', {})
            for entity_type, entities in list(top_entities.items())[:3]:
                lines.append(f"  {entity_type}:")
                for ent, count in entities[:5]:
                    lines.append(f"    • {ent} ({count})")
            lines.append("")

        # Content Analysis
        if 'content_analysis' in self.report_data:
            content = self.report_data['content_analysis']
            lines.append("=" * 80)
            lines.append("CONTENT STRUCTURE ANALYSIS")
            lines.append("=" * 80)

            depth_stats = content.get('content_depth_stats', {})
            lines.append(f"Average word count: {depth_stats.get('avg_word_count', 0):.0f}")
            lines.append(f"Thin content pages: {depth_stats.get('thin_content_pages', 0)}")
            lines.append(f"Comprehensive pages: {depth_stats.get('comprehensive_pages', 0)}")
            lines.append("")

            qa_stats = content.get('question_format_stats', {})
            lines.append(f"Pages using question format: {qa_stats.get('pages_with_questions', 0)}")
            lines.append(f"Average question ratio: {qa_stats.get('avg_question_ratio', 0):.1f}%")
            lines.append("")

            readability = content.get('readability_stats', {})
            if readability.get('avg_flesch_score'):
                lines.append(f"Average readability (Flesch): {readability['avg_flesch_score']:.1f}")
                lines.append(f"Average grade level: {readability.get('avg_grade_level', 0):.1f}")
            lines.append("")

        lines.append("=" * 80)
        lines.append("END OF REPORT")
        lines.append("=" * 80)

        return "\n".join(lines)

    def save_json_report(self, filename: Optional[str] = None) -> Path:
        """
        Save report as JSON

        Args:
            filename: Optional custom filename

        Returns:
            Path to saved file
        """
        if not filename:
            filename = f"seo_audit_{self.timestamp}.json"

        filepath = self.output_dir / filename

        report = {
            'summary': self.generate_summary(),
            'analyses': self.report_data
        }

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        logger.info(f"JSON report saved to {filepath}")
        return filepath

    def save_csv_reports(self) -> List[Path]:
        """
        Save detailed reports as CSV files

        Returns:
            List of paths to saved files
        """
        saved_files = []

        # Semantic analysis pages
        if 'semantic_analysis' in self.report_data:
            semantic = self.report_data['semantic_analysis']
            if semantic.get('page_results'):
                df_data = []
                for page in semantic['page_results']:
                    df_data.append({
                        'URL': page['url'],
                        'Score': page['score'],
                        'Violations': len(page['violations']),
                        'Warnings': len(page['warnings']),
                        'Passed': len(page['passed']),
                        'Top_Violation': page['violations'][0] if page['violations'] else 'None',
                        'Top_Recommendation': page['recommendations'][0] if page['recommendations'] else 'None'
                    })

                df = pd.DataFrame(df_data)
                filepath = self.output_dir / f"semantic_analysis_{self.timestamp}.csv"
                df.to_csv(filepath, index=False)
                saved_files.append(filepath)
                logger.info(f"Semantic analysis CSV saved to {filepath}")

        # Content analysis
        if 'content_analysis' in self.report_data:
            content = self.report_data['content_analysis']
            if content.get('page_analyses'):
                df_data = []
                for page in content['page_analyses']:
                    df_data.append({
                        'URL': page['url'],
                        'Has_H1': page['heading_structure']['has_h1'],
                        'H2_Count': page['heading_structure']['h2_count'],
                        'Question_Ratio': page['question_answer_format']['question_ratio'],
                        'Word_Count': page['content_depth']['word_count'],
                        'Depth_Level': page['content_depth']['depth_level'],
                        'Flesch_Score': page['readability'].get('flesch_reading_ease', 'N/A'),
                        'Readability_Level': page['readability']['readability_level']
                    })

                df = pd.DataFrame(df_data)
                filepath = self.output_dir / f"content_analysis_{self.timestamp}.csv"
                df.to_csv(filepath, index=False)
                saved_files.append(filepath)
                logger.info(f"Content analysis CSV saved to {filepath}")

        # Topical coverage
        if 'topical_authority' in self.report_data:
            topical = self.report_data['topical_authority']
            coverage = topical.get('coverage', {})
            if coverage.get('top_topics'):
                df = pd.DataFrame(coverage['top_topics'], columns=['Topic', 'Count'])
                filepath = self.output_dir / f"topical_coverage_{self.timestamp}.csv"
                df.to_csv(filepath, index=False)
                saved_files.append(filepath)
                logger.info(f"Topical coverage CSV saved to {filepath}")

        return saved_files

    def save_html_report(self, filename: Optional[str] = None) -> Path:
        """
        Save report as HTML

        Args:
            filename: Optional custom filename

        Returns:
            Path to saved file
        """
        if not filename:
            filename = f"seo_audit_{self.timestamp}.html"

        filepath = self.output_dir / filename

        # Generate HTML
        html = self._generate_html()

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)

        logger.info(f"HTML report saved to {filepath}")
        return filepath

    def _generate_html(self) -> str:
        """Generate HTML report"""
        summary = self.generate_summary()

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Koray Tugberk GUBUR SEO Audit Report</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            margin: 0 0 10px 0;
        }}
        .header p {{
            margin: 5px 0;
            opacity: 0.9;
        }}
        .section {{
            background: white;
            padding: 25px;
            margin-bottom: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            margin-top: 0;
            color: #333;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        .finding {{
            padding: 10px;
            margin: 10px 0;
            border-left: 4px solid #667eea;
            background: #f8f9fa;
        }}
        .critical {{
            border-left-color: #dc3545;
            background: #fff5f5;
        }}
        .success {{
            border-left-color: #28a745;
            background: #f0fff4;
        }}
        .metric {{
            display: inline-block;
            padding: 10px 20px;
            margin: 10px 10px 10px 0;
            background: #f8f9fa;
            border-radius: 5px;
            font-weight: 500;
        }}
        .score {{
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background: #667eea;
            color: white;
        }}
        tr:hover {{
            background: #f8f9fa;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Koray Tugberk GUBUR</h1>
        <h2>Holistic SEO Audit Report</h2>
        <p>Framework: Semantic SEO & Topical Authority</p>
        <p>Generated: {summary['timestamp']}</p>
    </div>
"""

        # Executive Summary
        html += """
    <div class="section">
        <h2>Executive Summary</h2>
"""

        for finding in summary['key_findings']:
            html += f'<div class="finding">{finding}</div>\n'

        if summary['critical_issues']:
            html += '<h3>Critical Issues</h3>\n'
            for issue in summary['critical_issues']:
                html += f'<div class="finding critical">⚠ {issue}</div>\n'

        html += "</div>\n"

        # Add analysis sections
        for analysis_name, analysis_data in self.report_data.items():
            html += f'<div class="section">\n<h2>{analysis_name.replace("_", " ").title()}</h2>\n'

            if isinstance(analysis_data, dict):
                for key, value in analysis_data.items():
                    if isinstance(value, (int, float, str)) and len(str(value)) < 100:
                        html += f'<div class="metric"><strong>{key.replace("_", " ").title()}:</strong> {value}</div>\n'

            html += "</div>\n"

        html += """
</body>
</html>
"""

        return html

    def print_report(self):
        """Print report to console"""
        print(self.generate_console_report())

    def save_all_reports(self) -> Dict[str, List[Path]]:
        """
        Save reports in all formats

        Returns:
            Dictionary mapping format to list of file paths
        """
        saved = {
            'json': [self.save_json_report()],
            'csv': self.save_csv_reports(),
            'html': [self.save_html_report()]
        }

        return saved
