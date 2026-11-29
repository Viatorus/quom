# flake8: noqa Q003
from . import tokenizer
from .quom import Quom
from .quom_error import QuomError

from importlib.metadata import PackageNotFoundError, version

try:
    # Change here if project is renamed and does not equal the package name
    dist_name = 'quom'
    __version__ = version(dist_name)
except PackageNotFoundError:
    __version__ = 'unknown'  # pragma: no cover
finally:
    del version, PackageNotFoundError
