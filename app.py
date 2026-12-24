import os

import streamlit as st
from dotenv import load_dotenv

from src.search_engine import SearchEngine
from src.utils import clean_query, validate_query, format_results_count


# Load environment variables
load_dotenv()


# Page configuration
st.set_page_config(
    page_title="SearchIQ | AI Search Engine",
    page_icon="🔎",
    layout="wide"
)


# Custom styling
st.markdown("""
<style>

.stApp {
    background-color: #0f172a;
    color: white;
}

.main-title {
    text-align: center;
    font-size: 52px;
    font-weight: bold;
    color: #60a5fa;
    margin-top: 40px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #94a3b8;
    margin-bottom: 35px;
}

.result-card {
    background-color: #1e293b;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #334155;
    margin-bottom: 15px;
}

.result-card h3 {
    color: #60a5fa;
}

.result-card p {
    color: #cbd5e1;
}

</style>
""", unsafe_allow_html=True)


# Application heading
st.markdown(
    '<div class="main-title">🔎 SearchIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover the web through intelligent semantic search.'
    '</div>',
    unsafe_allow_html=True
)


# Initialize search history
if "search_history" not in st.session_state:
    st.session_state.search_history = []


# Search form
with st.form("search_form"):

    query = st.text_input(
        "What are you looking for?",
        placeholder="Ask anything..."
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        domain = st.text_input(
            "Website filter (optional)",
            placeholder="example.com"
        )

    with col2:
        num_results = st.selectbox(
            "Number of results",
            [5, 8, 10],
            index=1
        )

    search_button = st.form_submit_button(
        "🔍 Search the Web",
        use_container_width=True
    )


# Search functionality
if search_button:

    query = clean_query(query)

    if not validate_query(query):

        st.warning("Please enter a valid search query (up to 500 characters).")

    else:

        try:

            api_key = os.getenv("EXA_API_KEY")

            if not api_key:
                st.error(
                    "Exa API key is missing. Configure EXA_API_KEY."
                )
                st.stop()

            with st.spinner("Searching the web with Exa..."):

                search_engine = SearchEngine()

                results = search_engine.search(
                    query=query,
                    num_results=num_results,
                    domain=domain.strip() or None
                )

            st.session_state.search_history.insert(0, query)

            st.session_state.search_history = (
                st.session_state.search_history[:10]
            )

            st.divider()

            st.subheader(f"Results for: {query}")

            st.caption(format_results_count(len(results)))

            if not results:

                st.info("No results found. Try another search.")

            for index, result in enumerate(results, start=1):

                title = result.get("title") or "Untitled"
                url = result.get("url", "")
                highlights = result.get("highlights", [])

                st.markdown(
                    f"### {index}. {title}"
                )

                if url:
                    st.caption(url)

                if highlights:

                    for highlight in highlights:
                        st.write(highlight)

                else:
                    st.write("No preview available.")

                if url:
                    st.markdown(
                        f"[Visit original source]({url})"
                    )

                st.divider()

        except Exception as error:

            st.error(f"Search failed: {error}")


# Sidebar
with st.sidebar:

    st.title("SearchIQ")

    st.write("AI-powered web discovery.")

    st.divider()

    st.subheader("Recent Searches")

    if st.session_state.search_history:

        for previous_query in st.session_state.search_history:
            st.write(f"🔎 {previous_query}")

    else:

        st.caption("Your searches will appear here.")

    st.divider()

    st.caption("Powered by Exa API")


# Footer
st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:30px;">
        SearchIQ | Intelligent Search for the Modern Web
    </div>
    """,
    unsafe_allow_html=True
)
