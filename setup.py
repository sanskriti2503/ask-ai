from setuptools import setup

setup(
    name="ask-ai",
    version="0.1.0",
    py_modules=["cli", "memory"],
    install_requires=[
        "click",
        "requests",
        "python-dotenv",
    ],
    entry_points={
        "console_scripts": [
            "ask-ai=cli:main",
        ],
    },
)