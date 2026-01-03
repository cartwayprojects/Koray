# Usage Examples

This guide provides detailed examples of using the Koray SEO Auditor.

## Table of Contents

1. [Command-Line Usage](#command-line-usage)
2. [Python API Usage](#python-api-usage)
3. [Screaming Frog Export Guide](#screaming-frog-export-guide)
4. [Interpreting Results](#interpreting-results)

## Command-Line Usage

### Basic Audit

Run a complete audit on your Screaming Frog CSV export:

```bash
koray-seo crawl_data.csv
```

This will:
- Parse the CSV file
- Run all analyses (entity, semantic, topical, content)
- Generate reports in the `reports/` directory
- Display results in the console

### Custom Output Directory

Specify where to save reports:

```bash
koray-seo crawl_data.csv --output my_reports/
```

### Verbose Mode

See detailed logging during execution:

```bash
koray-seo crawl_data.csv -v
```

### Selective Analysis

Skip specific analyses to save time:

```bash
# Skip entity analysis (faster, but less comprehensive)
koray-seo crawl_data.csv --skip-entities

# Skip topical authority (focus on semantic and content)
koray-seo crawl_data.csv --skip-topical

# Run only semantic analysis
koray-seo crawl_data.csv --skip-entities --skip-topical --skip-content
```

### Complete Example

```bash
koray-seo /path/to/screaming_frog_export.csv \
  --output client_reports/example_com/ \
  --verbose
```

## Python API Usage

### Basic Script

```python
from seo_auditor import (
    ScreamingFrogParser,
    EntityAnalyzer,
    SemanticAnalyzer,
    TopicalAnalyzer,
    ContentAnalyzer,
    ReportGenerator
)

# Parse Screaming Frog CSV
parser = ScreamingFrogParser('crawl_data.csv')
data = parser.parse()
content_pages = parser.get_content_pages()

# Run analyses
entity_analyzer = EntityAnalyzer()
entity_results = entity_analyzer.analyze_entity_coverage(content_pages)

semantic_analyzer = SemanticAnalyzer()
semantic_results = semantic_analyzer.analyze_site(content_pages)

topical_analyzer = TopicalAnalyzer()
topical_results = topical_analyzer.assess_topical_authority(content_pages)

content_analyzer = ContentAnalyzer()
content_results = content_analyzer.analyze_site_content(content_pages)

# Generate reports
report = ReportGenerator('reports/')
report.add_analysis('entity_analysis', entity_results)
report.add_analysis('semantic_analysis', semantic_results)
report.add_analysis('topical_authority', topical_results)
report.add_analysis('content_analysis', content_results)

# Save reports
report.save_all_reports()

# Or print to console
report.print_report()
```

### Analyze Single Page

```python
from seo_auditor import ScreamingFrogParser, SemanticAnalyzer

# Parse CSV
parser = ScreamingFrogParser('crawl_data.csv')
parser.parse()

# Extract specific page data
page_url = 'https://example.com/page'
page_data = parser.extract_page_data(page_url)

# Analyze single page
analyzer = SemanticAnalyzer()
results = analyzer.analyze_page(page_data)

print(f"Score: {results['score']}")
print(f"Violations: {results['violations']}")
print(f"Recommendations: {results['recommendations']}")
```

### Custom Entity Analysis

```python
from seo_auditor import EntityAnalyzer

analyzer = EntityAnalyzer()

# Extract entities from text
text = """
Apple Inc. is a technology company based in Cupertino, California.
Tim Cook is the CEO. The company makes iPhone, iPad, and Mac products.
"""

entities = analyzer.extract_entities(text)
print(entities)
# Output: {'ORG': ['Apple Inc.', 'Apple'], 'GPE': ['Cupertino', 'California'],
#          'PERSON': ['Tim Cook'], 'PRODUCT': ['iPhone', 'iPad', 'Mac']}

# Calculate entity density
density = analyzer.calculate_entity_density(text, entities)
print(f"Entity density: {density}%")
```

### Create Topical Map

```python
from seo_auditor import ScreamingFrogParser, TopicalAnalyzer

# Parse and get content
parser = ScreamingFrogParser('crawl_data.csv')
parser.parse()
content_pages = parser.get_content_pages()

# Create topical map
analyzer = TopicalAnalyzer()
topical_map = analyzer.create_topical_map(
    content_pages,
    core_topic="SEO"
)

print(f"Core topics: {topical_map['topic_layers']['core']}")
print(f"Content groups: {len(topical_map['content_groups'])}")
```

### Batch Processing

```python
import glob
from pathlib import Path
from seo_auditor import ScreamingFrogParser, SemanticAnalyzer, ReportGenerator

# Process multiple CSV files
csv_files = glob.glob('exports/*.csv')

for csv_file in csv_files:
    print(f"Processing {csv_file}...")

    # Parse
    parser = ScreamingFrogParser(csv_file)
    parser.parse()
    content_pages = parser.get_content_pages()

    # Analyze
    analyzer = SemanticAnalyzer()
    results = analyzer.analyze_site(content_pages)

    # Generate report
    filename = Path(csv_file).stem
    report = ReportGenerator(f'reports/{filename}/')
    report.add_analysis('semantic_analysis', results)
    report.save_all_reports()

    print(f"✓ Completed {filename} - Score: {results['average_score']:.1f}%")
```

## Screaming Frog Export Guide

### Recommended Settings

**Before Crawling:**

1. **Configuration > Spider**
   - Mode: Spider
   - Limit: 10,000 URLs (or unlimited)
   - Follow Internal: nofollow

2. **Configuration > Limits**
   - Max Folder Depth: 10
   - Max URI Length: 2048

3. **Configuration > Content**
   - Extract H1 & H2: Yes
   - Word Count: Yes
   - Render JavaScript: Yes (if needed)

### Export Process

**Option 1: Bulk Export (Recommended)**

1. Complete your crawl
2. Go to **Bulk Export > Response Codes > All**
3. Choose export location
4. Wait for export to complete
5. Use the exported CSV with the auditor

**Option 2: Custom Export**

1. Complete your crawl
2. Click **Internal** tab
3. Filter by **HTML** in Content Type
4. Select all columns you need:
   - Address
   - Status Code
   - Title 1
   - Meta Description 1
   - H1-1, H1-2
   - H2-1, H2-2, H2-3
   - Word Count
   - Indexability
5. Export to CSV

### Required Columns

**Minimum:**
- `Address` - Page URL
- `Status Code` - HTTP status
- `Title 1` - Page title
- `H1-1` - First H1

**Recommended:**
- `Meta Description 1`
- `H2-1`, `H2-2`, `H2-3` - H2 headings
- `H3-1`, `H3-2` - H3 headings
- `Word Count`
- `Indexability`

## Interpreting Results

### Semantic SEO Scores

- **90-100%**: Excellent semantic optimization
- **75-89%**: Good semantic SEO, minor improvements needed
- **60-74%**: Moderate semantic SEO, several improvements needed
- **Below 60%**: Poor semantic SEO, major improvements required

### Topical Authority Scores

- **80-100**: Strong topical authority
  - Comprehensive topic coverage
  - Multiple pages per core topic
  - Well-organized content clusters

- **60-79**: Good foundation
  - Decent topic breadth
  - Some topic depth
  - Room for expansion

- **40-59**: Developing authority
  - Limited topic coverage
  - Thin content depth
  - Needs more comprehensive content

- **0-39**: Limited authority
  - Narrow topic focus
  - Sparse content
  - Requires significant expansion

### Common Violations & Fixes

**"Title and H1 have low semantic overlap"**
- Fix: Align title and H1 to focus on the same topic
- Example: Title: "SEO Guide" → H1: "Complete SEO Guide for 2026"

**"H2 not formatted as a question"**
- Fix: Convert H2s to user questions
- Example: "SEO Benefits" → "What are the benefits of SEO?"

**"Thin content"**
- Fix: Expand to 1200+ words with comprehensive information
- Add entity-rich content with specific examples

**"Missing meta description"**
- Fix: Add 150-160 character meta description
- Include target keywords and call-to-action

**"Low semantic coherence between headings"**
- Fix: Ensure headings relate to the same core topic
- Use semantic variations, not unrelated concepts

### Report File Locations

After running the auditor, find reports in:

```
reports/
├── seo_audit_YYYYMMDD_HHMMSS.json      # Complete data
├── seo_audit_YYYYMMDD_HHMMSS.html      # Visual report
├── semantic_analysis_YYYYMMDD_HHMMSS.csv   # Page scores
├── content_analysis_YYYYMMDD_HHMMSS.csv    # Content metrics
└── topical_coverage_YYYYMMDD_HHMMSS.csv    # Topic distribution
```

### Next Steps After Audit

1. **Review Critical Issues**: Fix problems affecting >30% of pages first
2. **Optimize Top Violations**: Address the most common violations
3. **Improve Bottom Performers**: Focus on pages with scores <60%
4. **Expand Topical Authority**: Create content for identified gaps
5. **Monitor Progress**: Re-run audit monthly to track improvements

## Advanced Usage

### Integration with CI/CD

```yaml
# .github/workflows/seo-audit.yml
name: Monthly SEO Audit

on:
  schedule:
    - cron: '0 0 1 * *'  # First day of each month

jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'

      - name: Install dependencies
        run: |
          pip install koray-seo-auditor
          python -m spacy download en_core_web_sm

      - name: Run audit
        run: koray-seo crawl_data.csv --output reports/

      - name: Upload reports
        uses: actions/upload-artifact@v2
        with:
          name: seo-reports
          path: reports/
```

### Custom Analysis

```python
# custom_analyzer.py
from seo_auditor import ScreamingFrogParser, SemanticAnalyzer

class CustomAnalyzer:
    def __init__(self, csv_file):
        self.parser = ScreamingFrogParser(csv_file)
        self.data = self.parser.parse()
        self.content_pages = self.parser.get_content_pages()

    def find_pages_without_questions(self):
        """Find pages not using question format in H2s"""
        analyzer = SemanticAnalyzer()
        pages_without_questions = []

        for _, row in self.content_pages.iterrows():
            result = analyzer.analyze_page(row.to_dict())

            # Check for H2 question violation
            for violation in result['violations']:
                if 'H2 not formatted as a question' in violation:
                    pages_without_questions.append(result['url'])
                    break

        return pages_without_questions

# Usage
analyzer = CustomAnalyzer('crawl_data.csv')
pages = analyzer.find_pages_without_questions()
print(f"Pages needing H2 question format: {len(pages)}")
for url in pages[:10]:
    print(f"  - {url}")
```

---

For more examples and advanced usage, see the [GitHub repository](https://github.com/cartwayprojects/Koray).
