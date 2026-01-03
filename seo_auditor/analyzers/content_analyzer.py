"""
Content Structure Analyzer
Analyzes content structure, readability, and formatting
"""

import re
import logging
from typing import Dict, List, Optional
import pandas as pd

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ContentAnalyzer:
    """
    Analyzes content structure and quality
    Focuses on heading hierarchy, readability, and question-answer format
    """

    def __init__(self):
        """Initialize the content analyzer"""
        self.readability_scorer = None
        self._initialize_readability()

    def _initialize_readability(self):
        """Initialize readability scoring"""
        try:
            import textstat
            self.readability_scorer = textstat
        except ImportError:
            logger.warning("textstat not installed. Readability scoring will be limited.")

    def analyze_heading_structure(self, page_data: Dict) -> Dict:
        """
        Analyze heading hierarchy and structure

        Args:
            page_data: Dictionary with page data

        Returns:
            Dictionary with heading analysis
        """
        analysis = {
            'has_h1': False,
            'h1_count': 0,
            'h1_text': None,
            'has_h2': False,
            'h2_count': 0,
            'h2_texts': [],
            'has_h3': False,
            'h3_count': 0,
            'hierarchy_issues': [],
            'recommendations': []
        }

        # Analyze H1
        h1_col = self._find_column(page_data, ['H1', 'H1-1', 'H1-2'])
        if h1_col and pd.notna(page_data.get(h1_col)):
            analysis['has_h1'] = True
            analysis['h1_count'] = 1
            analysis['h1_text'] = str(page_data[h1_col])
        else:
            analysis['hierarchy_issues'].append("Missing H1 heading")
            analysis['recommendations'].append("Add a single, descriptive H1 heading")

        # Analyze H2
        h2_cols = [col for col in page_data.keys() if col.startswith('H2')]
        h2_texts = [str(page_data[col]) for col in h2_cols if pd.notna(page_data.get(col))]

        if h2_texts:
            analysis['has_h2'] = True
            analysis['h2_count'] = len(h2_texts)
            analysis['h2_texts'] = h2_texts
        else:
            analysis['hierarchy_issues'].append("No H2 headings found")
            analysis['recommendations'].append("Add H2 headings to structure your content")

        # Analyze H3
        h3_cols = [col for col in page_data.keys() if col.startswith('H3')]
        h3_texts = [str(page_data[col]) for col in h3_cols if pd.notna(page_data.get(col))]

        if h3_texts:
            analysis['has_h3'] = True
            analysis['h3_count'] = len(h3_texts)

        # Check hierarchy
        if analysis['has_h3'] and not analysis['has_h2']:
            analysis['hierarchy_issues'].append("H3 present without H2 (improper hierarchy)")
            analysis['recommendations'].append("Ensure proper heading hierarchy (H1 > H2 > H3)")

        return analysis

    def _find_column(self, data: Dict, possible_names: List[str]) -> Optional[str]:
        """Find column by possible names"""
        for name in possible_names:
            if name in data:
                return name
        return None

    def analyze_question_answer_format(self, page_data: Dict) -> Dict:
        """
        Analyze if content follows question-answer format (Koray's framework)

        Args:
            page_data: Dictionary with page data

        Returns:
            Dictionary with Q&A format analysis
        """
        analysis = {
            'h2_questions': [],
            'h2_non_questions': [],
            'question_ratio': 0,
            'has_answers': False,
            'recommendations': []
        }

        # Analyze H2s for questions
        h2_cols = [col for col in page_data.keys() if col.startswith('H2')]
        h2_texts = [str(page_data[col]) for col in h2_cols if pd.notna(page_data.get(col))]

        question_patterns = [
            r'\b(what|how|why|when|where|who|which|can|does|is|are|will|should|do)\b',
            r'\?'
        ]

        for h2_text in h2_texts:
            is_question = any(re.search(pattern, h2_text, re.IGNORECASE) for pattern in question_patterns)

            if is_question:
                analysis['h2_questions'].append(h2_text)
            else:
                analysis['h2_non_questions'].append(h2_text)

        # Calculate ratio
        total_h2s = len(h2_texts)
        if total_h2s > 0:
            analysis['question_ratio'] = len(analysis['h2_questions']) / total_h2s * 100

        # Recommendations
        if analysis['question_ratio'] < 50:
            analysis['recommendations'].append(
                "Convert H2 headings to question format (what/how/why/when/where)"
            )
        if analysis['question_ratio'] > 0:
            analysis['recommendations'].append(
                "Add 40-word extractive answers under each H2 question"
            )

        return analysis

    def analyze_readability(self, page_data: Dict) -> Dict:
        """
        Analyze content readability

        Args:
            page_data: Dictionary with page data

        Returns:
            Dictionary with readability metrics
        """
        analysis = {
            'flesch_reading_ease': None,
            'flesch_kincaid_grade': None,
            'readability_level': 'Unknown',
            'recommendations': []
        }

        # Combine text content
        text_parts = []
        for col in ['Title', 'Title 1', 'Meta Description', 'Meta Description 1', 'H1', 'H1-1']:
            if col in page_data and pd.notna(page_data[col]):
                text_parts.append(str(page_data[col]))

        combined_text = ' '.join(text_parts)

        if not combined_text.strip() or not self.readability_scorer:
            return analysis

        try:
            # Calculate readability scores
            analysis['flesch_reading_ease'] = self.readability_scorer.flesch_reading_ease(combined_text)
            analysis['flesch_kincaid_grade'] = self.readability_scorer.flesch_kincaid_grade(combined_text)

            # Interpret scores
            fre = analysis['flesch_reading_ease']
            if fre >= 90:
                analysis['readability_level'] = 'Very Easy'
            elif fre >= 80:
                analysis['readability_level'] = 'Easy'
            elif fre >= 70:
                analysis['readability_level'] = 'Fairly Easy'
            elif fre >= 60:
                analysis['readability_level'] = 'Standard'
            elif fre >= 50:
                analysis['readability_level'] = 'Fairly Difficult'
            elif fre >= 30:
                analysis['readability_level'] = 'Difficult'
            else:
                analysis['readability_level'] = 'Very Difficult'

            # Recommendations
            if fre < 60:
                analysis['recommendations'].append(
                    "Improve readability by using shorter sentences and simpler words"
                )

        except Exception as e:
            logger.warning(f"Error calculating readability: {e}")

        return analysis

    def analyze_content_depth(self, page_data: Dict) -> Dict:
        """
        Analyze content depth and comprehensiveness

        Args:
            page_data: Dictionary with page data

        Returns:
            Dictionary with content depth analysis
        """
        analysis = {
            'word_count': 0,
            'depth_level': 'Unknown',
            'has_sufficient_content': False,
            'recommendations': []
        }

        # Get word count
        word_count_col = self._find_column(page_data, ['Word Count', 'word_count'])
        if word_count_col and pd.notna(page_data.get(word_count_col)):
            try:
                analysis['word_count'] = int(page_data[word_count_col])
            except (ValueError, TypeError):
                analysis['word_count'] = 0

        # Assess depth
        word_count = analysis['word_count']

        if word_count >= 2000:
            analysis['depth_level'] = 'Comprehensive'
            analysis['has_sufficient_content'] = True
        elif word_count >= 1200:
            analysis['depth_level'] = 'Good'
            analysis['has_sufficient_content'] = True
        elif word_count >= 800:
            analysis['depth_level'] = 'Moderate'
            analysis['has_sufficient_content'] = True
            analysis['recommendations'].append("Consider expanding to 1200+ words for better coverage")
        elif word_count >= 300:
            analysis['depth_level'] = 'Thin'
            analysis['recommendations'].append("Expand content to at least 800-1200 words")
        else:
            analysis['depth_level'] = 'Very Thin'
            analysis['recommendations'].append("Content is too thin. Aim for 1200+ words for comprehensive coverage")

        return analysis

    def analyze_content_structure(self, page_data: Dict) -> Dict:
        """
        Comprehensive content structure analysis

        Args:
            page_data: Dictionary with page data

        Returns:
            Complete content analysis
        """
        return {
            'url': page_data.get('Address', page_data.get('URL', 'Unknown')),
            'heading_structure': self.analyze_heading_structure(page_data),
            'question_answer_format': self.analyze_question_answer_format(page_data),
            'readability': self.analyze_readability(page_data),
            'content_depth': self.analyze_content_depth(page_data)
        }

    def analyze_site_content(self, content_pages: pd.DataFrame) -> Dict:
        """
        Analyze content structure across entire site

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Site-wide content analysis
        """
        site_analysis = {
            'total_pages': len(content_pages),
            'pages_analyzed': 0,
            'heading_issues': [],
            'question_format_stats': {
                'pages_with_questions': 0,
                'avg_question_ratio': 0
            },
            'readability_stats': {
                'avg_flesch_score': 0,
                'avg_grade_level': 0
            },
            'content_depth_stats': {
                'avg_word_count': 0,
                'thin_content_pages': 0,
                'comprehensive_pages': 0
            },
            'page_analyses': []
        }

        flesch_scores = []
        grade_levels = []
        word_counts = []
        question_ratios = []

        for idx, row in content_pages.iterrows():
            page_data = row.to_dict()
            page_analysis = self.analyze_content_structure(page_data)

            site_analysis['page_analyses'].append(page_analysis)
            site_analysis['pages_analyzed'] += 1

            # Aggregate statistics
            if not page_analysis['heading_structure']['has_h1']:
                site_analysis['heading_issues'].append({
                    'url': page_analysis['url'],
                    'issue': 'Missing H1'
                })

            # Question format stats
            qa_format = page_analysis['question_answer_format']
            if qa_format['h2_questions']:
                site_analysis['question_format_stats']['pages_with_questions'] += 1
            question_ratios.append(qa_format['question_ratio'])

            # Readability stats
            readability = page_analysis['readability']
            if readability['flesch_reading_ease']:
                flesch_scores.append(readability['flesch_reading_ease'])
            if readability['flesch_kincaid_grade']:
                grade_levels.append(readability['flesch_kincaid_grade'])

            # Content depth stats
            depth = page_analysis['content_depth']
            word_counts.append(depth['word_count'])
            if depth['word_count'] < 300:
                site_analysis['content_depth_stats']['thin_content_pages'] += 1
            elif depth['word_count'] >= 2000:
                site_analysis['content_depth_stats']['comprehensive_pages'] += 1

        # Calculate averages
        if question_ratios:
            site_analysis['question_format_stats']['avg_question_ratio'] = sum(question_ratios) / len(question_ratios)

        if flesch_scores:
            site_analysis['readability_stats']['avg_flesch_score'] = sum(flesch_scores) / len(flesch_scores)

        if grade_levels:
            site_analysis['readability_stats']['avg_grade_level'] = sum(grade_levels) / len(grade_levels)

        if word_counts:
            site_analysis['content_depth_stats']['avg_word_count'] = sum(word_counts) / len(word_counts)

        return site_analysis
