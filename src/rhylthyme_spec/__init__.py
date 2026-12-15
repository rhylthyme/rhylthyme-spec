#!/usr/bin/env python3
"""
Rhylthyme Specifications Package

This package provides JSON schemas and specifications for Rhylthyme programs and environments.
"""

__version__ = "0.2.5-alpha"
__author__ = "Rhylthyme Team"
__description__ = "JSON schemas and specifications for Rhylthyme programs and environments"

import os
import re
from importlib import resources as _resources

# Get the path to the schemas directory
def get_schema_path(schema_name):
    """Get the full path to a schema file."""
    return str(_resources.files('rhylthyme_spec') / 'schemas' / schema_name)

# Program schema versions shipped in this package, oldest first.
PROGRAM_SCHEMA_VERSIONS = ("0.2.0-alpha", "0.3.0-alpha")

# Convenience functions for accessing schemas
def get_program_schema_path(version="0.2.0-alpha"):
    """Get the path to the program schema (default 0.2.0-alpha; see PROGRAM_SCHEMA_VERSIONS)."""
    return get_schema_path(f'program_schema_{version}.json')

# Where the program schemas are published. Each schema's "$id" is its URL
# here, and a program points at its schema with a top-level "$schema" key.
SCHEMA_BASE_URL = "https://www.rhylthyme.com/static/schema/"

_SCHEMA_REF = re.compile(r"program_schema_(\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)\.json(?:#.*)?$")


def get_program_schema_url(version=PROGRAM_SCHEMA_VERSIONS[-1]):
    """The published URL (and "$id") of a program schema; default the newest."""
    if version not in PROGRAM_SCHEMA_VERSIONS:
        raise ValueError(f"no program schema {version!r} (shipped: {', '.join(PROGRAM_SCHEMA_VERSIONS)})")
    return f"{SCHEMA_BASE_URL}program_schema_{version}.json"


def program_schema_version_for(program):
    """The shipped program schema version to check ``program`` (a parsed dict) against.

    1. A "$schema" naming a program schema file (any URL or path ending in
       ``program_schema_<version>.json``) picks that version. A version this
       package does not ship raises ValueError: a newer rhylthyme-spec may.
    2. Otherwise "schemaVersion": 0.3.x picks 0.3.0-alpha; anything else, or
       none, picks 0.2.0-alpha (the rule rhylthyme-examples and
       @rhylthyme/timeline use).
    """
    ref = program.get("$schema") if isinstance(program, dict) else None
    if isinstance(ref, str):
        m = _SCHEMA_REF.search(ref.strip())
        if m:
            version = m.group(1)
            if version not in PROGRAM_SCHEMA_VERSIONS:
                raise ValueError(
                    f"the program's $schema names program schema {version}, which rhylthyme-spec "
                    f"{__version__} does not ship (shipped: {', '.join(PROGRAM_SCHEMA_VERSIONS)}); "
                    "a newer rhylthyme-spec may"
                )
            return version
    declared = program.get("schemaVersion") if isinstance(program, dict) else None
    if re.match(r"0\.3(?![0-9])", str(declared or "")):
        return "0.3.0-alpha"
    return "0.2.0-alpha"


def get_program_schema_path_for(program):
    """Path to the shipped schema ``program_schema_version_for(program)`` picks."""
    return get_program_schema_path(program_schema_version_for(program))


def get_environment_schema_path():
    """Get the path to the environment schema."""
    return get_schema_path('environment_schema_0.1.0-alpha.json')

def get_runs_schema_path():
    """Get the path to the run record schema (execution history)."""
    return get_schema_path('runs_schema_0.1.0-alpha.json')

def get_video_suggestions_schema_path():
    """Get the path to the video suggestions schema (proposed step times in a video)."""
    return get_schema_path('video_suggestions_schema_0.1.0-alpha.json')

__all__ = ['get_schema_path', 'get_program_schema_path', 'get_program_schema_url', 'program_schema_version_for', 'get_program_schema_path_for', 'SCHEMA_BASE_URL', 'get_environment_schema_path', 'get_runs_schema_path', 'get_video_suggestions_schema_path', 'PROGRAM_SCHEMA_VERSIONS']