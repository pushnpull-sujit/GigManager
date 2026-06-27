"""GigManager package alias for GigLedger

This module creates a package alias `GigManager` that points to the
existing `GigLedger` package so code can import either name.
"""
import importlib

_pkg = importlib.import_module('GigLedger')
__path__ = getattr(_pkg, '__path__', [])

for _name in dir(_pkg):
    if not _name.startswith('_'):
        globals()[_name] = getattr(_pkg, _name)
