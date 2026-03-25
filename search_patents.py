#!/usr/bin/env python3
"""Search US patents via USPTO PatentsView API (free, no key)"""
import requests, argparse, json, csv, sys

def search_patents(query, limit=10):
    resp = requests.post('https://api.patentsview.org/patents/query', json={
        'q': {'_text_any': {'patent_abstract': query}},
        'f': ['patent_number','patent_title','patent_date','assignee_organization','patent_abstract'],
        'o': {'per_page': limit},
        's': [{'patent_date': 'desc'}]
    })
    return resp.json().get('patents', [])

def main():
    parser = argparse.ArgumentParser(description='Search US Patents (free API)')
    parser.add_argument('query', help='Search query')
    parser.add_argument('--limit', type=int, default=10)
    parser.add_argument('--format', choices=['text','json','csv'], default='text')
    parser.add_argument('--output', help='Output file')
    args = parser.parse_args()
    
    patents = search_patents(args.query, args.limit)
    
    if args.format == 'json':
        out = json.dumps(patents, indent=2)
        if args.output:
            with open(args.output,'w') as f: f.write(out)
        else:
            print(out)
    elif args.format == 'csv':
        out = open(args.output,'w',newline='') if args.output else sys.stdout
        w = csv.writer(out)
        w.writerow(['Number','Title','Date','Assignee'])
        for p in patents:
            assignee = p.get('assignees',[{}])[0].get('assignee_organization','')
            w.writerow([p['patent_number'],p['patent_title'],p['patent_date'],assignee])
        if args.output: out.close()
    else:
        for p in patents:
            assignee = p.get('assignees',[{}])[0].get('assignee_organization','Individual')
            print(f"[{p['patent_number']}] {p['patent_title']}")
            print(f"  Date: {p['patent_date']} | Assignee: {assignee}\n")
    
    print(f"\nFound {len(patents)} patents", file=sys.stderr)

if __name__ == '__main__':
    main()
