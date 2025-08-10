#!/usr/bin/env python3
"""
Run script for AI Research Agent
"""
import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from main import main
import asyncio

if __name__ == "__main__":
    asyncio.run(main())
