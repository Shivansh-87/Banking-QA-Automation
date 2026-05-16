"""
conftest.py
Pytest configuration – adds project root to sys.path so all imports work
regardless of where pytest is invoked from.
"""
import sys
import os

# Ensure project root is on the path
sys.path.insert(0, os.path.dirname(__file__))
