import os
import sys
from pathlib import Path

# Application Metadata
APP_NAME = "Jetto"
APP_VERSION = "0.1.0"
ORGANIZATION_NAME = "Jetto"
ORGANIZATION_DOMAIN = "jetto.expiproject.com"
MAINTAINER = "iYapi"
MAINTAINER_WEB = "https://yapi.expiproject.com"

# Update Server Configuration
UPDATE_MANIFEST_URL = "https://github.com/ExpiProject/Jetto-Desktop/blob/development/version.json"

# Dynamic Path Resolution
def get_base_dir() -> Path:
    """Returns the base directory of the project/bundle."""
    if getattr(sys, "frozen", False):  # Bundled with PyInstaller
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent.parent


def get_user_data_dir() -> Path:
    """Returns a writable directory for user scripts and logs across OS platforms."""
    home = Path.home()
    if sys.platform.startswith("linux"):
        data_dir = home / ".local" / "share" / APP_NAME.lower()
    elif sys.platform == "darwin":
        data_dir = home / "Library" / "Application Support" / APP_NAME
    else:
        data_dir = Path(os.getenv("APPDATA", home)) / APP_NAME

    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


# Paths for Editable Logic & Bundled Assets
BASE_DIR = get_base_dir()
USER_DATA_DIR = get_user_data_dir()

SCRIPTS_DIR = USER_DATA_DIR / "scripts"
SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
ACTIVE_SCRIPT_PATH = SCRIPTS_DIR / "active_task.py"

ASSETS_DIR = BASE_DIR / "assets"
ICONS_DIR = ASSETS_DIR / "icons"
IMAGES_DIR = ASSETS_DIR / "images"
STYLES_DIR = ASSETS_DIR / "styles"

# Default Placeholder & Asset Paths
PLACEHOLDER_ICON = ICONS_DIR / "placeholder.svg"
PLACEHOLDER_IMAGE = IMAGES_DIR / "placeholder.jpg"
APP_ICON = ICONS_DIR / "jetto.png"


def get_asset_path(*paths: str | Path) -> Path:
    """Returns the absolute path to an asset located inside the assets/ directory."""
    return ASSETS_DIR.joinpath(*paths)


def get_icon_path(name: str) -> Path:
    """Returns the path to an icon inside assets/icons/."""
    return ICONS_DIR / name


def get_image_path(name: str) -> Path:
    """Returns the path to an image inside assets/images/."""
    return IMAGES_DIR / name