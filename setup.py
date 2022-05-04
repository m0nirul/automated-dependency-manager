from setuptools import setup, find_packages

setup(
	name='automated-dependency-manager',
	version='0.1.0',
	packages=find_packages(),
	entry_points={
		'console_scripts': [
			'automated-dependency-manager=main:main',
		],
	},
	install_requires=[
		'click',
	],
	author='Your Name',
	author_email='your.email@example.com',
	description='A CLI tool to automate dependency management across multiple projects',
	url='https://github.com/yourusername/automated-dependency-manager',
	classifiers=[
		'Programming Language :: Python :: 3',
		'License :: OSI Approved :: MIT License',
		'Operating System :: OS Independent',
	],
)
