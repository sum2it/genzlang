"""
Setup script for Gen Z Lang
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="genzlang",
    version="0.1.0",
    author="Gen Z Lang Contributors",
    description="A programming language using Gen Z slang",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/genzlang",
    packages=find_packages(),
    scripts=['genz'],
    python_requires='>=3.7',
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
