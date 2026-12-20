"""Explicitly selected text operations for the reference workflow."""

from hidden_moves.adapters.function_sequence import CapabilityResolver

from .integration import build_catalog

RESOLVER_VERSION = "wispsy-text-v1"
resolver = CapabilityResolver(build_catalog(), version=RESOLVER_VERSION)
