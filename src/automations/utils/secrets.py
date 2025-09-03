from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv


# Load local .env if present (no-op in CI unless provided)
load_dotenv(override=False)


def env_str(key: str, default: Optional[str] = None, required: bool = False) -> Optional[str]:
    val = os.getenv(key, default)
    if required and (val is None or val == ""):
        raise RuntimeError(f"Missing required environment variable: {key}")
    return val


@dataclass
class GmailConfig:
    api_key: Optional[str]


def get_gmail_config() -> GmailConfig:
    return GmailConfig(api_key=env_str("GMAIL_API_KEY"))


@dataclass
class JiraConfig:
    base_url: Optional[str]
    email: Optional[str]
    api_token: Optional[str]


def get_jira_config() -> JiraConfig:
    return JiraConfig(
        base_url=env_str("JIRA_BASE_URL"),
        email=env_str("JIRA_EMAIL"),
        api_token=env_str("JIRA_API_TOKEN"),
    )


@dataclass
class MongoConfig:
    uri: Optional[str]
    database: Optional[str]


def get_mongo_config() -> MongoConfig:
    return MongoConfig(
        uri=env_str("MONGO_URI"),
        database=env_str("MONGO_DB", "vino"),
    )
