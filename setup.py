from setuptools import setup, find_packages

setup(
    name="odgs_minami",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "torch",
        "numpy",
        "opencv-python",
        "pycolmap",
    ],
)
