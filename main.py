from crawler import crawl_website
from analyzer import analyze_page
from reporter import save_report

website = input("Enter website URL: ")

# Crawl website
pages = crawl_website(website)

print(f"\nTotal pages found: {len(pages)}\n")

results = []

# Analyze all pages
for page in pages:

    print("Analyzing:", page)

    result = analyze_page(page)

    results.append(result)

# Save report
save_report(results)

print("\nDONE.")