from setuptools import find_packages, setup

def get_reqs()->list[str]:
    req_list = list[str] = []
    return req_list

setup (
    name="brakes_project",
    version="0.0.1",
    author="Karan Sethi",
    email="dearkaransethi@gmail.com",
    packages=find_packages(),
    install_requires=get_reqs()
)
