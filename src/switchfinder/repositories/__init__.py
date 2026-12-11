"""Repository layer: the only code that talks to the database.

Repositories take a Session, run queries, and return models or plain data. They never commit:
the service (or request) that owns the unit of work decides when to commit.
"""

from switchfinder.repositories.listings import ListingRepository
from switchfinder.repositories.switches import SwitchRepository

__all__ = ["ListingRepository", "SwitchRepository"]
