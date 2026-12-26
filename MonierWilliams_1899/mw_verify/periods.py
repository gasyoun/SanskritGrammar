"""mw_verify.periods — the text classes of the DCS snapshot that the period probes use.

MW's 'Ved.' is read as the Vedic corpus proper (Saṃhitā, Brāhmaṇa, Āraṇyaka, Upaniṣad); its
'ep.' as the epics (Mahābhārata, Rāmāyaṇa, with the Harivaṃśa and the Bhāratamañjarī). The
Vedāṅga and Kalpa literature is a class of its own so that it is not silently counted as
either. The classes are assigned by the text's name in the snapshot's `text` table.
"""
from __future__ import annotations

import re

VEDA = re.compile(r"veda|saṃhitā|brāhmaṇa|āraṇyaka|upaniṣad|upaniṣat|khilāni|vidhāna|pariśiṣṭa|prāyaścittāni", re.I)
SUTRA = re.compile(r"śrautasūtra|gṛhyasūtra|dharmasūtra|kalpasūtra|Vaitānasūtra|Kauśikasūtra|Nirukta|Śikṣā|"
                   r"Prātiśākhya|Vedāṅga", re.I)
EPIC = re.compile(r"^Mahābhārata$|^Rāmāyaṇa$|Harivaṃśa|Bhāratamañjarī")
PURANA = re.compile(r"purāṇa|māhātmya", re.I)
CLASSES = ("veda", "sutra", "epic", "purāṇa", "classical")

# MW's period marker → the class the claim points at
CLAIMED = {"Ved": "veda", "Vedic": "veda", "ep": "epic", "Class": "classical",
           "in later language": ("epic", "purāṇa", "classical"), "later": ("epic", "purāṇa", "classical"),
           "in the Brāhmaṇas": "veda", "in the epics": "epic", "in the Purāṇas": "purāṇa"}


def period_of(name: str) -> str:
    for cls, rx in (("veda", VEDA), ("sutra", SUTRA), ("epic", EPIC), ("purāṇa", PURANA)):
        if rx.search(name):
            return cls
    return "classical"


def text_classes(con) -> dict:
    """{text name: class} for every text of the snapshot."""
    return {name: period_of(name) for (name,) in con.execute("select name from text")}
