"""Configuration settings for the Streamlit app."""

from pathlib import Path
from typing import Final

import streamlit as st
from streamlit_cookies_controller import CookieController

IMAGES_DIR: Final[Path] = (
    Path(__file__).parent.parent.parent.parent / "assets" / "public" / "images"
)

FAST_API_BASE_URL: Final[str] = st.secrets.get("FAST_API_BASE_URL")

FAST_API_CONNECT_TIMEOUT: Final[int] = st.secrets.get("FAST_API_CONNECT_TIMEOUT", 10)

FAST_API_READ_TIMEOUT: Final[int] = st.secrets.get("FAST_API_READ_TIMEOUT", 30)

FEBRILOGIC_LOGO: Final[str] = IMAGES_DIR / "febrilogic-logo.svg"

PAGES_TOML: Final[Path] = Path(__file__).parent.parent / ".streamlit" / "pages.toml"


TEAM_MEMBER_IMAGES: Final[dict[str, tuple[str, str]]] = {
    "Professor Dr. Hassan Azzazy": (
        IMAGES_DIR / "hassan-azzazy-320.webp",
        "https://www.aucegypt.edu/fac/hassan-azzazy",
    ),
    "Yasmine Mohamed, MSc.": (
        IMAGES_DIR / "yasmine-mohamed-320.webp",
        "https://www.linkedin.com/in/yasmine-mohamed-97a986249/",
    ),
    "Hannah Rashwan, MSc.": (
        IMAGES_DIR / "hannah-rashwan-320.webp",
        "https://www.linkedin.com/in/hannah-hisham-/",
    ),
    "Muhammad Azzazy": (
        IMAGES_DIR / "muhammad-azzazy-320.webp",
        "https://www.linkedin.com/in/muhammad-azzazy/",
    ),
}

UN_SDGS: Final[dict[str, str]] = {
    "SDG 3": IMAGES_DIR / "sdg-3.png",
    "SDG 5": IMAGES_DIR / "sdg-5.png",
    "SDG 8": IMAGES_DIR / "sdg-8.png",
    "SDG 9": IMAGES_DIR / "sdg-9.png",
    "SDG 11": IMAGES_DIR / "sdg-11.png",
}


STREAMLIT_BASE_URL: Final[str] = st.secrets.get(
    "STREAMLIT_BASE_URL", "http://localhost:8501"
)

controller = CookieController()
