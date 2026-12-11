"""FastAPI dependency wiring: session -> repositories -> services.

Routes depend only on services. Tests override get_search_service (or any level below it) with
app.dependency_overrides.
"""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from switchfinder.db import get_session
from switchfinder.repositories.switches import SwitchRepository
from switchfinder.services.search import SwitchSearchService

DbSession = Annotated[Session, Depends(get_session)]


def get_switch_repository(session: DbSession) -> SwitchRepository:
    return SwitchRepository(session)


def get_search_service(
    switches: Annotated[SwitchRepository, Depends(get_switch_repository)],
) -> SwitchSearchService:
    return SwitchSearchService(switches)


SearchService = Annotated[SwitchSearchService, Depends(get_search_service)]
