"""
formulator
==========

PHOTON platform
---------------

tools for creating Textual forms

"""

__author__ = "phiarchitect"
__maintainer__ = "PHOTON platform"
__email__ = "github@phiarchitect.com"
__version__ = "0.0.4"
__licence__ = "MIT"

try:
    from .formulator import *
    from .formulator_modal import *
except ImportError:
    pass
