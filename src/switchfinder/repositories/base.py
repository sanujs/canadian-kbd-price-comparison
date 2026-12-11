from sqlalchemy.orm import Session


class Repository:
    """Holds the session. Subclasses add the queries for one aggregate (switches, listings...)."""

    def __init__(self, session: Session) -> None:
        self.session = session
