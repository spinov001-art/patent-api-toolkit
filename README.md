# Free Patent API Toolkit 📜

> Search millions of patents using free APIs. No API key required for USPTO. Python toolkit for patent research, competitive intelligence, and IP analysis.

## APIs Covered

| API | Patents | Key Required | Coverage |
|-----|---------|-------------|----------|
| [USPTO PatentsView](https://patentsview.org/apis) | 8M+ US patents | ❌ No | US patents since 1976 |
| [EPO Open Patent Services](https://www.epo.org/searching-for-patents/data/web-services/ops.html) | 100M+ worldwide | ✅ Free key | Global patent data |
| [Lens.org](https://www.lens.org/) | 200M+ patents + papers | ✅ Free key | Patents + scholarly works |

## Quick Start

```bash
pip install requests
python search_patents.py "machine learning drug discovery" --limit 10
```

## Search US Patents (No Key Needed)

```python
import requests

def search_patents(query, limit=10):
    """Search USPTO PatentsView API"""
    resp = requests.post('https://api.patentsview.org/patents/query', json={
        'q': {'_text_any': {'patent_abstract': query}},
        'f': ['patent_number', 'patent_title', 'patent_date', 
              'assignee_organization', 'patent_abstract'],
        'o': {'per_page': limit},
        's': [{'patent_date': 'desc'}]
    })
    
    patents = resp.json().get('patents', [])
    for p in patents:
        print(f"[{p['patent_number']}] {p['patent_title']}")
        assignee = p.get('assignees', [{}])[0].get('assignee_organization', 'Individual')
        print(f"  Date: {p['patent_date']} | Assignee: {assignee}")
        print(f"  {p.get('patent_abstract', '')[:150]}...\n")
    
    return patents

# Search for AI patents
search_patents('artificial intelligence natural language processing')
```

## Search by Company

```python
def patents_by_company(company, limit=20):
    """Find all patents by a specific company"""
    resp = requests.post('https://api.patentsview.org/patents/query', json={
        'q': {'assignee_organization': company},
        'f': ['patent_number', 'patent_title', 'patent_date', 'patent_abstract'],
        'o': {'per_page': limit},
        's': [{'patent_date': 'desc'}]
    })
    
    patents = resp.json().get('patents', [])
    print(f"\n{company} — {len(patents)} recent patents:\n")
    for p in patents:
        print(f"  [{p['patent_date']}] {p['patent_title']}")
    
    return patents

# What is Google patenting?
patents_by_company('Google LLC')
```

## Export to CSV

```python
import csv

def export_patents(query, filename='patents.csv', limit=100):
    patents = search_patents(query, limit=limit)
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Patent Number', 'Title', 'Date', 'Assignee', 'Abstract'])
        for p in patents:
            assignee = p.get('assignees', [{}])[0].get('assignee_organization', '')
            writer.writerow([
                p['patent_number'], p['patent_title'], 
                p['patent_date'], assignee,
                p.get('patent_abstract', '')[:500]
            ])
    
    print(f"Exported {len(patents)} patents to {filename}")

export_patents('blockchain supply chain')
```

## Use Cases

- **Competitive intelligence**: Monitor competitor patent filings
- **Investment research**: Analyze patent portfolios before investing
- **R&D planning**: Check existing patents before starting research
- **Academic research**: Study innovation trends by technology/region
- **Legal due diligence**: Pre-search for patent conflicts

## Part of the Research API Suite

| Toolkit | Coverage |
|---------|----------|
| [OpenAlex](https://github.com/spinov001-art/openalex-research-toolkit) | 250M+ academic works |
| [PubMed](https://github.com/spinov001-art/pubmed-research-toolkit) | 36M+ medical papers |
| [ClinicalTrials.gov](https://github.com/spinov001-art/clinicaltrials-research-toolkit) | 500K+ clinical trials |
| **Patent Toolkit** (this) | 8M+ US patents |
| [Full collection](https://github.com/spinov001-art/awesome-free-research-apis) | All toolkits |

## License

MIT

---

*Built by [Aleksej Spinov](https://github.com/spinov001-art) — making research data accessible to everyone.*
