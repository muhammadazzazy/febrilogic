"""Shows the home page."""

import streamlit as st
from config import FEBRILOGIC_LOGO, STREAMLIT_BASE_URL, TEAM_MEMBER_IMAGES, UN_SDGS

st.set_page_config(
    page_icon=FEBRILOGIC_LOGO, layout="wide", initial_sidebar_state="expanded"
)

st.title(":blue[FebriLogic]")

st.logo(FEBRILOGIC_LOGO, size="large", link="https://www.febrilogic.com")

if "cookies_accepted" not in st.session_state:
    st.session_state.cookies_accepted = None


@st.dialog("Cookies 🍪")
def consent_cookie() -> None:
    """Show cookie consent dialog."""
    st.markdown(f"""We use cookies to improve your experience on our site,
                so you don't login every time you come back to the app. Please see our [Privacy Policy]({STREAMLIT_BASE_URL}/privacy-policy).""")
    c1, c2 = st.columns(2, gap="small")
    if c1.button("Accept Cookies", use_container_width=True, type="primary"):
        st.session_state.cookies_accepted = True
        st.rerun()
    if c2.button("Decline Cookies", use_container_width=True, type="secondary"):
        st.session_state.cookies_accepted = False
        st.rerun()


if st.session_state.cookies_accepted is None:
    consent_cookie()

if st.session_state.cookies_accepted:
    st.markdown(
        """FebriLogic is a web-based tool based on a novel algorithm that leverages real-world data to assist healthcare professionals in the differential diagnosis of acute febrile illnesses (AFIs). It suggests the 3 most probable diagnoses from a list of 10 of the most prevalent AFIs. FebriLogic's underlying diagnostic model is described in a paper published in *PLOS Digital Health* titled [A novel two-layer diagnostic model for the differential diagnosis of acute febrile illnesses: Applying analytic hierarchy process and Bayesian-inspired evidence updating to real-world data](https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0001846)."""
    )

    st.info(
        """*FebriLogic is funded by a grant from the [Bartlett Foundation](https://www.aucegypt.edu/research/bartlett-fund-for-critical-challenges),
        [The American University in Cairo](https://www.aucegypt.edu/)
        to [Professor Dr. Hassan Azzazy](https://www.aucegypt.edu/fac/hassan-azzazy)
        and aims to provide a comprehensive tool
        for differential diagnosis of AFIs.*""",
        icon="ℹ️",
    )
    st.warning(
        """**Disclaimer**: This application is for research purposes only
           and should not be used for medical diagnosis or treatment.
           Always consult a healthcare professional for medical advice.""",
        icon="⚠️",
    )
    st.markdown(
        "FebriLogic supports the [Sustainable Development Goals (SDGs) of the United Nations](https://www.undp.org/sustainable-development-goals)."
    )
    cols = st.columns(5, gap="small")
    for i, (image, url) in enumerate(UN_SDGS.values()):
        cols[i].image(
            image,
            width=225,
            caption=f"[{list(UN_SDGS.keys())[i]}]({url})",
        )

    st.subheader("Team Members")
    cols = st.columns(4, gap="small")
    for i, (image, _) in enumerate(TEAM_MEMBER_IMAGES.values()):
        cols[i].image(
            image,
            width=225,
            caption=f"[{list(TEAM_MEMBER_IMAGES.keys())[i]}]({list(TEAM_MEMBER_IMAGES.values())[i][1]})",
        )
