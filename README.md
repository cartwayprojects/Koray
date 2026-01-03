# Koray Tugberk GUBUR Holistic SEO Website Auditor

A comprehensive SEO website auditor based on **Koray Tugberk GUBUR's Semantic SEO Framework** and **Topical Authority** methodology. This tool analyzes Screaming Frog CSV exports and provides actionable insights for improving semantic SEO, topical authority, and content structure.

## Framework Overview

This auditor implements Koray's proven SEO methodology:

- **Semantic SEO**: 41 rules for optimizing content meaning and relevance
- **Entity-Based Optimization**: Analyzing entities, attributes, and values
- **Topical Authority**: Assessing topical coverage, depth, and coherence
- **Content Structure**: Question-answer format and heading hierarchy analysis

### Key Principles

1. **Single Macro Context per Page**: Each page focuses on one primary topic
2. **Question-Based H2s**: H2 headings formatted as user questions with extractive answers
3. **Entity Coverage**: Rich semantic content with proper entity relationships
4. **Topical Maps**: Organized content clusters supporting topical authority
5. **Comprehensive Depth**: 1200+ words of unique, expert information

## Features

### 🔍 **Screaming Frog Parser**
- Imports and processes Screaming Frog CSV exports
- Handles various CSV formats and encodings
- Filters content pages and indexable URLs

### 🎯 **Entity Analysis**
- Extracts named entities (people, places, organizations, etc.)
- Analyzes entity coverage and density
- Identifies core entities and relationships
- Assesses entity coherence across pages

### 📊 **Semantic SEO Analysis**
- Implements Koray's 41 semantic SEO rules
- Checks single macro context compliance
- Validates title, meta description, and H1 optimization
- Detects keyword stuffing and duplicate content
- Analyzes semantic coherence in heading hierarchy

### 🏆 **Topical Authority Assessment**
- Measures topical breadth (number of topics covered)
- Analyzes topical depth (multi-page topic coverage)
- Identifies content clusters and topic relationships
- Creates topical maps for content organization
- Provides authority score (0-100)

### 📝 **Content Structure Analysis**
- Analyzes heading hierarchy (H1, H2, H3)
- Checks question-answer format compliance
- Measures readability (Flesch Reading Ease)
- Assesses content depth (word count analysis)
- Identifies thin content issues

### 📈 **Comprehensive Reporting**
- Console output with colored formatting
- JSON reports for programmatic access
- CSV exports for spreadsheet analysis
- HTML reports with visualizations
- Executive summary with key findings

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Install from Source

```bash
# Clone the repository
git clone https://github.com/cartwayprojects/Koray.git
cd Koray

# Install dependencies
pip install -r requirements.txt

# Install spaCy language model (for entity extraction)
python -m spacy download en_core_web_sm

# Install the package
pip install -e .
```

### Quick Install

```bash
pip install koray-seo-auditor
python -m spacy download en_core_web_sm
```

## Usage

### Basic Usage

```bash
# Run audit on Screaming Frog CSV export
koray-seo path/to/screaming_frog_export.csv

# Specify output directory
koray-seo audit.csv --output reports/

# Enable verbose logging
koray-seo audit.csv -v
```

### Advanced Usage

```bash
# Skip specific analyses
koray-seo audit.csv --skip-entities --skip-topical

# Full control
koray-seo audit.csv \
  --output custom_reports/ \
  --skip-content \
  --verbose
```

### Command-Line Options

```
positional arguments:
  csv_file              Path to Screaming Frog CSV export file

optional arguments:
  -h, --help            Show help message and exit
  -o, --output DIR      Output directory for reports (default: reports/)
  -v, --verbose         Enable verbose logging
  --skip-entities       Skip entity analysis
  --skip-semantic       Skip semantic SEO analysis
  --skip-topical        Skip topical authority analysis
  --skip-content        Skip content structure analysis
  --version             Show version number and exit
```

## Screaming Frog Export Guide

### Required Columns

For optimal analysis, your Screaming Frog CSV should include:

**Essential:**
- `Address` or `URL` - Page URLs
- `Status Code` - HTTP status codes
- `Title` or `Title 1` - Page titles
- `Meta Description` or `Meta Description 1` - Meta descriptions
- `H1` or `H1-1` - H1 headings

**Recommended:**
- `H2`, `H2-1`, `H2-2`, etc. - H2 headings
- `H3`, `H3-1`, `H3-2`, etc. - H3 headings
- `Word Count` - Page word counts
- `Indexability` - Indexability status
- `Content Type` - Content MIME type

### Export Steps in Screaming Frog

1. Complete your website crawl in Screaming Frog SEO Spider
2. Go to **Bulk Export** > **Response Codes** > **All**
3. Or export specific views:
   - Internal > HTML
   - Page Titles
   - Meta Description
   - H1 & H2
4. Save as CSV file
5. Run the auditor with the exported CSV

## Understanding the Reports

### Console Report

The console report provides an immediate overview:

```
EXECUTIVE SUMMARY
├── Key Findings
│   ├── Average semantic SEO score
│   ├── Topical authority assessment
│   ├── Entity coverage
│   └── Content depth metrics
└── Critical Issues
    └── High-priority violations

SEMANTIC SEO ANALYSIS
├── Pages analyzed
├── Average score
├── Top violations
├── Top performing pages
└── Pages needing improvement

TOPICAL AUTHORITY ANALYSIS
├── Authority score (0-100)
├── Assessment
├── Contributing factors
└── Recommendations

ENTITY ANALYSIS
├── Total unique entities
├── Average entities per page
└── Top entities by type

CONTENT STRUCTURE ANALYSIS
├── Average word count
├── Thin content pages
├── Question format usage
└── Readability metrics
```

### JSON Report

Complete analysis data in JSON format for:
- Custom integrations
- Further processing
- Historical tracking
- API consumption

### CSV Reports

Detailed page-by-page data:
- `semantic_analysis_*.csv` - Semantic scores and violations per page
- `content_analysis_*.csv` - Content structure metrics per page
- `topical_coverage_*.csv` - Topic distribution across site

### HTML Report

Visual report with:
- Interactive charts and metrics
- Color-coded findings
- Filterable tables
- Printable format

## Semantic SEO Rules

The auditor implements these key rules from Koray's framework:

### Content Structure Rules
1. ✅ Single macro context per page
2. ✅ H2 headings as user questions
3. ✅ 40-word extractive answers under each H2
4. ✅ Proper heading hierarchy (H1 > H2 > H3)

### Title & Meta Rules
5. ✅ Title length: 50-60 characters
6. ✅ No keyword stuffing in titles
7. ✅ Meta description: 150-160 characters
8. ✅ Unique titles and descriptions

### Content Depth Rules
9. ✅ Minimum 800-1200 words
10. ✅ Comprehensive topic coverage
11. ✅ Factual information (no fluff)
12. ✅ Expert-level insights

### Entity & Semantic Rules
13. ✅ Entity presence in key elements
14. ✅ Entity-attribute-value relationships
15. ✅ Semantic coherence across headings
16. ✅ Natural language integration

...and 25+ additional rules for comprehensive optimization.

## Topical Authority Scoring

### Score Components

**Authority Score = Breadth + Depth + Clustering + Comprehensiveness**

- **Breadth (25 pts)**: Number of unique topics covered
- **Depth (25 pts)**: Topics covered across multiple pages
- **Clustering (25 pts)**: Content organization and topic clusters
- **Comprehensiveness (25 pts)**: Average word count and content quality

### Score Interpretation

- **80-100**: Strong topical authority
- **60-79**: Good topical authority foundation
- **40-59**: Developing topical authority
- **0-39**: Limited topical authority

## Use Cases

### SEO Agencies
- Client website audits
- Competitive analysis
- Content gap identification
- Strategy development

### In-House SEO Teams
- Regular site audits
- Content quality monitoring
- Topical authority tracking
- Performance benchmarking

### Content Strategists
- Content structure optimization
- Topic cluster planning
- Entity mapping
- Question-answer format validation

### Website Owners
- DIY SEO assessment
- Content improvement priorities
- Search visibility optimization
- Technical SEO validation

## Limitations

- Requires Screaming Frog CSV export (not direct crawling)
- Entity extraction quality depends on spaCy model
- Readability scoring requires text content
- English language optimized (multilingual support planned)
- Limited JavaScript rendering (use Screaming Frog's rendering)

## Roadmap

- [ ] Direct website crawling (no Screaming Frog required)
- [ ] GPT-4 integration for advanced semantic analysis
- [ ] Multilingual support (ES, FR, DE, etc.)
- [ ] Competitor comparison mode
- [ ] Historical tracking and trend analysis
- [ ] WordPress plugin
- [ ] Chrome extension

## References & Credits

This tool is based on the groundbreaking work of **Koray Tugberk GUBUR**:

- [Topical Authority Course](https://www.topicalauthority.digital/)
- [Holistic SEO](https://www.holisticseo.digital/)
- [Semantic SEO Research](https://medium.com/@ktgubur)

### Key Concepts

- **Topical Authority**: Founded by Koray Tugberk GUBUR on May 18, 2022
- **Semantic SEO**: Entity-based optimization for meaning and relevance
- **Topical Maps**: Content organization strategy for search engines
- **Question-Answer Format**: User-centric content structure

## Support

For issues, questions, or contributions:

- 📧 Email: support@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/cartwayprojects/Koray/issues)
- 📖 Documentation: [Wiki](https://github.com/cartwayprojects/Koray/wiki)

## License

MIT License - see LICENSE file for details

## Acknowledgments

Special thanks to:
- Koray Tugberk GUBUR for pioneering Semantic SEO and Topical Authority
- Screaming Frog for providing the SEO Spider tool
- The open-source NLP community (spaCy, NLTK)

---

**Built with 💜 for the SEO community**

*"Focus on meaning, entities, and topical breadth - not just keywords."* - Koray Tugberk GUBUR
