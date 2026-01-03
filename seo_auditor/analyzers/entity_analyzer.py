"""
Entity Analyzer
Extracts and analyzes entities, attributes, and values from content
Based on Koray's entity-based SEO methodology
"""

import re
import logging
from typing import Dict, List, Set, Tuple
from collections import Counter, defaultdict
import pandas as pd

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EntityAnalyzer:
    """Analyze entities, attributes, and values in content"""

    def __init__(self):
        """Initialize the entity analyzer"""
        self.entity_cache = {}
        self.nlp = None
        self._initialize_nlp()

    def _initialize_nlp(self):
        """Initialize NLP model for entity extraction"""
        try:
            import spacy
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except OSError:
                logger.warning("Spacy model not found. Run: python -m spacy download en_core_web_sm")
                self.nlp = None
        except ImportError:
            logger.warning("Spacy not installed. Entity extraction will be limited.")
            self.nlp = None

    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract named entities from text

        Args:
            text: The text to analyze

        Returns:
            Dictionary mapping entity types to lists of entities
        """
        if not text or not isinstance(text, str):
            return {}

        entities = defaultdict(list)

        if self.nlp:
            # Use spaCy for entity extraction
            doc = self.nlp(text)
            for ent in doc.ents:
                entities[ent.label_].append(ent.text)
        else:
            # Fallback: simple capitalized word extraction
            words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
            entities['GENERIC'] = list(set(words))

        # Convert to regular dict and deduplicate
        return {k: list(set(v)) for k, v in entities.items()}

    def analyze_entity_coverage(self, content_pages: pd.DataFrame) -> Dict:
        """
        Analyze entity coverage across all pages

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Dictionary with entity analysis
        """
        all_entities = defaultdict(list)
        page_entity_counts = []
        entity_distribution = []

        for idx, row in content_pages.iterrows():
            # Combine title, meta description, and content if available
            text_parts = []

            for col in ['Title', 'Title 1', 'Meta Description', 'Meta Description 1', 'H1', 'H1-1', 'H2', 'H2-1']:
                if col in row and pd.notna(row[col]):
                    text_parts.append(str(row[col]))

            combined_text = ' '.join(text_parts)

            if combined_text.strip():
                entities = self.extract_entities(combined_text)
                entity_count = sum(len(v) for v in entities.values())
                page_entity_counts.append(entity_count)

                # Store entity distribution
                entity_distribution.append({
                    'url': row.get('Address', row.get('URL', 'Unknown')),
                    'entity_count': entity_count,
                    'entity_types': len(entities),
                    'entities': entities
                })

                # Aggregate all entities
                for entity_type, entity_list in entities.items():
                    all_entities[entity_type].extend(entity_list)

        # Calculate statistics
        analysis = {
            'total_unique_entities': sum(len(set(v)) for v in all_entities.values()),
            'entity_types': list(all_entities.keys()),
            'avg_entities_per_page': sum(page_entity_counts) / len(page_entity_counts) if page_entity_counts else 0,
            'entity_distribution': entity_distribution,
        }

        # Top entities by type
        top_entities = {}
        for entity_type, entity_list in all_entities.items():
            counter = Counter(entity_list)
            top_entities[entity_type] = counter.most_common(20)

        analysis['top_entities'] = top_entities

        return analysis

    def extract_entity_relationships(self, text: str) -> List[Tuple[str, str, str]]:
        """
        Extract entity relationships (entity-attribute-value triples)

        Args:
            text: The text to analyze

        Returns:
            List of (entity, attribute, value) triples
        """
        relationships = []

        if not self.nlp or not text:
            return relationships

        doc = self.nlp(text)

        # Extract subject-verb-object relationships
        for token in doc:
            if token.dep_ in ('nsubj', 'nsubjpass'):
                subject = token.text
                verb = token.head.text

                # Find objects
                for child in token.head.children:
                    if child.dep_ in ('dobj', 'attr', 'oprd'):
                        obj = child.text
                        relationships.append((subject, verb, obj))

        return relationships

    def calculate_entity_density(self, text: str, entities: Dict[str, List[str]]) -> float:
        """
        Calculate entity density in text

        Args:
            text: The text to analyze
            entities: Dictionary of extracted entities

        Returns:
            Entity density as a percentage
        """
        if not text:
            return 0.0

        total_words = len(text.split())
        total_entity_words = sum(len(entity.split()) for entity_list in entities.values() for entity in entity_list)

        return (total_entity_words / total_words * 100) if total_words > 0 else 0.0

    def identify_core_entities(self, content_pages: pd.DataFrame, top_n: int = 10) -> List[Tuple[str, int]]:
        """
        Identify core entities across the site

        Args:
            content_pages: DataFrame with content pages
            top_n: Number of top entities to return

        Returns:
            List of (entity, frequency) tuples
        """
        entity_counter = Counter()

        for idx, row in content_pages.iterrows():
            text_parts = []

            for col in ['Title', 'Title 1', 'Meta Description', 'Meta Description 1', 'H1', 'H1-1']:
                if col in row and pd.notna(row[col]):
                    text_parts.append(str(row[col]))

            combined_text = ' '.join(text_parts)

            if combined_text.strip():
                entities = self.extract_entities(combined_text)
                for entity_list in entities.values():
                    entity_counter.update(entity_list)

        return entity_counter.most_common(top_n)

    def assess_entity_coherence(self, content_pages: pd.DataFrame) -> Dict:
        """
        Assess entity coherence across pages

        Args:
            content_pages: DataFrame with content pages

        Returns:
            Dictionary with coherence metrics
        """
        # Extract entities from all pages
        all_page_entities = []

        for idx, row in content_pages.iterrows():
            text_parts = []

            for col in ['Title', 'Title 1', 'H1', 'H1-1']:
                if col in row and pd.notna(row[col]):
                    text_parts.append(str(row[col]))

            combined_text = ' '.join(text_parts)

            if combined_text.strip():
                entities = self.extract_entities(combined_text)
                all_entities = [e for entity_list in entities.values() for e in entity_list]
                all_page_entities.append(set(all_entities))

        if not all_page_entities:
            return {'coherence_score': 0, 'shared_entities': []}

        # Calculate Jaccard similarity between pages
        coherence_scores = []
        for i in range(len(all_page_entities)):
            for j in range(i + 1, len(all_page_entities)):
                intersection = len(all_page_entities[i] & all_page_entities[j])
                union = len(all_page_entities[i] | all_page_entities[j])
                if union > 0:
                    coherence_scores.append(intersection / union)

        avg_coherence = sum(coherence_scores) / len(coherence_scores) if coherence_scores else 0

        # Find shared entities across all pages
        shared_entities = set.intersection(*all_page_entities) if all_page_entities else set()

        return {
            'coherence_score': avg_coherence,
            'shared_entities': list(shared_entities),
            'pages_analyzed': len(all_page_entities)
        }
