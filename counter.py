"""Keeps a permanent upload record in Supabase. No resume content is stored."""
import requests
import streamlit as st


def _call(method, **headers):
    url = st.secrets["SUPABASE_URL"].rstrip("/") + "/rest/v1/uploads?select=id"
    headers["apikey"] = st.secrets["SUPABASE_KEY"]
    r = requests.request(method, url, headers=headers, timeout=10,
                         json={} if method == "POST" else None)
    r.raise_for_status()
    return r


def add_upload():
    try:
        _call("POST")
    except Exception as e:          # tracking must never break the app
        print("Upload tracking failed:", e)


def total_uploads():
    try:
        r = _call("GET", Prefer="count=exact", Range="0-0")
        return int(r.headers["Content-Range"].split("/")[1])
    except Exception as e:
        print("Upload count failed:", e)
        return "N/A"
