# Migrations

Plain SQL migrations run by [dbmate](https://github.com/amacneil/dbmate). Empty on purpose:
the schema is Sanuj's to design.

```sh
docker compose run --rm dbmate new create_switches    # makes migrations/<timestamp>_create_switches.sql
docker compose run --rm migrate                        # applies pending migrations
docker compose run --rm dbmate rollback               # undoes the last one
```

Each file has a `-- migrate:up` and a `-- migrate:down` section.

Things the schema will need to cover (from Phase 0), for you to decide how:
- stores
- canonical switches (the thing a user searches for)
- store listings, linked to a canonical switch once matched
- price/stock observations over time, in CAD, with pack size
- fetch runs (when, which store, how many products, errors)
