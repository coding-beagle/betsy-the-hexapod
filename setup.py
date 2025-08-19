from setuptools import setup

setup(
    name="Betsy",
    version="0.1",
    description="Control code for a hexapod robot, including IK solving and servo control.",
    author="coding-beagle",
    author_email="nicholasp.teague@gmail.com",
    packages=["Betsy"],
    install_requires=[
        "Click",
        "matplotlib",
        "scipy",
    ],
    extras_require={
        "dev": ["pytest", "pytest-cov", "wheel"],
        "test": ["pytest", "pytest-cov"],
    },
    entry_points="""
        [console_scripts]
        module=module.__main__:cli
    """,
)
