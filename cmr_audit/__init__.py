"""CMR shared audit framework."""
__version__ = "0.1.0"

from .models import AuditResult, Finding
from .profiles import ProfileError, load_profile, profile_for_register
from .reporting import render_findings, render_json
from .research import (
    DATES, EVIDENCE, LICENCES, SLUG, SOURCE_TYPES, STATUSES,
    RegisterError, audit, gaps, load, main, render_matrix, render_report,
    valid_date, validate,
)
from .documentation import check_conflict_candidates, check_ownership, run_documentation_check
from .context import ContextPlanError, build_context_plan, build_handover, render_handover
from .requirements import TraceabilityError, load_manifest, trace
from .data_quality import DataQualityError, load_schema, validate_collection, validate_files
from .cli import main as cli_main
