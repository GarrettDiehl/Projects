# Social Media API

A Flask and SQLite backend with account authentication, post creation and viewing, following, likes, search and deletion endpoints.

## Status
Academic/practice source snapshot. Not tested or represented as production-ready. Some supplied data or helper modules may be course-provided.

## Run locally
From this directory, using Python 3:

Install Flask with `python -m pip install flask`.

Generate a local signing key: `python -c "import secrets; print(secrets.token_hex(32))" > key.txt`. Never commit this file.

```sh
python -m flask --app app run
```
