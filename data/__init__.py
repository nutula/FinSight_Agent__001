"""
Backend package initializer.

This file makes the 'backend' directory a Python package.
You can define package-wide variables, logging configs, 
and environment setups here.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Optional: configure app-level settings
APP_NAME = "Agentic RAG Orchestrator"
VERSION = "1.0.0"

# Optional: global logger setup
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s — %(levelname)s — %(name)s — %(message)s",
)

logger = logging.getLogger(APP_NAME)
logger.info(f"🚀 Initialized {APP_NAME} backend package v{VERSION}")
