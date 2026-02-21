"""Pytest configuration and path setup."""
import sys
import os

parent_dir = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.abspath(parent_dir))
