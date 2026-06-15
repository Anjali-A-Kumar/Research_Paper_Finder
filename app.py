import streamlit as st
import pandas as pd

from scraper import search_papers
from utils import convert_to_csv


st.set_page_config(
    page_title="Research Paper Finder",
    page_icon="📚",
    layout="wide"
)

st.title(
    "📚 Research Paper Finder"
)

st.write(
    "Search and scrape research papers from arXiv"
)

query = st.text_input(
    "Enter Topic"
)

limit = st.slider(
    "Number of Papers",
    5,
    50,
    10
)

if st.button(
    "Search Papers"
):

    with st.spinner(
        "Searching..."
    ):

        papers = search_papers(
            query,
            limit
        )

    if papers:

        df = pd.DataFrame(
            papers
        )

        st.success(
            f"{len(df)} papers found"
        )

        sort_option = st.selectbox(
            "Sort by",
            [
                "Newest",
                "Oldest"
            ]
        )

        if sort_option == "Newest":

            df = df.sort_values(
                "Year",
                ascending=False
            )

        else:

            df = df.sort_values(
                "Year",
                ascending=True
            )

        st.dataframe(
            df,
            use_container_width=True
        )

        csv = convert_to_csv(
            papers
        )

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="papers.csv",
            mime="text/csv"
        )

        st.subheader(
            "Paper Details"
        )

        for paper in papers:

            with st.expander(
                paper["Title"]
            ):

                st.write(
                    f"**Authors:** {paper['Authors']}"
                )

                st.write(
                    f"**Year:** {paper['Year']}"
                )

                st.write(
                    f"**Research Area:** {paper['Research Area']}"
                )

                st.write(
                    paper["Abstract"]
                )

                if paper["Paper URL"]:

                    st.markdown(
                        f"[Open Paper]({paper['Paper URL']})"
                    )

                if paper["PDF Link"]:

                    st.link_button(
                    "📄 Download PDF",
                    paper["PDF Link"]
    )

    else:

        st.error(
            "No papers found"
        )