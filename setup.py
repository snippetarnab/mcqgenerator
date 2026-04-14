from setuptools import setup, find_packages

setup(
    name="mcq-generator",
    version="0.1",
    description="A tool to generate multiple-choice questions from text.",
    author="itsarnab",
    author_email="arnabvivo2020@gmail.com",
    install_requires=["openai", "python-dotenv", "streamlit", "pyPDF2", "langchain"],
    packages=find_packages(),
)