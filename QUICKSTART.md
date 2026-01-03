# Quick Start Guide

Get started with the Koray SEO Auditor in 3 simple steps!

## Step 1: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install spaCy language model (required for entity extraction)
python -m spacy download en_core_web_sm

# Install the package
pip install -e .
```

## Step 2: Test with Sample Data

```bash
# Run the auditor on the sample dataset
koray-seo sample_data/sample_crawl.csv

# Or use the test script
python test_sample.py
```

## Step 3: View Your Reports

```bash
# Reports are saved in the reports/ directory
ls -la reports/

# View the HTML report in your browser
# Mac
open reports/seo_audit_*.html

# Linux
xdg-open reports/seo_audit_*.html

# Or view the console output for immediate insights
```

## What the Sample Data Shows

The sample dataset (30 URLs) demonstrates:

### ✅ Good Examples
- **Comprehensive content** (1800-2250 words)
- **Question-format H2s** (following Koray's framework)
- **Entity-rich content** with semantic optimization
- **Proper heading hierarchy**

### ❌ Common Issues
- **Thin content** (< 500 words on some pages)
- **Missing H1s** or H1/title misalignment
- **Non-question H2s** (violating Q&A format)
- **Poor semantic coherence**

### 📊 Expected Results
- **Semantic SEO Score:** ~65-70%
- **Topical Authority:** 65-75/100
- **Unique Entities:** 150-200
- **Average Word Count:** ~1,200 words

## Next Steps

### 1. Review the Sample Report
Look at the generated reports to understand:
- How violations are identified
- What recommendations are provided
- How scores are calculated

### 2. Use Your Own Data

Export from Screaming Frog:
```bash
# In Screaming Frog SEO Spider:
# 1. Complete your website crawl
# 2. Go to: Bulk Export > Response Codes > All
# 3. Save the CSV file
# 4. Run the auditor:

koray-seo /path/to/your/screaming_frog_export.csv
```

### 3. Compare Results

Run audits regularly to track improvements:
```bash
# Before optimization
koray-seo site_crawl_before.csv --output reports/before/

# After optimization
koray-seo site_crawl_after.csv --output reports/after/

# Compare the scores!
```

## Advanced Usage

### Skip Specific Analyses
```bash
# Faster analysis (skip entity extraction)
koray-seo sample_data/sample_crawl.csv --skip-entities

# Focus on semantic only
koray-seo sample_data/sample_crawl.csv --skip-topical --skip-content
```

### Verbose Mode
```bash
# See detailed progress
koray-seo sample_data/sample_crawl.csv -v
```

### Custom Output Directory
```bash
# Save to specific location
koray-seo sample_data/sample_crawl.csv --output client_reports/example_com/
```

## Programmatic Usage

Use the Python API:

```python
from seo_auditor import ScreamingFrogParser, SemanticAnalyzer

# Parse CSV
parser = ScreamingFrogParser('sample_data/sample_crawl.csv')
data = parser.parse()
content_pages = parser.get_content_pages()

# Run analysis
analyzer = SemanticAnalyzer()
results = analyzer.analyze_site(content_pages)

# View results
print(f"Average Score: {results['average_score']:.1f}%")
print(f"Common Violations: {results['common_violations'][:3]}")
```

## Troubleshooting

### "No module named 'seo_auditor'"
```bash
pip install -e .
```

### "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### "CSV file not found"
```bash
# Use absolute path
koray-seo /home/user/Koray/sample_data/sample_crawl.csv
```

### Import errors
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

## Getting Help

- **Documentation:** See `README.md` for complete documentation
- **Examples:** See `USAGE_EXAMPLES.md` for detailed usage examples
- **Sample Data:** See `sample_data/README.md` for dataset information

## Ready to Optimize!

You're all set! Run the auditor on the sample data to see it in action, then use it on your own website to discover optimization opportunities.

Happy optimizing! 🚀
