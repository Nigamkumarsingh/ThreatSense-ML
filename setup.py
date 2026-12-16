### purpose of this setup.py file is to tell python how to package, install and distribute the project

from setuptools import find_packages, setup
from typing import List


def get_requirements()->List[str]:
    """_summary_
    This function will return the list of requirements
    Returns:
        List[str]: _description_
    """
    requirement_lst:list[str] = []
    try:
        with open('requirements.txt', 'r') as file:
            #read lines from the file
            lines = file.readlines()
            ## process each line
            for line in lines:
                requirement=line.strip()
                ## ignore the empty lines and -e .
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("requirements.txt file not found")
    return requirement_lst


setup(
    name="ThreatSense",
    version="0.0.1",
    author="Nigam Kumar Singh",
    author_email="nigamkumarsingh73@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
    
)