import requests
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup


def search_papers(query, max_results=10):

    url = (
        f"http://export.arxiv.org/api/query?"
        f"search_query=all:{query}"
        f"&start=0"
        f"&max_results={max_results}"
    )

    response = requests.get(url)

    root = ET.fromstring(response.content)

    namespace = {
        "atom": "http://www.w3.org/2005/Atom"
    }

    papers = []

    for entry in root.findall("atom:entry", namespace):

        title = entry.find(
            "atom:title",
            namespace
        ).text.strip()

        authors = []

        for author in entry.findall(
            "atom:author",
            namespace
        ):
            authors.append(
                author.find(
                    "atom:name",
                    namespace
                ).text
            )

        published = entry.find(
            "atom:published",
            namespace
        ).text[:4]

        summary = entry.find(
            "atom:summary",
            namespace
        ).text.strip()

        pdf_link = ""

        paper_url = ""

        for link in entry.findall(
            "atom:link",
            namespace
        ):

            if link.attrib.get(
                "title"
            ) == "pdf":

                pdf_link = link.attrib["href"]

            if link.attrib.get(
                "rel"
            ) == "alternate":

                paper_url = link.attrib["href"]

        research_area = scrape_category(
            paper_url
        )

        papers.append(
            {
                "Title": title,
                "Authors": ", ".join(authors),
                "Year": published,
                "Research Area": research_area,
                "Abstract": summary,
                "Paper URL": paper_url,
                "PDF Link": pdf_link
            }
        )

    return papers


def scrape_category(url):

    try:

        page = requests.get(url)

        soup = BeautifulSoup(
            page.text,
            "lxml"
        )

        category = soup.find(
            "span",
            class_="primary-subject"
        )

        if category:

            return category.text

    except:

        pass

    return "Unknown"