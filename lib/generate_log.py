#!/usr/bin/env python3

from datetime import datetime


def generate_log(entries):
    if not isinstance(entries, list):
        raise ValueError("Log entries must be provided as a list.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as log_file:
        if entries:
            log_file.write("\n".join(entries) + "\n")

    return filename