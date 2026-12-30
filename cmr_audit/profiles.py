"""Versioned, read-only research profile loading."""
import json
import re
from pathlib import Path

PROFILE_DIR = Path(__file__).resolve().parent.parent / "config" / "audit" / "profiles"
PROFILE_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{1,31}$")

class ProfileError(ValueError):
    pass

def load_profile(profile_id: str) -> dict:
    if not isinstance(profile_id, str) or not PROFILE_ID.fullmatch(profile_id):
        raise ProfileError("Profile ID must be a lowercase slug.")
    path = PROFILE_DIR / f"{profile_id}.json"
    try:
        profile = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ProfileError(f"Profile not found: {profile_id}") from exc
    except json.JSONDecodeError as exc:
        raise ProfileError(f"Invalid profile JSON at {exc.lineno}:{exc.colno}: {exc.msg}") from exc
    if not isinstance(profile, dict) or profile.get("schema_version") != 1:
        raise ProfileError("Profile schema_version must be 1.")
    if profile.get("profile_id") != profile_id:
        raise ProfileError("Profile ID does not match its filename.")
    if not isinstance(profile.get("region"), str) or not profile["region"].strip():
        raise ProfileError("Profile region must be a non-empty string.")
    for field in ("register_unit_field", "source_unit_field", "assessment_unit_field", "administrative_unit_label"):
        value = profile.get(field)
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise ProfileError(f"Profile {field} must be a non-empty string.")
    units = profile.get("administrative_units")
    categories = profile.get("categories")
    if not isinstance(units, list) or not units or any(not isinstance(x, str) or not x.strip() for x in units):
        raise ProfileError("Profile administrative_units must be a non-empty string array.")
    if len(units) != len(set(units)):
        raise ProfileError("Profile administrative_units must be unique.")
    if not isinstance(categories, list) or not categories:
        raise ProfileError("Profile categories must be a non-empty array.")
    ids = [x.get("id") for x in categories if isinstance(x, dict)]
    if len(ids) != len(categories) or any(not isinstance(x, str) or not x for x in ids) or len(ids) != len(set(ids)):
        raise ProfileError("Profile category IDs must be unique non-empty strings.")
    if any(not isinstance(x.get("name"), str) or not x["name"].strip() for x in categories):
        raise ProfileError("Every profile category requires a name.")
    return profile

def profile_for_register(data: dict, explicit: str | None = None) -> dict:
    profile_id = explicit or data.get("profile_id") or str(data.get("region", "")).lower() or "aml"
    return load_profile(profile_id)
