"""
Topical Authority Analyzer
Analyzes topical coverage, depth, and authority based on Koray's methodology
"""

import logging
import re
from typing import Dict, List, Set, Tuple
from collections import Counter, defaultdict
import pandas as pd
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TopicalAnalyzer:
    """
    Analyzes topical authority and coverage
    Based on Koray Tugberk GUBUR's topical authority methodology
    """

    def __init__(self):
        """Initialize the topical analyzer"""
        self.topic_clusters = defaultdict(list)
        self.topic_hierarchy = {}

    def extract_topics_from_text(self, text: str) -> List[str]:
        """
        Extract topics from text (simplified topic modeling)

        Args:
            text: Text to analyze

        Returns:
            List of identified topics
        """
        if not text or not isinstance(text, str):
            return []

        # Extract noun phrases (simplified)
        # In production, use proper NLP topic modeling
        text = text.lower()

        # Remove common stop words
        stop_words = {
            'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to',
            'for', 'of', 'with', 'by', 'from', 'as', 'is', 'are', 'was',
            'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do',
            'does', 'did', 'will', 'would', 'should', 'could', 'may',
            'might', 'can', 'this', 'that', 'these', 'those'
        }

        # Extract multi-word phrases
        words = text.split()
        filtered_words = [w for w in words if w not in stop_words and len(w) > 3]

        # Extract bigrams and trigrams as potential topics
        topics = []

        # Single words (potential topics)
        topics.extend(filtered_words)

        # Bigrams
        for i in range(len(filtered_words) - 1):
            topics.append(f"{filtered_words[i]} {filtered_words[i+1]}")

        # Trigrams
        for i in range(len(filtered_words) - 2):
            topics.append(f"{filtered_words[i]} {filtered_words[i+1]} {filtered_words[i+2]}")

        # Return most common topics
        topic_counts = Counter(topics)
        return [topic for topic, count in topic_counts.most_common(20)]

    def analyze_topical_coverage(self, content_pages: pd.DataFrame) -> Dict:
        """
        Analyze topical coverage across the site

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Dictionary with topical coverage analysis
        """
        all_topics = []
        url_topics = {}
        topic_distribution = defaultdict(list)

        for idx, row in content_pages.iterrows():
            url = row.get('Address', row.get('URL', 'Unknown'))

            # Combine relevant text fields
            text_parts = []
            for col in ['Title', 'Title 1', 'Meta Description', 'Meta Description 1', 'H1', 'H1-1', 'H2', 'H2-1']:
                if col in row and pd.notna(row[col]):
                    text_parts.append(str(row[col]))

            combined_text = ' '.join(text_parts)

            if combined_text.strip():
                topics = self.extract_topics_from_text(combined_text)
                all_topics.extend(topics)
                url_topics[url] = topics

                # Store for distribution analysis
                for topic in topics:
                    topic_distribution[topic].append(url)

        # Calculate statistics
        topic_counts = Counter(all_topics)

        analysis = {
            'total_topics': len(set(all_topics)),
            'total_topic_mentions': len(all_topics),
            'avg_topics_per_page': len(all_topics) / len(content_pages) if len(content_pages) > 0 else 0,
            'top_topics': topic_counts.most_common(30),
            'topic_distribution': {
                topic: {
                    'count': len(urls),
                    'urls': urls[:5]  # Sample URLs
                }
                for topic, urls in topic_distribution.items()
            },
            'url_topics': url_topics
        }

        return analysis

    def identify_topic_clusters(self, content_pages: pd.DataFrame) -> Dict:
        """
        Identify topic clusters and related content groups

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Dictionary with topic clusters
        """
        url_topics = {}

        # Extract topics for each URL
        for idx, row in content_pages.iterrows():
            url = row.get('Address', row.get('URL', 'Unknown'))

            text_parts = []
            for col in ['Title', 'Title 1', 'H1', 'H1-1']:
                if col in row and pd.notna(row[col]):
                    text_parts.append(str(row[col]))

            combined_text = ' '.join(text_parts)

            if combined_text.strip():
                topics = self.extract_topics_from_text(combined_text)
                url_topics[url] = set(topics[:10])  # Top 10 topics per page

        # Build clusters based on topic overlap
        clusters = []
        processed = set()

        for url1, topics1 in url_topics.items():
            if url1 in processed:
                continue

            cluster = {
                'main_url': url1,
                'urls': [url1],
                'common_topics': topics1,
                'size': 1
            }

            for url2, topics2 in url_topics.items():
                if url1 != url2 and url2 not in processed:
                    # Calculate Jaccard similarity
                    if topics1 and topics2:
                        similarity = len(topics1 & topics2) / len(topics1 | topics2)

                        if similarity > 0.3:  # 30% overlap threshold
                            cluster['urls'].append(url2)
                            cluster['common_topics'] &= topics2
                            cluster['size'] += 1
                            processed.add(url2)

            processed.add(url1)
            if cluster['size'] > 1:
                clusters.append(cluster)

        # Sort clusters by size
        clusters.sort(key=lambda x: x['size'], reverse=True)

        return {
            'total_clusters': len(clusters),
            'clusters': clusters[:20],  # Top 20 clusters
            'clustered_pages': sum(c['size'] for c in clusters),
            'unclustered_pages': len(content_pages) - sum(c['size'] for c in clusters)
        }

    def assess_topical_authority(self, content_pages: pd.DataFrame) -> Dict:
        """
        Assess topical authority based on coverage, depth, and consistency

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Dictionary with topical authority assessment
        """
        # Analyze coverage
        coverage = self.analyze_topical_coverage(content_pages)

        # Analyze clusters
        clusters = self.identify_topic_clusters(content_pages)

        # Calculate authority metrics
        authority_score = 0
        factors = []

        # Factor 1: Topic breadth (how many topics covered)
        topic_breadth = coverage['total_topics']
        if topic_breadth > 100:
            authority_score += 25
            factors.append("Excellent topic breadth (100+ topics)")
        elif topic_breadth > 50:
            authority_score += 20
            factors.append("Good topic breadth (50+ topics)")
        elif topic_breadth > 20:
            authority_score += 10
            factors.append("Moderate topic breadth (20+ topics)")
        else:
            factors.append("Limited topic breadth (<20 topics)")

        # Factor 2: Topic depth (topics covered across multiple pages)
        deep_topics = [topic for topic, data in coverage['topic_distribution'].items() if data['count'] > 3]
        topic_depth_score = len(deep_topics)

        if topic_depth_score > 20:
            authority_score += 25
            factors.append("Excellent topic depth (20+ topics with multiple pages)")
        elif topic_depth_score > 10:
            authority_score += 20
            factors.append("Good topic depth (10+ topics with multiple pages)")
        elif topic_depth_score > 5:
            authority_score += 10
            factors.append("Moderate topic depth (5+ topics with multiple pages)")
        else:
            factors.append("Limited topic depth")

        # Factor 3: Content clustering (related content organization)
        if clusters['total_clusters'] > 10:
            authority_score += 25
            factors.append("Well-organized content clusters (10+)")
        elif clusters['total_clusters'] > 5:
            authority_score += 20
            factors.append("Good content clustering (5+)")
        elif clusters['total_clusters'] > 2:
            authority_score += 10
            factors.append("Some content clustering")
        else:
            factors.append("Limited content clustering")

        # Factor 4: Content comprehensiveness (average word count)
        word_count_col = None
        for col in ['Word Count', 'word_count']:
            if col in content_pages.columns:
                word_count_col = col
                break

        if word_count_col:
            avg_word_count = content_pages[word_count_col].mean()
            if avg_word_count > 1500:
                authority_score += 25
                factors.append(f"Comprehensive content (avg {avg_word_count:.0f} words)")
            elif avg_word_count > 1000:
                authority_score += 20
                factors.append(f"Good content depth (avg {avg_word_count:.0f} words)")
            elif avg_word_count > 500:
                authority_score += 10
                factors.append(f"Moderate content depth (avg {avg_word_count:.0f} words)")
            else:
                factors.append(f"Thin content (avg {avg_word_count:.0f} words)")

        # Assessment
        if authority_score >= 80:
            assessment = "Strong topical authority"
        elif authority_score >= 60:
            assessment = "Good topical authority foundation"
        elif authority_score >= 40:
            assessment = "Developing topical authority"
        else:
            assessment = "Limited topical authority"

        return {
            'authority_score': authority_score,
            'assessment': assessment,
            'factors': factors,
            'coverage': coverage,
            'clusters': clusters,
            'recommendations': self._generate_authority_recommendations(authority_score, factors)
        }

    def _generate_authority_recommendations(self, score: int, factors: List[str]) -> List[str]:
        """
        Generate recommendations for improving topical authority

        Args:
            score: Current authority score
            factors: List of contributing factors

        Returns:
            List of recommendations
        """
        recommendations = []

        if score < 80:
            recommendations.append("Expand topical coverage by creating content on related subtopics")

        if "Limited topic breadth" in ' '.join(factors):
            recommendations.append("Identify and create content for peripheral topics in your niche")

        if "Limited topic depth" in ' '.join(factors):
            recommendations.append("Create multiple pieces of content for your core topics from different angles")

        if "Limited content clustering" in ' '.join(factors):
            recommendations.append("Organize content into topic clusters with pillar pages and supporting content")

        if "Thin content" in ' '.join(factors):
            recommendations.append("Expand existing content to 1200+ words with comprehensive coverage")

        if not recommendations:
            recommendations.append("Maintain and expand existing topical authority")
            recommendations.append("Continue creating in-depth content on core topics")

        return recommendations

    def create_topical_map(self, content_pages: pd.DataFrame, core_topic: str = None) -> Dict:
        """
        Create a topical map showing content organization

        Args:
            content_pages: DataFrame with content pages
            core_topic: Optional core topic to center the map around

        Returns:
            Dictionary representing the topical map
        """
        # Analyze coverage first
        coverage = self.analyze_topical_coverage(content_pages)
        clusters = self.identify_topic_clusters(content_pages)

        # Build topical map structure
        topical_map = {
            'core_topic': core_topic or 'General',
            'total_pages': len(content_pages),
            'topic_layers': {
                'core': [],
                'supporting': [],
                'peripheral': []
            },
            'content_groups': []
        }

        # Identify core topics (most frequently mentioned)
        top_topics = coverage['top_topics'][:10]
        topical_map['topic_layers']['core'] = [
            {
                'topic': topic,
                'count': count,
                'urls': coverage['topic_distribution'][topic]['urls']
            }
            for topic, count in top_topics
        ]

        # Supporting topics (moderately mentioned)
        supporting_topics = coverage['top_topics'][10:30]
        topical_map['topic_layers']['supporting'] = [
            {
                'topic': topic,
                'count': count,
                'urls': coverage['topic_distribution'][topic]['urls']
            }
            for topic, count in supporting_topics
        ]

        # Add content groups from clusters
        for cluster in clusters['clusters']:
            topical_map['content_groups'].append({
                'main_url': cluster['main_url'],
                'size': cluster['size'],
                'topics': list(cluster['common_topics'])[:5],
                'urls': cluster['urls']
            })

        return topical_map
