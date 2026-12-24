# Course files: APIs and services with Python

Set up, once:

```bash
git clone https://github.com/pherwerz-lms/apis-course-starter.git ~/apis-course
cd ~/apis-course
uv sync
```

There is one folder for each practice. The number is the module, and the quiz of the practice tells you what to do in it. Each folder begins with the finished state of the practice before.

- `fresh-db.sh` starts PostgreSQL in the container `api-db` (from module 5 on) and gives you an empty database `shop`.
- `token.sh` logs in and prints the token (from module 6 on).
- `proof.sh` and `handin.py` are for the project at the end. Copy them into your own repository.
- `try/` is the place for the samples of the lessons. Make it yourself; Git ignores it.

`uv sync` writes `uv.lock` on your computer. The versions are exact, and `exclude-newer` in `pyproject.toml` fixes the packages behind them, so everybody gets the same.

All names, phone numbers and passwords in these files are invented.

At the end of the course, this removes what it made in Docker:

```bash
docker rm -f api-db
docker volume rm api-data
```

## Licence

The code and the invented data in this repository are under the MIT licence: see `LICENSE`. You may copy, change and publish them, as long as the notice stays.
