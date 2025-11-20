"""Main entry module"""

import os, uvicorn, pytest, sys
from app.setup import create_app

sys.path.append(os.path.dirname(__file__))

app = create_app()


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)


def dev():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


def test():
    pytest.main(
        [
            "-s",
            "-vv",
        ]
    )


def test_cov():
    pytest.main(["-vv", "-s", "--cov=." "--cov-report=xml:coverage.xml"])
