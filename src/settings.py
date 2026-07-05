from pathlib import Path
import json
import logging
from logging.config import dictConfig
from constants import LOG_CONFIG, DEFAULT_CONFIG_FILE
from dataclasses import dataclass, field, asdict
from typing import List
import yaml
import sys
from dacite import from_dict
from WS2812B import init_ws2812b
import os

logger = logging.getLogger(__name__)


#
# YAML - config file
#

@dataclass
class HttpConfig:
    enabled: bool = False
    port: int = 0
    host: str = None
    username: str = None
    password: str = None
    debug: bool = False

@dataclass
class PingConfig:
    internet_hosts: List[str] = field(default_factory=list)
    lan_hosts: List[str] = field(default_factory=list)
    timeout: int = 0
    interval: int = 0
    csv_file: str = None
    csv_timezone: str = "UTC"

@dataclass
class BuzzerConfig:
    enabled: bool = False

@dataclass
class BlinkConfig:
    enabled: bool = False
    every: int = 0
    off_interval: float = 0


@dataclass
class EyesConfig:
    brightness: float = 0
    wait_time: float = 0
    recovery_time: int = 0
    blink: BlinkConfig = field(default_factory=BlinkConfig)


@dataclass
class Config:
    http: HttpConfig
    ping: PingConfig
    buzzer: BuzzerConfig
    eyes: EyesConfig

config: Config = None
log_config = None


def setup_logging():
    global log_config
    logging_config_path = Path(LOG_CONFIG)
    if not logging_config_path.is_file():
        raise FileNotFoundError(f"Logging config file not found (missing file?): {LOG_CONFIG}")

    with open(logging_config_path, "r", encoding="utf-8") as f:
        log_config = json.load(f)
        dictConfig(log_config)

def get_config_file_path():
    config_file = Path(os.environ.get("CHECKINATOR_CONFIG_FILE", DEFAULT_CONFIG_FILE))
    logger.info("Using config_file=%s", config_file)

    return config_file


def load_config():
    global config
    config_file = get_config_file_path()

    if not config_file.exists():
        sys.exit(f"no such config file: {config_file}")

    with open(config_file, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
        config = from_dict(data_class=Config, data=data)


def setup():
    """load config and state"""
    load_config()
    setup_logging()
    
    # inject config here to prevent loop
    init_ws2812b(config)

    
    #load_state()

def get_config():
    return config
