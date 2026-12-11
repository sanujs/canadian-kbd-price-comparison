"""Service layer: business logic. Services get repositories injected and never build queries.

- search.py     what the web app asks for (SwitchSearchService)
- ingest.py     one store's feed -> extract -> match -> normalize -> save (IngestService)
- extract.py, matching.py, normalize.py   pure functions the ingest service calls  <- TODO(sanuj)
"""
