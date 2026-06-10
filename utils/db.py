from datetime import datetime, timezone

import streamlit as st
from supabase import Client, create_client


@st.cache_resource
def get_supabase() -> Client:
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"],
    )


def load_bolao(participante: str) -> dict | None:
    try:
        result = (
            get_supabase()
            .table("boloes")
            .select("*")
            .eq("participante", participante)
            .limit(1)
            .execute()
        )
        return result.data[0] if result.data else None
    except Exception:
        return None


def save_bolao(
    participante: str,
    grupos: dict,
    terceiros: list,
    mata_mata: dict,
    telefone: str = "",
    email: str = "",
) -> bool:
    try:
        data = {
            "participante": participante,
            "telefone": telefone,
            "email": email,
            "grupos": grupos,
            "terceiros": terceiros,
            "mata_mata": mata_mata,
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }
        existing = load_bolao(participante)
        db = get_supabase()
        if existing:
            db.table("boloes").update(data).eq("participante", participante).execute()
        else:
            db.table("boloes").insert(data).execute()
        return True
    except Exception:
        return False


def list_boloes() -> list[dict]:
    try:
        result = (
            get_supabase()
            .table("boloes")
            .select("participante, telefone, email, grupos, terceiros, mata_mata, updated_at")
            .order("updated_at", desc=True)
            .execute()
        )
        return result.data or []
    except Exception:
        return []
