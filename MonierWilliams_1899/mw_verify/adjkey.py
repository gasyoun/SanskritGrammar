"""The article key of a sample row: <L>|<pc>|<line>|<m> — the address of the adjudication
file (H8712). One form for the records and _readings alike; a module of its own because
cli.py sits against the 20 KB token-size ceiling.
"""


def article_key(row: dict) -> str:
    """<L>|<pc>|<line>|<m> of a sample row — the adjudication file's record address."""
    return f"{row['L']}|{row['pc']}|{row['line']}|{row['m']}"
