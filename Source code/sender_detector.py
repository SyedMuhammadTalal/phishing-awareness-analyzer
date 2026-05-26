from utils import load_file_lines


def detect_sender(email):

    trusted = load_file_lines("data/trusted_domains.txt")

    try:
        domain = email.split("@")[1].lower()
    except:
        return {"status": "INVALID"}

    if domain in trusted:
        return {"status": "SAFE", "domain": domain}

    flags = []

    if "-" in domain:
        flags.append("hyphen domain")

    if "secure" in domain or "login" in domain:
        flags.append("suspicious keyword")

    if flags:
        return {"status": "SUSPICIOUS", "flags": flags}

    return {"status": "UNKNOWN", "domain": domain}