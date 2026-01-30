"""
Vertex AI RAG-based Agent Package

This package provides a RAG (Retrieval Augmented Generation) agent
that can interact with Vertex AI document corpora.
"""

from .agent import root_agent, Agent

__all__ = ["root_agent", "Agent"]
