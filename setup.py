from setuptools import setup, find_packages

setup(
    name='git-agent-memory',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'GitPython>=3.1.40',
    ],
    author='AutoScout',
    description='Persistent, versioned memory for AI agents using Git.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/your-org/git-agent-memory', # Replace with your actual repo URL
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Version Control',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
    ],
    python_requires='>=3.8',
)
