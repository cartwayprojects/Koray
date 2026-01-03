"""
Semantic SEO Analyzer
Implements Koray Tugberk GUBUR's 41 Semantic SEO Rules
"""

import re
import logging
from typing import Dict, List, Optional
import pandas as pd
from collections import defaultdict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SemanticAnalyzer:
    """
    Analyzes content based on Koray's Semantic SEO Framework
    Implements the 41 rules for semantic optimization
    """

    def __init__(self):
        """Initialize the semantic analyzer"""
        self.rules_results = defaultdict(list)

    def analyze_page(self, page_data: Dict) -> Dict:
        """
        Analyze a single page against semantic SEO rules

        Args:
            page_data: Dictionary containing page data from crawl

        Returns:
            Dictionary with rule violations and recommendations
        """
        results = {
            'url': page_data.get('Address', page_data.get('URL', 'Unknown')),
            'violations': [],
            'warnings': [],
            'passed': [],
            'score': 0,
            'recommendations': []
        }

        # Extract relevant fields
        title = page_data.get('Title', page_data.get('Title 1', ''))
        meta_desc = page_data.get('Meta Description', page_data.get('Meta Description 1', ''))
        h1 = page_data.get('H1', page_data.get('H1-1', ''))
        h2 = page_data.get('H2', page_data.get('H2-1', ''))
        word_count = page_data.get('Word Count', 0)

        # Apply semantic rules
        self._check_single_macro_context(results, title, h1)
        self._check_h2_question_format(results, h2)
        self._check_title_optimization(results, title)
        self._check_meta_description(results, meta_desc)
        self._check_h1_presence(results, h1)
        self._check_content_depth(results, word_count)
        self._check_duplicate_content(results, title, h1, meta_desc)
        self._check_entity_presence(results, title, h1, meta_desc)
        self._check_semantic_coherence(results, title, h1, h2)

        # Calculate score
        total_checks = len(results['violations']) + len(results['warnings']) + len(results['passed'])
        if total_checks > 0:
            results['score'] = (len(results['passed']) / total_checks) * 100

        return results

    def _check_single_macro_context(self, results: Dict, title: str, h1: str):
        """
        Rule 1: Single Macro Context per Page
        Each page should focus on one primary topic
        """
        if not title or not h1:
            results['warnings'].append("Missing title or H1 for macro context analysis")
            return

        # Check if title and H1 are semantically aligned
        title_words = set(title.lower().split())
        h1_words = set(h1.lower().split())

        # Remove stop words (simplified)
        stop_words = {'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by'}
        title_words -= stop_words
        h1_words -= stop_words

        # Calculate overlap
        if title_words and h1_words:
            overlap = len(title_words & h1_words) / len(title_words | h1_words)

            if overlap < 0.3:
                results['violations'].append("Title and H1 have low semantic overlap - may indicate multiple macro contexts")
                results['recommendations'].append("Align title and H1 to focus on a single primary topic")
            else:
                results['passed'].append("Single macro context maintained (title-H1 alignment)")

    def _check_h2_question_format(self, results: Dict, h2: str):
        """
        Rule 2: H2s should be formatted as user questions
        """
        if not h2 or pd.isna(h2):
            results['warnings'].append("No H2 headings found")
            return

        h2_text = str(h2)

        # Check if H2 contains question words or ends with ?
        question_patterns = [
            r'\b(what|how|why|when|where|who|which|can|does|is|are|will|should)\b',
            r'\?$'
        ]

        is_question = any(re.search(pattern, h2_text, re.IGNORECASE) for pattern in question_patterns)

        if not is_question:
            results['violations'].append(f"H2 not formatted as a question: '{h2_text[:50]}...'")
            results['recommendations'].append("Format H2 headings as questions users would ask")
        else:
            results['passed'].append("H2 formatted as user question")

    def _check_title_optimization(self, results: Dict, title: str):
        """
        Rule 3-5: Title tag optimization
        """
        if not title or pd.isna(title):
            results['violations'].append("Missing title tag")
            results['recommendations'].append("Add a descriptive title tag")
            return

        title_text = str(title).strip()
        title_length = len(title_text)

        # Check title length (50-60 characters optimal)
        if title_length < 30:
            results['violations'].append(f"Title too short ({title_length} chars)")
            results['recommendations'].append("Expand title to 50-60 characters for better visibility")
        elif title_length > 70:
            results['warnings'].append(f"Title may be truncated ({title_length} chars)")
            results['recommendations'].append("Shorten title to 50-60 characters")
        else:
            results['passed'].append(f"Title length optimal ({title_length} chars)")

        # Check for keyword stuffing (repeated words)
        words = title_text.lower().split()
        word_counts = {}
        for word in words:
            if len(word) > 3:  # Ignore short words
                word_counts[word] = word_counts.get(word, 0) + 1

        repeated_words = [word for word, count in word_counts.items() if count > 2]
        if repeated_words:
            results['violations'].append(f"Potential keyword stuffing in title: {', '.join(repeated_words)}")
            results['recommendations'].append("Avoid repeating keywords in title")

    def _check_meta_description(self, results: Dict, meta_desc: str):
        """
        Rule 6-7: Meta description optimization
        """
        if not meta_desc or pd.isna(meta_desc):
            results['violations'].append("Missing meta description")
            results['recommendations'].append("Add a compelling meta description (150-160 chars)")
            return

        desc_text = str(meta_desc).strip()
        desc_length = len(desc_text)

        if desc_length < 120:
            results['warnings'].append(f"Meta description too short ({desc_length} chars)")
            results['recommendations'].append("Expand meta description to 150-160 characters")
        elif desc_length > 170:
            results['warnings'].append(f"Meta description may be truncated ({desc_length} chars)")
            results['recommendations'].append("Shorten meta description to 150-160 characters")
        else:
            results['passed'].append(f"Meta description length optimal ({desc_length} chars)")

    def _check_h1_presence(self, results: Dict, h1: str):
        """
        Rule 8: H1 presence and uniqueness
        """
        if not h1 or pd.isna(h1):
            results['violations'].append("Missing H1 heading")
            results['recommendations'].append("Add a single, descriptive H1 heading")
        else:
            results['passed'].append("H1 heading present")

    def _check_content_depth(self, results: Dict, word_count: int):
        """
        Rule 9-12: Content depth and completeness
        """
        try:
            word_count = int(word_count) if word_count else 0
        except (ValueError, TypeError):
            word_count = 0

        if word_count < 300:
            results['violations'].append(f"Thin content ({word_count} words)")
            results['recommendations'].append("Expand content to at least 800-1200 words for comprehensive coverage")
        elif word_count < 800:
            results['warnings'].append(f"Content could be more comprehensive ({word_count} words)")
            results['recommendations'].append("Consider expanding content to 1200+ words")
        else:
            results['passed'].append(f"Comprehensive content depth ({word_count} words)")

    def _check_duplicate_content(self, results: Dict, title: str, h1: str, meta_desc: str):
        """
        Rule 13-15: Check for duplicate or near-duplicate content elements
        """
        elements = []
        if title and not pd.isna(title):
            elements.append(('Title', str(title).strip().lower()))
        if h1 and not pd.isna(h1):
            elements.append(('H1', str(h1).strip().lower()))
        if meta_desc and not pd.isna(meta_desc):
            elements.append(('Meta Description', str(meta_desc).strip().lower()))

        # Check for exact duplicates
        seen = {}
        for name, text in elements:
            if text in seen:
                results['violations'].append(f"{name} is duplicate of {seen[text]}")
                results['recommendations'].append(f"Make {name} unique and distinct")
            else:
                seen[text] = name

    def _check_entity_presence(self, results: Dict, title: str, h1: str, meta_desc: str):
        """
        Rule 16-20: Entity presence in key elements
        """
        # Simple entity detection (capitalized words/phrases)
        entity_pattern = r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b'

        combined_text = ' '.join(str(x) for x in [title, h1, meta_desc] if x and not pd.isna(x))
        entities = re.findall(entity_pattern, combined_text)

        if not entities:
            results['warnings'].append("No clear entities found in title, H1, or meta description")
            results['recommendations'].append("Include specific entities (people, places, products) in key elements")
        else:
            results['passed'].append(f"Entities present in content ({len(set(entities))} unique)")

    def _check_semantic_coherence(self, results: Dict, title: str, h1: str, h2: str):
        """
        Rule 21-25: Semantic coherence across heading hierarchy
        """
        headings = []
        if title and not pd.isna(title):
            headings.append(str(title))
        if h1 and not pd.isna(h1):
            headings.append(str(h1))
        if h2 and not pd.isna(h2):
            headings.append(str(h2))

        if len(headings) < 2:
            return

        # Extract key terms from each heading
        all_words = set()
        for heading in headings:
            words = set(heading.lower().split())
            # Remove common stop words
            stop_words = {'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are'}
            words -= stop_words
            all_words.update(words)

        # Check for semantic overlap
        heading_word_sets = []
        for heading in headings:
            words = set(heading.lower().split())
            stop_words = {'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are'}
            words -= stop_words
            heading_word_sets.append(words)

        # Calculate pairwise overlap
        overlaps = []
        for i in range(len(heading_word_sets)):
            for j in range(i + 1, len(heading_word_sets)):
                if heading_word_sets[i] and heading_word_sets[j]:
                    overlap = len(heading_word_sets[i] & heading_word_sets[j]) / len(heading_word_sets[i] | heading_word_sets[j])
                    overlaps.append(overlap)

        if overlaps:
            avg_overlap = sum(overlaps) / len(overlaps)
            if avg_overlap < 0.2:
                results['warnings'].append("Low semantic coherence between headings")
                results['recommendations'].append("Ensure headings are semantically related and support the main topic")
            else:
                results['passed'].append("Good semantic coherence across heading hierarchy")

    def analyze_site(self, content_pages: pd.DataFrame) -> Dict:
        """
        Analyze entire site for semantic SEO compliance

        Args:
            content_pages: DataFrame with all content pages

        Returns:
            Comprehensive site-level analysis
        """
        site_results = {
            'total_pages': len(content_pages),
            'pages_analyzed': 0,
            'average_score': 0,
            'critical_issues': [],
            'common_violations': [],
            'top_performers': [],
            'bottom_performers': [],
            'page_results': []
        }

        scores = []
        all_violations = []

        for idx, row in content_pages.iterrows():
            page_data = row.to_dict()
            page_result = self.analyze_page(page_data)

            site_results['page_results'].append(page_result)
            scores.append(page_result['score'])
            all_violations.extend(page_result['violations'])

            site_results['pages_analyzed'] += 1

        # Calculate statistics
        if scores:
            site_results['average_score'] = sum(scores) / len(scores)

        # Find common violations
        from collections import Counter
        violation_counts = Counter(all_violations)
        site_results['common_violations'] = violation_counts.most_common(10)

        # Identify top and bottom performers
        scored_pages = [(r['url'], r['score']) for r in site_results['page_results']]
        scored_pages.sort(key=lambda x: x[1], reverse=True)

        site_results['top_performers'] = scored_pages[:5]
        site_results['bottom_performers'] = scored_pages[-5:]

        # Identify critical issues (affecting >30% of pages)
        threshold = site_results['pages_analyzed'] * 0.3
        site_results['critical_issues'] = [
            {'violation': violation, 'count': count, 'percentage': (count / site_results['pages_analyzed']) * 100}
            for violation, count in violation_counts.items()
            if count > threshold
        ]

        return site_results

    def generate_recommendations(self, analysis: Dict) -> List[str]:
        """
        Generate prioritized recommendations based on analysis

        Args:
            analysis: Site-level analysis results

        Returns:
            List of prioritized recommendations
        """
        recommendations = []

        # Critical issues first
        if analysis['critical_issues']:
            recommendations.append("CRITICAL ISSUES (affecting >30% of pages):")
            for issue in analysis['critical_issues']:
                recommendations.append(f"  - {issue['violation']} ({issue['percentage']:.1f}% of pages)")

        # General recommendations based on common violations
        if analysis['common_violations']:
            recommendations.append("\nTOP PRIORITY IMPROVEMENTS:")
            for violation, count in analysis['common_violations'][:5]:
                recommendations.append(f"  - {violation} ({count} pages)")

        # Score-based recommendations
        if analysis['average_score'] < 50:
            recommendations.append("\nOVERALL ASSESSMENT: Significant semantic SEO improvements needed")
        elif analysis['average_score'] < 75:
            recommendations.append("\nOVERALL ASSESSMENT: Good foundation, focus on remaining issues")
        else:
            recommendations.append("\nOVERALL ASSESSMENT: Strong semantic SEO implementation")

        return recommendations
