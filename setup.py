from setuptools import  find_packages, setup
from typing import List

def get_reqirments(file_path: str) -> List[str]:
    with open(file_path) as f:
        req = f.readlines()
        req = [i.replace('\n','') for i in req]

        if '-e.' in req:
            req.remove('-e.')

        return req

setup(
    name='project_1',
    version='0.1.0',
    author='Ravi',
    author_email='ravishanakr@gmail.com',
    packages=find_packages(),
    install_requires= get_reqirments('requirments.txt')
)