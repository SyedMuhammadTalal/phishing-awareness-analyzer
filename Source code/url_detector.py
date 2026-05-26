import re


def extract_urls(text):
    """
    Extracts clean URLs from message text.
    Removes trailing noise and fixes malformed captures.
    """

    pattern = r'https?://[^\s<>"\]\)]+'
    raw_urls = re.findall(pattern, text)

    clean_urls = []
    for url in raw_urls:
        url = url.strip()
        url = url.rstrip(".,;:!?)\"]}")

        if len(url) < 8:
            continue

        if "." not in url:
            continue

        clean_urls.append(url)

    return clean_urls


def url_score(urls):
    return len(urls) * 25