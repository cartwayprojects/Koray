# Sample Dataset

This directory contains sample data for testing the Koray SEO Auditor.

## Files

- `sample_crawl.csv` - Sample Screaming Frog export with 30 URLs
- `README.md` - This file

## Sample Data Description

The sample dataset represents a fictional digital marketing agency website with:

### Page Types
- **Homepage** - Main landing page
- **Service Pages** - SEO services, content writing, link building, etc.
- **Blog Posts** - Educational content on various SEO topics
- **Informational Pages** - About, contact, privacy policy, resources

### Data Characteristics

**Good Examples (Following Koray's Framework):**
- `/blog/semantic-seo-guide` - Comprehensive content, question-format H2s, good word count
- `/blog/topical-authority` - 2100 words, proper structure, entity-rich
- `/blog/entity-seo` - Excellent semantic optimization
- `/blog/content-clusters` - Well-structured with Q&A format

**Pages with Issues:**
- `/blog/content-strategy` - Title and H1 mismatch (single macro context violation)
- `/blog/keyword-research` - Thin content (420 words)
- `/blog/heading-hierarchy` - Missing H1
- `/about` - Very thin content (280 words)
- `/blog/thin-content` - Poor structure and minimal content

**Mixed Quality:**
- `/services/seo-audit` - Good structure but moderate word count
- `/blog/meta-descriptions` - Decent content but could be more comprehensive

## What the Auditor Will Find

### Semantic SEO Issues
- ✗ Pages with title/H1 misalignment
- ✗ H2s not formatted as questions
- ✗ Thin content (< 800 words)
- ✗ Missing or poor meta descriptions
- ✓ Many pages following best practices

### Topical Authority
- **Expected Score:** 65-75/100
- Good topic breadth (SEO, content, technical, local, e-commerce)
- Moderate topic depth (some topics covered multiple times)
- Some content clustering around core topics

### Entity Coverage
- **Expected Entities:** 150-200 unique entities
- Core entities: SEO, Google, content, optimization, semantic search
- Entity types: Organizations, concepts, products, techniques

### Content Structure
- **Average Word Count:** ~1,200 words
- ~30% of pages with thin content
- ~50% using question-format H2s
- Mixed heading hierarchy compliance

## How to Use

```bash
# Run the auditor on the sample data
koray-seo sample_data/sample_crawl.csv

# Run with verbose output
koray-seo sample_data/sample_crawl.csv -v

# Save reports to custom directory
koray-seo sample_data/sample_crawl.csv --output sample_reports/
```

## Expected Output

The auditor should identify:

1. **Critical Issues:**
   - 7-8 pages with thin content
   - 3-4 pages with heading hierarchy problems
   - 10-12 pages not using question format

2. **Top Performers:**
   - `/blog/on-page-seo` (2250 words)
   - `/blog/topical-authority` (2100 words)
   - `/blog/content-clusters` (2080 words)

3. **Bottom Performers:**
   - `/contact` (190 words)
   - `/about` (280 words)
   - `/blog/thin-content` (310 words)

4. **Topical Clusters:**
   - SEO fundamentals cluster (semantic, entity, on-page)
   - Technical SEO cluster (technical audit, crawling, indexing)
   - Content strategy cluster (clusters, Q&A, user experience)

## Customizing the Sample

You can edit `sample_crawl.csv` to:
- Add more URLs
- Change word counts
- Modify titles and headings
- Test specific scenarios

Just maintain the CSV column structure:
```
Address,Status Code,Indexability,Content Type,Title 1,Meta Description 1,H1-1,H2-1,H2-2,H2-3,H3-1,H3-2,Word Count,Unique Inlinks,Unique Outlinks
```

## Real-World Testing

For real-world testing:
1. Download Screaming Frog SEO Spider
2. Crawl your actual website
3. Export using: Bulk Export > Response Codes > All
4. Run the auditor on your real data
