from setuptools import setup

setup(
    name="prompt-tracker",
    version="1.0",
    py_modules=["prompt_tracker"],
    install_requires=[
        "typer"
    ],
    entry_points={
        "console_scripts": [
            "ptrack=prompt_tracker:main"
        ]
    },
)