import re


def clean_query(query):
    """
    Clean and normalize a user's search query.
    """

    if not isinstance(query, str):
        return ""

    return re.sub(r"\s+", " ", query).strip()


def validate_query(query):
    """
    Check whether a search query is valid.
    """

    cleaned = clean_query(query)

    if not cleaned:
        return False

    if len(cleaned) > 500:
        return False

    return True


def format_results_count(count):
    """
    Format the number of search results.
    """

    if count == 1:
        return "1 result found"

    return f"{count} results found"
