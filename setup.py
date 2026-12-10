"""
Grip
----

Render local readme files before sending off to GitHub / GitLab.


Grip is easy to set up
``````````````````````

::

    $ pip install grip
    $ cd myproject
    $ grip


Links
`````

* `Website <http://github.com/gnanet/glgrip>`_

"""

import os
from setuptools import setup, find_packages


def read(filename):
    with open(os.path.join(os.path.dirname(__file__), filename)) as f:
        return f.read()


setup(
    name='grip',
    version='4.6.3',
    description='Render local readme files before sending off to GitHub / GitLab.',
    long_description=__doc__,
    author='Gergely Nagy, Joe Esposito',
    author_email='gna@r-us.hu, joe@joeyespo.com',
    url='https://github.com/gnanet/glgrip',
    license='MIT',
    platforms='any',
    packages=find_packages(),
    package_data={'grip': ['static/*.*', 'static/octicons/*','static/github/*','static/gitlab/*', 'templates/*']},
    install_requires=read('requirements.txt').splitlines(),
    extras_require={'tests': read('requirements-test.txt').splitlines()},
    zip_safe=False,
    entry_points={'console_scripts': ['grip = grip:main']},
)
