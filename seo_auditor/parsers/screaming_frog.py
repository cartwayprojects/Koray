"""
Screaming Frog CSV Parser
Parses exported CSV files from Screaming Frog SEO Spider
"""

import pandas as pd
import logging
from pathlib import Path
from typing import Dict, List, Optional, Union
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ScreamingFrogParser:
    """Parse and process Screaming Frog CSV exports"""

    def __init__(self, csv_path: Union[str, Path]):
        """
        Initialize parser with CSV file path

        Args:
            csv_path: Path to Screaming Frog CSV export
        """
        self.csv_path = Path(csv_path)
        self.data: Optional[pd.DataFrame] = None
        self.metadata: Dict = {}

        if not self.csv_path.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_path}")

    def parse(self) -> pd.DataFrame:
        """
        Parse the CSV file and return structured data

        Returns:
            DataFrame containing parsed crawl data
        """
        try:
            logger.info(f"Parsing CSV file: {self.csv_path}")

            # Screaming Frog CSVs can have different encodings
            try:
                self.data = pd.read_csv(self.csv_path, encoding='utf-8')
            except UnicodeDecodeError:
                self.data = pd.read_csv(self.csv_path, encoding='latin-1')

            # Clean column names
            self.data.columns = self.data.columns.str.strip()

            # Extract metadata
            self._extract_metadata()

            logger.info(f"Successfully parsed {len(self.data)} rows")
            return self.data

        except Exception as e:
            logger.error(f"Error parsing CSV: {e}")
            raise

    def _extract_metadata(self):
        """Extract metadata from the crawl data"""
        if self.data is None:
            return

        # Identify common Screaming Frog columns
        common_columns = {
            'Address', 'Content', 'Status Code', 'Status',
            'Indexability', 'Indexability Status',
            'Title 1', 'Title', 'Meta Description 1', 'Meta Description',
            'Meta Keywords 1', 'Meta Keywords',
            'H1-1', 'H1', 'H2-1', 'H2',
            'Word Count', 'Unique Word Count',
            'Canonical Link Element 1', 'Unique Inlinks', 'Unique Outlinks',
            'Size (bytes)', 'Response Time (seconds)',
        }

        available_columns = set(self.data.columns)
        self.metadata['available_columns'] = list(available_columns)
        self.metadata['matched_columns'] = list(available_columns & common_columns)
        self.metadata['total_urls'] = len(self.data)

        # URL statistics
        if 'Address' in self.data.columns:
            self.metadata['unique_urls'] = self.data['Address'].nunique()

        # Status code statistics
        status_col = self._find_column(['Status Code', 'Status'])
        if status_col:
            self.metadata['status_codes'] = self.data[status_col].value_counts().to_dict()

        # Indexability statistics
        indexability_col = self._find_column(['Indexability', 'Indexability Status'])
        if indexability_col:
            self.metadata['indexability'] = self.data[indexability_col].value_counts().to_dict()

    def _find_column(self, possible_names: List[str]) -> Optional[str]:
        """
        Find a column by checking possible name variations

        Args:
            possible_names: List of possible column names

        Returns:
            The first matching column name, or None
        """
        for name in possible_names:
            if name in self.data.columns:
                return name
        return None

    def get_urls(self, status_codes: Optional[List[int]] = None) -> pd.DataFrame:
        """
        Get URLs filtered by status codes

        Args:
            status_codes: List of HTTP status codes to filter (e.g., [200])

        Returns:
            Filtered DataFrame
        """
        if self.data is None:
            raise ValueError("Data not parsed yet. Call parse() first.")

        df = self.data.copy()

        if status_codes:
            status_col = self._find_column(['Status Code', 'Status'])
            if status_col:
                df = df[df[status_col].isin(status_codes)]

        return df

    def get_indexable_urls(self) -> pd.DataFrame:
        """
        Get only indexable URLs

        Returns:
            DataFrame with indexable URLs
        """
        if self.data is None:
            raise ValueError("Data not parsed yet. Call parse() first.")

        indexability_col = self._find_column(['Indexability', 'Indexability Status'])
        if indexability_col:
            return self.data[self.data[indexability_col] == 'Indexable']

        # Fallback to 200 status codes
        return self.get_urls(status_codes=[200])

    def get_content_pages(self) -> pd.DataFrame:
        """
        Get content pages (HTML pages with status 200)

        Returns:
            DataFrame with content pages
        """
        df = self.get_indexable_urls()

        # Filter for HTML content
        content_col = self._find_column(['Content', 'Content Type'])
        if content_col:
            df = df[df[content_col].str.contains('text/html', case=False, na=False)]

        return df

    def extract_page_data(self, url: str) -> Dict:
        """
        Extract all data for a specific URL

        Args:
            url: The URL to extract data for

        Returns:
            Dictionary with page data
        """
        if self.data is None:
            raise ValueError("Data not parsed yet. Call parse() first.")

        address_col = self._find_column(['Address', 'URL'])
        if not address_col:
            return {}

        page_data = self.data[self.data[address_col] == url]

        if page_data.empty:
            return {}

        return page_data.iloc[0].to_dict()

    def get_summary(self) -> Dict:
        """
        Get a summary of the crawl data

        Returns:
            Dictionary with summary statistics
        """
        if self.data is None:
            raise ValueError("Data not parsed yet. Call parse() first.")

        summary = {
            'total_urls': len(self.data),
            'metadata': self.metadata,
        }

        # Add column-specific summaries
        word_count_col = self._find_column(['Word Count'])
        if word_count_col:
            summary['avg_word_count'] = self.data[word_count_col].mean()
            summary['median_word_count'] = self.data[word_count_col].median()

        title_col = self._find_column(['Title 1', 'Title'])
        if title_col:
            summary['pages_with_title'] = self.data[title_col].notna().sum()
            summary['pages_without_title'] = self.data[title_col].isna().sum()

        meta_desc_col = self._find_column(['Meta Description 1', 'Meta Description'])
        if meta_desc_col:
            summary['pages_with_meta_desc'] = self.data[meta_desc_col].notna().sum()
            summary['pages_without_meta_desc'] = self.data[meta_desc_col].isna().sum()

        h1_col = self._find_column(['H1-1', 'H1'])
        if h1_col:
            summary['pages_with_h1'] = self.data[h1_col].notna().sum()
            summary['pages_without_h1'] = self.data[h1_col].isna().sum()

        return summary
