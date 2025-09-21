from setuptools import setup

setup(
    name='WitProject',
    version='0.1',
    py_modules=['CLI', 'repository','commit','files'],
    install_requires=[
        'click',
    ],
    entry_points={
        'console_scripts': [
            'wit = CLI:CLI',
        ],
    },
)
