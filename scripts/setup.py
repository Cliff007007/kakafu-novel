# Author: 卡卡夫的 AI 探险

from setuptools import setup, find_packages

setup(
    name="kakafu-novel",
    version="0.1.0",
    description="Kakafu Novel AI novel generator CLI",
    long_description=open("../README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    py_modules=["kakafu_novel_cli"],
    python_requires=">=3.9",
    install_requires=[
        "click>=8.0",
        "requests>=2.28",
    ],
    entry_points={
        "console_scripts": [
            "kakafu-novel=kakafu_novel_cli:main",
        ],
    },
)
