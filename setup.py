
from setuptools import find_packages,setup
from typing import List

def get_requirements(file_path:str)->List[str]:
    requirements=[]
    with open (file_path) as f:
        requirements=f.readlines()
        requirements=[r.replace("/n","") for r in requirements ]
        if('-e .' in requirements):
            requirements.remove('-e .')

    return requirements

setup(
    name="1st_endToend_ML_proj",
    version='0.0.1',
    author="Rohan",
    author_email="rohanharpude782@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)