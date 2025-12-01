"""Main entry module"""

import uvicorn, pytest

from app.setup import create_app

from app.db import DatabaseConnector

app = create_app()


def main():
    DatabaseConnector.initialize("prod")
    uvicorn.run(app, host="0.0.0.0", port=8000)


def dev():
    DatabaseConnector.initialize("dev")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


def test():
    pytest.main(
        [
            "-s",
            "-vv",
        ]
    )


def test_cov():
    pytest.main(["-vv", "-s", "--cov=." "--cov-report=xml:coverage.xml"])
