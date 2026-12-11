"""Stores whose Shopify /products.json feed passed the Phase 0 check (Dec 2026)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Store:
    slug: str
    name: str
    base_url: str
    currency: str = "CAD"


STORES: tuple[Store, ...] = (
    Store("deskhero", "DeskHero", "https://deskhero.ca"),
    Store("beaverkeys", "BeaverKeys", "https://beaverkeys.ca"),
    Store("torontokeyboardman", "Toronto Keyboardman", "https://torontokeyboardman.ca"),
    Store("rndkbd", "RNDKBD", "https://rndkbd.com"),
    Store("shockport", "Shockport", "https://shockport.com"),
    Store("minokeys", "Mino Keys", "https://minokeys.com"),
    Store("keyspresso", "Keyspresso", "https://keyspresso.ca"),
    Store("clicketysplit", "Clickety Split", "https://clicketysplit.ca"),
    Store("keychron-ca", "Keychron Canada", "https://keychron.ca"),
)
