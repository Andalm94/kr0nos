from setuptools import setup, find_packages

setup(
    name="kr0nos",
    version="0.1.0",
    packages=find_packages(include=["kr0nos", "kr0nos.*"]),
    python_requires=">=3.10",
)
