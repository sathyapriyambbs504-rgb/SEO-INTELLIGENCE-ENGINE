
import streamlit as st
import requests
from bs4 import BeautifulSoup
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from io import BytesIO
from urllib.parse import urljoin, urlparse
from fastembed import TextEmbedding

st.set_page_config(
    page_title="AI SEO Intelligence Engine",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 AI-Powered SEO Intelligence Engine")
st.write("Analyze your website and discover SEO improvement opportunities.")

st.divider()

website_url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
)

if st.button("Analyze Website", type="primary"):

    if not website_url:
        st.warning("Please enter a website URL.")

    else:
        if not website_url.startswith(("http://", "https://")):
            website_url = "https://" + website_url

        try:
            with st.spinner("Analyzing your website..."):

                response = requests.get(
                    website_url,
                    headers={"User-Agent": "Mozilla/5.0"},
                    timeout=15
                )

                response.raise_for_status()

                soup = BeautifulSoup(response.text, "html.parser")

                title = (
                    soup.title.get_text(strip=True)
                    if soup.title else ""
                )

                meta = soup.find(
                    "meta",
                    attrs={"name": "description"}
                )

                description = (
                    meta.get("content", "").strip()
                    if meta else ""
                )

                h1 = soup.find_all("h1")
                h2 = soup.find_all("h2")
                images = soup.find_all("img")
                links = soup.find_all("a", href=True)

                score = 0
                suggestions = []

                if title:
                    score += 15
                else:
                    suggestions.append("Add a website title.")

                if 30 <= len(title) <= 60:
                    score += 10
                else:
                    suggestions.append(
                        "Keep the title between 30 and 60 characters."
                    )

                if description:
                    score += 15
                else:
                    suggestions.append("Add a meta description.")

                if 120 <= len(description) <= 160:
                    score += 10
                else:
                    suggestions.append(
                        "Improve meta description length."
                    )

                if len(h1) == 1:
                    score += 20
                else:
                    suggestions.append(
                        "Use exactly one main H1 heading."
                    )

                if len(h2) > 0:
                    score += 10
                else:
                    suggestions.append("Add H2 headings.")

                if images and all(img.get("alt") for img in images):
                    score += 20
                elif images:
                    suggestions.append(
                        "Add ALT text to images."
                    )

                internal_links = []
                domain = urlparse(website_url).netloc

                for link in links:
                    link_url = urljoin(
                        website_url,
                        link["href"]
                    )

                    if urlparse(link_url).netloc == domain:
                        internal_links.append(link_url)

                st.success("Website analysis completed!")

                st.subheader("SEO Score")

                st.metric("SEO Score", f"{score}/100")

                st.progress(score / 100)

                col1, col2, col3, col4 = st.columns(4)

                col1.metric("H1 Headings", len(h1))
                col2.metric("H2 Headings", len(h2))
                col3.metric("Images", len(images))
                col4.metric("Internal Links", len(internal_links))

                st.divider()

                st.subheader("Website Information")

                st.write("**Website URL:**", website_url)
                st.write("**Page Title:**", title or "Missing")
                st.write(
                    "**Meta Description:**",
                    description or "Missing"
                )

                st.subheader("SEO Improvement Suggestions")

                if suggestions:
                    for item in suggestions:
                        st.warning(item)
                else:
                    st.success("No basic SEO issues detected.")

                st.subheader("Page Headings")

                st.write("**H1 Headings**")

                for heading in h1:
                    st.write("- " + heading.get_text(strip=True))

                st.write("**H2 Headings**")

                for heading in h2:
                    st.write("- " + heading.get_text(strip=True))

                st.subheader("Internal Links")

                st.write("Total Internal Links:", len(internal_links))

                report = f"""
AI-POWERED SEO INTELLIGENCE ENGINE
==================================

Website URL: {website_url}
Website Title: {title or "Missing"}
Meta Description: {description or "Missing"}

SEO Score: {score}/100

H1 Headings: {len(h1)}
H2 Headings: {len(h2)}
Images: {len(images)}
Internal Links: {len(internal_links)}

SEO Suggestions:
"""

                for item in suggestions:
                    report += "- " + item + "\n"

                st.download_button(
                    "Download SEO Report",
                    data=report,
                    file_name="seo_audit_report.txt",
                    mime="text/plain"
                )

        except requests.RequestException as error:
            st.error(f"Website connection failed: {error}")

        except Exception as error:
            st.error(f"An error occurred: {error}")


# MULTI-PAGE WEBSITE CRAWLER

st.divider()

st.header("🌐 Advanced Website Crawler")

st.write("Crawl multiple pages and identify technical SEO issues.")

if st.button("Run Multi-Page SEO Crawler", type="primary"):

    if not website_url:
        st.warning("Please enter a website URL in the main URL box.")

    else:
        with st.spinner("Crawling website pages..."):

            start_url = website_url
            domain = urlparse(start_url).netloc

            visited = set()
            pending = [start_url]
            page_results = []
            all_internal_links = set()

            max_pages = 10

            while pending and len(visited) < max_pages:

                current_url = pending.pop(0)

                if current_url in visited:
                    continue

                try:
                    page_response = requests.get(
                        current_url,
                        headers={"User-Agent": "Mozilla/5.0"},
                        timeout=10
                    )

                    visited.add(current_url)

                    if page_response.status_code >= 400:
                        continue

                    page_soup = BeautifulSoup(
                        page_response.text,
                        "html.parser"
                    )

                    page_title = (
                        page_soup.title.get_text(strip=True)
                        if page_soup.title else ""
                    )

                    page_meta = page_soup.find(
                        "meta",
                        attrs={"name": "description"}
                    )

                    page_h1 = page_soup.find_all("h1")
                    page_images = page_soup.find_all("img")

                    missing_alt = sum(
                        1 for img in page_images
                        if not img.get("alt")
                    )

                    page_results.append({
                        "URL": current_url,
                        "Title": page_title or "Missing",
                        "Meta Description": (
                            "Present" if page_meta else "Missing"
                        ),
                        "H1 Count": len(page_h1),
                        "Images": len(page_images),
                        "Missing ALT": missing_alt
                    })

                    for link in page_soup.find_all("a", href=True):

                        next_url = urljoin(
                            current_url,
                            link["href"]
                        )

                        parsed = urlparse(next_url)

                        if (
                            parsed.scheme in ["http", "https"]
                            and parsed.netloc == domain
                        ):

                            clean_url = next_url.split("#")[0]

                            all_internal_links.add(clean_url)

                            if (
                                clean_url not in visited
                                and clean_url not in pending
                                and len(pending) < 100
                            ):
                                pending.append(clean_url)

                except requests.RequestException:
                    continue

            st.success("Website Crawling Completed!")

            st.metric("Pages Crawled", len(visited))

            st.metric(
                "Internal Links Discovered",
                len(all_internal_links)
            )
            st.session_state["dashboard_total_pages"] = len(page_results)
            st.session_state["dashboard_seo_score"] = st.session_state.get("dashboard_seo_score", 0)
            if page_results:

                st.subheader("Crawled Page Details")

                st.dataframe(
                    page_results,
                    use_container_width=True
                )

                titles = [
                    item["Title"]
                    for item in page_results
                    if item["Title"] != "Missing"
                ]

                duplicate_titles = [
                    title for title in set(titles)
                    if titles.count(title) > 1
                ]

                st.subheader("Technical SEO Issues")

                for item in page_results:

                    if item["Title"] == "Missing":
                        st.warning(
                            f"Missing title: {item['URL']}"
                        )

                    if item["Meta Description"] == "Missing":
                        st.warning(
                            f"Missing meta description: {item['URL']}"
                        )

                    if item["H1 Count"] != 1:
                        st.warning(
                            f"H1 heading issue: {item['URL']}"
                        )

                    if item["Missing ALT"] > 0:
                        st.warning(
                            f"Images missing ALT text: {item['URL']}"
                        )

                if duplicate_titles:
                    st.error("Duplicate Page Titles Found:")

                    for duplicate in duplicate_titles:
                        st.write("-", duplicate)

                else:
                    st.success("No duplicate titles found.")

            else:
                st.warning("No pages could be crawled.")

                # BROKEN LINKS DETECTION

st.divider()

st.header("🔗 Broken Links Detection")

st.write("Identify broken internal and external links.")

if st.button("Check Broken Links", type="primary"):

    if not website_url:
        st.warning("Please enter a website URL.")

    else:
        with st.spinner("Checking links..."):

            try:
                check_response = requests.get(
                    website_url,
                    headers={"User-Agent": "Mozilla/5.0"},
                    timeout=15
                )

                check_soup = BeautifulSoup(
                    check_response.text,
                    "html.parser"
                )

                found_links = check_soup.find_all(
                    "a", href=True
                )

                broken_links = []
                working_links = []

                for link in found_links[:20]:

                    link_url = urljoin(
                        website_url,
                        link["href"]
                    )

                    try:
                        link_response = requests.get(
                            link_url,
                            headers={"User-Agent": "Mozilla/5.0"},
                            timeout=8,
                            allow_redirects=True
                        )

                        if link_response.status_code >= 400:
                            broken_links.append(link_url)
                        else:
                            working_links.append(link_url)

                    except requests.RequestException:
                        broken_links.append(link_url)

                st.success("Link Checking Completed!")

                st.metric("Total Links Checked", len(working_links) + len(broken_links))
                st.metric("Working Links", len(working_links))
                st.metric("Broken Links", len(broken_links))

                if broken_links:
                    st.subheader("Broken Links Found")

                    for item in broken_links:
                        st.error(item)

                else:
                    st.success("No broken links found!")

            except requests.RequestException as error:
                st.error(f"Website connection failed: {error}")

# AI KEYWORD RESEARCH AND CLUSTERING

st.divider()

st.header("🔑 AI Keyword Research and Clustering")

st.write("Discover keywords and group similar keywords.")

keyword_input = st.text_area(
    "Enter keywords (one keyword per line)",
    placeholder="Example:\nDigital marketing\nSEO tools\nWebsite optimization\nKeyword research"
)

if st.button("Analyze Keywords", type="primary"):

    if not keyword_input.strip():
        st.warning("Please enter some keywords.")

    else:
        keywords = [
            word.strip().lower()
            for word in keyword_input.split("\n")
            if word.strip()
        ]

        unique_keywords = list(dict.fromkeys(keywords))

        st.session_state["dashboard_keyword_opportunities"] = len(unique_keywords)

        st.success("Keyword Analysis Completed!")

        st.metric("Total Keywords", len(unique_keywords))

        st.subheader("Keyword List")

        for number, keyword in enumerate(unique_keywords, start=1):
            st.write(f"{number}. {keyword}")

        
        st.subheader("🤖 AI Semantic Keyword Clustering")

        @st.cache_resource
        def load_embedding_model():
            return TextEmbedding(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )

        try:
            with st.spinner("Creating AI semantic embeddings..."):

                model = load_embedding_model()
                vectors = list(model.embed(unique_keywords))
                vectors = [list(v) for v in vectors]

            def cosine_similarity(a, b):
                dot = sum(x * y for x, y in zip(a, b))
                norm_a = sum(x * x for x in a) ** 0.5
                norm_b = sum(y * y for y in b) ** 0.5

                if norm_a == 0 or norm_b == 0:
                    return 0.0

                return dot / (norm_a * norm_b)

            semantic_clusters = []

            for keyword, vector in zip(unique_keywords, vectors):

                placed = False

                for group in semantic_clusters:

                    centroid = [
                        sum(values) / len(values)
                        for values in zip(*group["vectors"])
                    ]

                    similarity = cosine_similarity(vector, centroid)

                    if similarity >= 0.65:
                        group["keywords"].append(keyword)
                        group["vectors"].append(vector)
                        placed = True
                        break

                if not placed:
                    semantic_clusters.append({
                        "keywords": [keyword],
                        "vectors": [vector]
                    })

            for i, group in enumerate(semantic_clusters, start=1):
                st.markdown(f"### Semantic Cluster {i}")

                for keyword in group["keywords"]:
                    st.write("- " + keyword)

            st.success("AI Semantic Keyword Clustering Completed!")

        except Exception as e:
            st.warning(f"Semantic clustering error: {e}")

# SEARCH INTENT DETECTION

st.divider()

st.header("🎯 Search Intent Detection")

st.write("Identify the purpose behind each search keyword.")

intent_input = st.text_area(
    "Enter keywords for intent analysis (one per line)",
    placeholder="Example:\nWhat is SEO\nBest SEO tools\nBuy SEO software\nGoogle Search Console"
)

if st.button("Detect Search Intent", type="primary"):

    if not intent_input.strip():
        st.warning("Please enter keywords.")

    else:
        intent_keywords = [
            word.strip()
            for word in intent_input.split("\n")
            if word.strip()
        ]

        intent_results = []

        for keyword in intent_keywords:

            text_keyword = keyword.lower()

            if any(word in text_keyword for word in [
                "buy", "purchase", "order", "price",
                "subscribe", "download"
            ]):
                intent = "Transactional"

            elif any(word in text_keyword for word in [
                "best", "top", "review", "compare",
                "comparison", "vs", "alternative"
            ]):
                intent = "Commercial"

            elif any(word in text_keyword for word in [
                "what", "how", "why", "guide",
                "tutorial", "meaning", "learn"
            ]):
                intent = "Informational"

            elif any(word in text_keyword for word in [
                "login", "official website", "homepage",
                "website","google search console"
            ]):
                intent = "Navigational"

            else:
                intent = "Informational (Default)"

            intent_results.append({
                "Keyword": keyword,
                "Search Intent": intent
            })

        st.success("Search Intent Analysis Completed!")

        st.dataframe(
            intent_results,
            use_container_width=True
        )

        st.info(
            "Note: This is a basic rule-based search intent detector. "
            "Advanced AI intent classification will be added later."
        )

# COMPETITOR KEYWORD GAP ANALYSIS

st.divider()

st.header("🏆 Competitor Keyword Gap Analysis")

st.write("Compare two websites to identify missing keyword opportunities.")

target_keywords_input = st.text_area(
    "Enter Target Website Keywords (one per line)",
    placeholder="SEO tools\nWebsite optimization\nDigital marketing"
)

competitor_keywords_input = st.text_area(
    "Enter Competitor Website Keywords (one per line)",
    placeholder="SEO tools\nKeyword research\nContent marketing"
)

if st.button("Analyze Keyword Gap", type="primary"):

    if not target_keywords_input.strip() or not competitor_keywords_input.strip():
        st.warning("Please enter keywords for both websites.")

    else:
        target_keywords = {
            word.strip().lower()
            for word in target_keywords_input.split("\n")
            if word.strip()
        }

        competitor_keywords = {
            word.strip().lower()
            for word in competitor_keywords_input.split("\n")
            if word.strip()
        }

        common_keywords = target_keywords.intersection(competitor_keywords)

        keyword_gaps = competitor_keywords.difference(target_keywords)

        st.success("Competitor Keyword Analysis Completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Target Keywords", len(target_keywords))
        col2.metric("Competitor Keywords", len(competitor_keywords))
        col3.metric("Keyword Gaps", len(keyword_gaps))

        st.subheader("Common Keywords")

        if common_keywords:
            for keyword in sorted(common_keywords):
                st.write("✅", keyword)
        else:
            st.write("No common keywords found.")

        st.subheader("Keyword Opportunities")

        if keyword_gaps:
            for keyword in sorted(keyword_gaps):
                st.warning(f"Opportunity: {keyword}")
        else:
            st.success("No keyword gaps found.")

        st.info(
            "Note: This is a basic keyword gap comparison using manually entered keywords. "
            "Automatic competitor website analysis will be added later."
        )



# AI SEO CONTENT RECOMMENDATION ENGINE

st.divider()

st.header("🤖 AI SEO Content Recommendation Engine")

st.write("Generate SEO-friendly titles, meta descriptions and content outlines.")

content_keyword = st.text_input(
    "Enter your main SEO keyword",
    placeholder="Example: Best SEO tools"
)

if st.button("Generate SEO Content", type="primary"):

    if not content_keyword.strip():
        st.warning("Please enter a keyword.")

    else:
        keyword = content_keyword.strip()

        seo_title = f"{keyword} - Complete Guide and Best Practices"

        meta_description = (
            f"Learn about {keyword}, explore important tips, "
            f"benefits and best practices to improve your website."
        )

        st.success("SEO Content Recommendations Generated!")

        st.subheader("SEO Title")
        st.write(seo_title)

        st.subheader("Meta Description")
        st.write(meta_description)

        st.subheader("Content Outline")

        st.write("H1:", keyword)

        st.write("H2: Introduction to", keyword)
        st.write("H2: Benefits of", keyword)
        st.write("H2: Important Features of", keyword)
        st.write("H2: Best Practices for", keyword)
        st.write("H2: Common Mistakes to Avoid")
        st.write("H2: Conclusion")

        st.subheader("Content Recommendations")

        st.write("- Use the main keyword naturally.")
        st.write("- Write useful and relevant information.")
        st.write("- Use headings to organize the content.")
        st.write("- Avoid keyword stuffing.")
        st.write("- Include relevant internal links.")

        st.info(
            "Note: This is a basic template-based content generator. "
            "Advanced AI content generation will be added later."
        )

# CONTENT QUALITY EVALUATION ENGINE

st.divider()

st.header("📊 Content Quality Evaluation Engine")

st.write("Evaluate website content based on SEO quality factors.")

quality_keyword = st.text_input(
    "Enter your target keyword",
    placeholder="Example: Digital Marketing"
)

quality_content = st.text_area(
    "Paste your website content",
    placeholder="Enter your website article or content here...",
    height=200
)

if st.button("Evaluate Content Quality", type="primary"):

    if not quality_keyword.strip() or not quality_content.strip():
        st.warning("Please enter both keyword and content.")

    else:
        keyword = quality_keyword.strip().lower()
        content = quality_content.lower()

        word_count = len(content.split())

        keyword_count = content.count(keyword)

        keyword_usage = (
            keyword_count / word_count * 100
            if word_count > 0 else 0
        )

        relevance = (
            min(100, keyword_count * 20)
        )

        readability = (
            100 if word_count >= 100
            else word_count
        )

        topic_coverage = min(
            100,
            len(set(content.split())) * 2
        )

        _score = (
            relevance + readability + topic_coverage
        ) / 3
        overall_score = _score

        st.session_state["dashboard_content_score"] = overall_score

        st.success("Content Evaluation Completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Word Count", word_count)
        col2.metric("Keyword Count", keyword_count)
        col3.metric("Keyword Usage", f"{keyword_usage:.2f}%")

        st.subheader("Content Quality Scores")

        st.metric("Content Relevance", f"{relevance:.0f}/100")
        st.metric("Readability", f"{readability:.0f}/100")
        st.metric("Topic Coverage", f"{topic_coverage:.0f}/100")

        st.subheader("Overall Content Score")

        st.progress(int(overall_score))
        st.write(f"SEO Content Score: {overall_score:.1f}/100")
        st.subheader("🛡️ Keyword Stuffing Prevention")

        if keyword_usage > 3:
            st.warning("High keyword usage detected! Avoid keyword stuffing.")
        elif keyword_usage > 0:
            st.success("Keyword usage is within an acceptable range.")

        if word_count < 100:
            st.warning("Content is too short. Add more useful information.")

        if keyword_count > 5:
            st.warning("Repeated keyword usage detected. Use natural variations.")

        st.info(
            "This rule-based checker helps identify excessive keyword usage "
            "and encourages natural, relevant content."
        )

        st.subheader("Recommendations")

        if keyword_count == 0:
            st.warning("Include your target keyword naturally.")

        if word_count < 100:
            st.warning("Add more useful and relevant content.")

        if topic_coverage < 50:
            st.warning("Improve topic coverage with relevant subtopics.")

        if overall_score >= 70:
            st.success("Good content quality!")
        else:
            st.info("Improve your content using the recommendations.")

        st.info(
            "Note: This is a basic rule-based content evaluation. "
            "Advanced semantic AI evaluation will be added later."
        )




# INTERNAL LINKING RECOMMENDATION ENGINE

st.divider()

st.header("🔗 Internal Linking Recommendation Engine")

st.write("Find relevant internal linking opportunities between website pages.")

import re
from urllib.parse import urlparse, unquote

page_data = st.text_area(
    "Enter Website Pages (one page per line)",
    placeholder="https://example.com/science\nhttps://example.com/technology",
    height=150
)

if st.button("Generate Internal Link Suggestions", type="primary"):

    if not page_data.strip():
        st.warning("Please enter at least two website pages.")

    else:
        pages = [
            page.strip()
            for page in page_data.split("\n")
            if page.strip()
        ]

        if len(pages) < 2:
            st.warning("Please enter at least two website pages.")

        else:

            stop_words = {
                "https", "http", "www", "com", "org",
                "the", "and", "for", "with", "from",
                "wiki", "page"
            }

            topic_groups = [
                {"science", "technology", "education"},
                {"education", "knowledge", "learning"},
                {"history", "culture", "world"},
                {"seo", "marketing", "website"}
            ]

            def get_page_topics(page):

                parsed = urlparse(page)

                if parsed.scheme and parsed.netloc:
                    text = unquote(parsed.path)
                else:
                    text = page

                words = re.findall(r"[a-zA-Z]+", text.lower())

                return {
                    word for word in words
                    if word not in stop_words and len(word) > 2
                }

            st.success("Internal Link Suggestions Generated!")

            st.subheader("Recommended Internal Links")

            recommendation_count = 0

            for i in range(len(pages)):
                for j in range(len(pages)):

                    if i != j:

                        source = pages[i]
                        target = pages[j]

                        source_topics = get_page_topics(source)
                        target_topics = get_page_topics(target)

                        common_topics = source_topics.intersection(
                            target_topics
                        )

                        related = any(
                            source_topics.intersection(group)
                            and target_topics.intersection(group)
                            for group in topic_groups
                        )

                        if common_topics or related:

                            recommendation_count += 1

                            if common_topics:
                                anchor = " ".join(sorted(common_topics))
                                reason = "Both pages share related topic keywords."
                            else:
                                anchor = " ".join(
                                    sorted(target_topics)
                                )
                                reason = "Both pages belong to a related topic group."

                            st.markdown(
                                f"**Recommendation {recommendation_count}**"
                            )

                            st.write("Source Page:", source)
                            st.write("Target Page:", target)
                            st.write("Suggested Anchor Text:", anchor)
                            st.caption("Reason: " + reason)

                            st.divider()

            if recommendation_count == 0:
                st.warning(
                    "No relevant internal link opportunities found. "
                    "Try entering pages with related topics."
                )

            else:
                st.success(
                    f"{recommendation_count} internal link recommendations generated."
                )

            st.info(
                "This is a rule-based topic matching system. "
                "Advanced semantic embedding analysis can be added later."
            )


# PRIORITY-BASED SEO AUDIT SCORING ENGINE

st.divider()

st.header("🚦 Priority-Based SEO Audit Scoring Engine")

st.write("Identify and prioritize SEO issues based on their importance.")

issue_input = st.text_area(
    "Enter SEO Issues (one issue per line)",
    placeholder="Missing title\nMissing meta description\nBroken links\nMissing image ALT text\nDuplicate title",
    height=150
)

if st.button("Prioritize SEO Issues", type="primary"):

    if not issue_input.strip():
        st.warning("Please enter at least one SEO issue.")

    else:
        issues = [
            issue.strip()
            for issue in issue_input.split("\n")
            if issue.strip()
        ]

        critical_keywords = ["broken links", "crawlability", "server error"]
        high_keywords = ["missing title", "duplicate title", "missing h1"]
        medium_keywords = ["meta description", "image alt", "missing alt"]

        critical = []
        high = []
        medium = []
        low = []

        for issue in issues:

            issue_lower = issue.lower()

            if any(word in issue_lower for word in critical_keywords):
                critical.append(issue)

            elif any(word in issue_lower for word in high_keywords):
                high.append(issue)

            elif any(word in issue_lower for word in medium_keywords):
                medium.append(issue)

            else:
                low.append(issue)

        total_issues = len(issues)

        priority_points = (
            len(critical) * 4
            + len(high) * 3
            + len(medium) * 2
            + len(low)
        )

        maximum_points = total_issues * 4

        audit_score = (
            100 - (priority_points / maximum_points * 100)
            if maximum_points > 0 else 100
        )
        st.session_state["dashboard_seo_score"] = audit_score
        st.session_state["dashboard_total_issues"] = total_issues

        st.success("SEO Issue Prioritization Completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Issues", total_issues)
        col2.metric("Critical Issues", len(critical))
        col3.metric("SEO Audit Score", f"{audit_score:.1f}/100")

        st.subheader("Priority-Based Recommendations")

        st.write("🔴 Critical Priority")
        for issue in critical:
            st.error(issue)

        st.write("🟠 High Priority")
        for issue in high:
            st.warning(issue)

        st.write("🟡 Medium Priority")
        for issue in medium:
            st.info(issue)

        st.write("🟢 Low Priority")
        for issue in low:
            st.write("•", issue)

        st.info(
            "Note: This is a basic rule-based priority scoring system. "
            "Advanced business-impact scoring will be added later."
        )



# MAIN SEO DASHBOARD

st.title("📊 Main SEO Dashboard")
st.write("AI-Powered SEO Intelligence and Content Optimization Engine")

st.subheader("SEO Performance Overview")

total_pages = st.session_state.get("dashboard_total_pages", 0)
seo_score = st.session_state.get("dashboard_seo_score", 0)
total_issues = st.session_state.get("dashboard_total_issues", 0)
keyword_opportunities = st.session_state.get("dashboard_keyword_opportunities", 0)
content_score = st.session_state.get("dashboard_content_score", 0)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Pages Crawled", total_pages)

with col2:
    st.metric("SEO Audit Score", f"{seo_score}/100")

with col3:
    st.metric("Total SEO Issues", total_issues)

col4, col5 = st.columns(2)

with col4:
    st.metric("Keyword Opportunities", keyword_opportunities)

with col5:
    st.metric("Content Quality Score", f"{content_score}/100")

st.subheader("SEO Audit Performance")

st.progress(min(max(float(seo_score) / 100, 0.0), 1.0))
st.write(f"SEO Score: {seo_score}%")

st.progress(min(max(float(content_score) / 100, 0.0), 1.0))
st.write(f"Content Quality: {content_score}%")

st.success("Main SEO Dashboard Loaded Successfully!")


# SAMPLE SEO AUDIT REPORT

st.title("📄 Sample SEO Audit Report")

st.write("Generate a sample technical SEO audit report.")

website_url = st.text_input(
    "Enter Website URL",
    value="https://example.com"
)

st.subheader("SEO Audit Summary")

report_score = st.number_input(
    "SEO Audit Score",
    min_value=0,
    max_value=100,
    value=30,
    key="report_score_input"
)

report_pages = st.number_input(
    "Total Pages Crawled",
    min_value=0,
    value=10,
    key="report_pages_input"
)

report_issues = st.number_input(
    "Total SEO Issues",
    min_value=0,
    value=5,
    key="report_issues_input"
)

st.subheader("Issue Priority Details")

critical = st.number_input("Critical Issues", min_value=0, value=1)
high = st.number_input("High Priority Issues", min_value=0, value=2)
medium = st.number_input("Medium Priority Issues", min_value=0, value=2)
low = st.number_input("Low Priority Issues", min_value=0, value=0)

st.subheader("SEO Recommendations")

recommendations = [
    "Fix broken links on the website.",
    "Add missing page titles.",
    "Write unique meta descriptions.",
    "Add ALT text to images.",
    "Avoid duplicate page titles.",
    "Improve website content quality."
]

for item in recommendations:
    st.write("✅", item)

if st.button("Generate SEO Audit Report"):
    report = f"""
SAMPLE SEO AUDIT REPORT
======================

Website URL: {website_url}

SEO AUDIT SUMMARY
-----------------
SEO Audit Score: {report_score}/100
Total Pages Crawled: {report_pages}
Total SEO Issues: {report_issues}

ISSUE PRIORITY DETAILS
----------------------
Critical Issues: {critical}
High Priority Issues: {high}
Medium Priority Issues: {medium}
Low Priority Issues: {low}

SEO RECOMMENDATIONS
-------------------
"""

    for item in recommendations:
        report += "- " + item + "\n"

    st.success("SEO Audit Report Generated Successfully!")

    st.text_area(
        "Generated SEO Audit Report",
        report,
        height=350
    )

    st.download_button(
        label="Download SEO Audit Report",
        data=report,
        file_name="SEO_Audit_Report.txt",
        mime="text/plain"
    )
if st.button("Generate PDF Report"):

    pdf_buffer = BytesIO()

    pdf = canvas.Canvas(pdf_buffer, pagesize=A4)

    y = 800

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y, "SAMPLE SEO AUDIT REPORT")

    y -= 40

    pdf.setFont("Helvetica", 11)

    lines = [
        f"Website URL: {website_url}",
        f"SEO Audit Score: {report_score}/100",
        f"Total Pages Crawled: {report_pages}",
        f"Total SEO Issues: {report_issues}",
        "",
        "ISSUE PRIORITY DETAILS",
        f"Critical Issues: {critical}",
        f"High Priority Issues: {high}",
        f"Medium Priority Issues: {medium}",
        f"Low Priority Issues: {low}",
        "",
        "SEO RECOMMENDATIONS"
    ]

    lines.extend(["- " + item for item in recommendations])

    for line in lines:
        pdf.drawString(50, y, line)
        y -= 25

    pdf.save()

    pdf_buffer.seek(0)

    st.download_button(
        label="Download PDF Report",
        data=pdf_buffer.getvalue(),
        file_name="SEO_Audit_Report.pdf",
        mime="application/pdf",
        key="download_pdf_report"
    )

   

# ADVANCED COMPETITOR WEBSITE ANALYSIS

st.divider()

st.header("🚀 Advanced Competitor Website Analysis")

st.write("Compare two websites and identify missing keyword opportunities.")

target_url = st.text_input(
    "Enter Target Website URL",
    placeholder="https://example.com"
)

competitor_url = st.text_input(
    "Enter Competitor Website URL",
    placeholder="https://competitor.com"
)

if st.button("Analyze Competitor Websites", type="primary"):

    if not target_url or not competitor_url:
        st.warning("Please enter both website URLs.")

    else:
        import re

        try:
            with st.spinner("Analyzing both websites..."):

                target_response = requests.get(
                    target_url.strip(),
                    headers={"User-Agent": "Mozilla/5.0"},
                    timeout=15
                )

                competitor_response = requests.get(
                    competitor_url.strip(),
                    headers={"User-Agent": "Mozilla/5.0"},
                    timeout=15
                )

                target_response.raise_for_status()
                competitor_response.raise_for_status()

                target_soup = BeautifulSoup(
                    target_response.text, "html.parser"
                )

                competitor_soup = BeautifulSoup(
                    competitor_response.text, "html.parser"
                )

                target_text = target_soup.get_text(
                    " ", strip=True
                ).lower()

                competitor_text = competitor_soup.get_text(
                    " ", strip=True
                ).lower()

                stop_words = {
                    "the", "and", "for", "with", "this", "that",
                    "from", "are", "was", "were", "you", "your",
                    "our", "has", "have", "not", "but", "all",
                    "www", "com", "org", "http", "https",
                    "across", "after", "also", "already",
                    "again", "been", "before", "being",
                    "between", "both", "can", "could",
                    "did", "does", "each", "every", "get",
                    "had", "here", "how", "into", "its",
                    "just", "many", "more", "most", "much",
                    "new", "now", "only", "other", "over",
                    "same", "some", "such", "than", "then",
                    "there", "these", "they", "those", "through",
                    "very", "what", "when", "where", "which",
                    "while", "who", "will", "would"
                }

                target_keywords = {
                    word for word in re.findall(
                        r"\b[a-z]{4,}\b", target_text
                    )
                    if word not in stop_words
                }

                competitor_keywords = {
                    word for word in re.findall(
                        r"\b[a-z]{4,}\b", competitor_text
                    )
                    if word not in stop_words
                }

                analysis_mode = "Live Website Analysis"

        except requests.RequestException:
            st.warning(
                "Live website access is unavailable. "
                "Using sample competitor data for demonstration."
            )

            target_keywords = {
                "online encyclopedia",
                "knowledge sharing",
                "educational resources",
                "digital information"
            }

            competitor_keywords = {
                "online encyclopedia",
                "knowledge sharing",
                "educational resources",
                "history articles",
                "science reference",
                "world history",
                "research resources",
                "digital library",
                "academic information"
            }

            analysis_mode = "Sample Demo Analysis"

        keyword_gaps = competitor_keywords - target_keywords

        st.success("Competitor Website Analysis Completed!")

        st.caption(f"Analysis Mode: {analysis_mode}")

        col1, col2, col3 = st.columns(3)

        col1.metric("Target Website Keywords", len(target_keywords))
        col2.metric("Competitor Keywords", len(competitor_keywords))
        col3.metric("Keyword Opportunities", len(keyword_gaps))

        st.subheader("🔎 Missing Keyword Opportunities")

        for keyword in sorted(keyword_gaps):
            st.write("🔎", keyword)

        st.divider()

        st.subheader("🎯 Search Intent-Based Keyword Gap Analysis")

        intent_groups = {
            "Informational": [],
            "Navigational": [],
            "Commercial": [],
            "Transactional": []
        }

        for keyword in keyword_gaps:
            word = keyword.lower()

            if any(x in word for x in [
                "buy", "price", "purchase", "order", "download"
            ]):
                intent_groups["Transactional"].append(keyword)

            elif any(x in word for x in [
                "best", "top", "review", "compare", "alternative"
            ]):
                intent_groups["Commercial"].append(keyword)

            elif any(x in word for x in [
                "login", "official", "homepage"
            ]):
                intent_groups["Navigational"].append(keyword)

            else:
                intent_groups["Informational"].append(keyword)

        for intent, keywords in intent_groups.items():
            st.write(f"**{intent}: {len(keywords)} keywords**")

            with st.expander(f"View {intent} Keywords"):
                for keyword in sorted(keywords):
                    st.write("🔎", keyword)

        st.divider()

        st.subheader("📝 Recommended New Pages")

        if keyword_gaps:
            for keyword in sorted(keyword_gaps)[:10]:

                page_title = f"Complete Guide to {keyword.title()}"

                st.markdown(f"### {page_title}")

                st.write(f"**Primary Keyword:** {keyword}")

                st.write(
                    f"**Why this page matters:** "
                    f"This topic appears in competitor content "
                    f"but was not identified in the target website. "
                    f"It may be a content opportunity."
                )

                st.write("**Suggested Content Outline:**")
                st.write(f"- Introduction to {keyword}")
                st.write("- Important concepts and features")
                st.write("- Benefits and applications")
                st.write("- Related topics and examples")
                st.write("- Conclusion")

                st.divider()

        else:
            st.info("No new page opportunities identified.")

        st.subheader("💡 Content Recommendations")

        recommendations = [
            "Create useful content targeting missing keyword topics.",
            "Organize content based on search intent.",
            "Use relevant headings and natural keyword placement.",
            "Avoid duplicate topics and repetitive content.",
            "Add relevant internal links to related pages.",
            "Review content quality and readability before publishing."
        ]

        for i, recommendation in enumerate(recommendations, 1):
            st.write(f"{i}. {recommendation}")
