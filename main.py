print("Hello World")

import requests
print ("Requests Library Working!")

url="https://google.com"

response= requests.get(url)

print("Website Status Code:",response.status_code)

from bs4 import BeautifulSoup

soup = BeautifulSoup(response.text, "html.parser")

title = soup.title.string if soup.title else "No Title Found"

print("\nWebsite Title:", title)

meta = soup.find("meta", attrs={"name": "description"})

if meta:
    print("Meta Description:", meta.get("content"))
else:
    print("No Meta Description Found")

print("\nH1 Headings:")
for heading in soup.find_all("h1"):
    print(heading.get_text(strip=True))

print("\nH2 Headings:")
for heading in soup.find_all("h2"):
    print(heading.get_text(strip=True))

print("\nSEO HTML Extraction Completed!")


# AUTOMATIC SEO ANALYSIS

print("\n========== SEO ANALYSIS ==========")

seo_score = 0

# 1. Check Website Title
if title != "No Title Found":
    print("Title: PASS")
    seo_score += 15
else:
    print("Title: FAIL")

# 2. Check Title Length
if 30 <= len(title) <= 60:
    print("Title Length: PASS")
    seo_score += 10
else:
    print("Title Length: NEEDS IMPROVEMENT")

# 3. Check Meta Description
if meta:
    print("Meta Description: PASS")
    seo_score += 15
else:
    print("Meta Description: FAIL")

# 4. Check Meta Description Length
if meta and 120 <= len(meta.get("content", "")) <= 160:
    print("Description Length: PASS")
    seo_score += 10
else:
    print("Description Length: NEEDS IMPROVEMENT")

# 5. Check H1 Heading
h1_headings = soup.find_all("h1")

if len(h1_headings) == 1:
    print("H1 Heading: PASS")
    seo_score += 20
else:
    print("H1 Heading: NEEDS IMPROVEMENT")

# 6. Check H2 Heading
h2_headings = soup.find_all("h2")

if len(h2_headings) > 0:
    print("H2 Heading: PASS")
    seo_score += 10
else:
    print("H2 Heading: NEEDS IMPROVEMENT")

# 7. Check Image ALT Text
images = soup.find_all("img")

if len(images) > 0 and all(img.get("alt") for img in images):
    print("Image ALT Text: PASS")
    seo_score += 20
elif len(images) == 0:
    print("Images: No images found")
else:
    print("Image ALT Text: NEEDS IMPROVEMENT")

# Final SEO Score
print("\n========== FINAL SEO SCORE ==========")
print("Your Website SEO Score:", seo_score, "/ 100")
print("SEO Analysis Completed!")

# SEO IMPROVEMENT SUGGESTIONS

print("\n========== SEO IMPROVEMENT SUGGESTIONS ==========")

suggestions = []

if title == "No Title Found":
    suggestions.append("Add a proper website title.")

if not (30 <= len(title) <= 60):
    suggestions.append("Improve title length. Keep it between 30 and 60 characters.")

if not meta:
    suggestions.append("Add a meta description.")

elif not (120 <= len(meta.get("content", "")) <= 160):
    suggestions.append("Improve meta description length.")

if len(h1_headings) == 0:
    suggestions.append("Add an H1 heading.")

elif len(h1_headings) > 1:
    suggestions.append("Use only one main H1 heading.")

if len(h2_headings) == 0:
    suggestions.append("Add H2 headings.")

for img in images:
    if not img.get("alt"):
        suggestions.append("Add ALT text to all images.")

if len(suggestions) == 0:
    print("Great! No basic SEO issues found.")
else:
    for number, suggestion in enumerate(suggestions, start=1):
        print(number, ".", suggestion)

print("\nSEO Suggestions Completed!")


# BROKEN LINKS CHECKER

from urllib.parse import urljoin

print("\n========== BROKEN LINKS CHECKER ==========")

links = soup.find_all("a", href=True)

print("Total Links Found:", len(links))

broken_links = []

for link in links[:10]:

    link_url = urljoin(url, link["href"])

    try:
        link_response = requests.get(link_url, timeout=5)

        if link_response.status_code >= 400:
            print("Broken Link:", link_url)
            broken_links.append(link_url)
        else:
            print("Working Link:", link_url)

    except requests.RequestException:
        print("Unable to Access:", link_url)
        broken_links.append(link_url)

print("\nTotal Broken Links:", len(broken_links))

print("\nBroken Links Checking Completed!")


# FINAL SEO REPORT

print("\n================================")
print("       FINAL SEO REPORT")
print("================================")

print("Website URL:", url)
print("Website Title:", title)

if meta:
    print("Meta Description:", meta.get("content"))
else:
    print("Meta Description: Missing")

print("Total H1 Headings:", len(h1_headings))
print("Total H2 Headings:", len(h2_headings))

print("SEO Score:", seo_score, "/ 100")

print("Total Links Found:", len(links))
print("Total Broken Links:", len(broken_links))

print("\nSEO Suggestions:")

if len(suggestions) == 0:
    print("No basic SEO issues found.")
else:
    for suggestion in suggestions:
        print("-", suggestion)

print("\n================================")
print("       REPORT GENERATED")
print("================================")


# SAVE SEO REPORT AS TEXT FILE

report = f"""
========== SEO REPORT ==========

Website URL: {url}
Website Title: {title}

Meta Description:
{meta.get("content") if meta else "Missing"}

Total H1 Headings: {len(h1_headings)}
Total H2 Headings: {len(h2_headings)}

SEO Score: {seo_score}/100

Total Links Found: {len(links)}
Total Broken Links: {len(broken_links)}

SEO Suggestions:
"""

for suggestion in suggestions:
    report += "- " + suggestion + "\n"

report += "\nSEO Report Generated Successfully!"

with open("seo_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\nSEO Report Saved Successfully!")
print("File Name: seo_report.txt")

