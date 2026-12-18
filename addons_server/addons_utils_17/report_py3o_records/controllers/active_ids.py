import json


def get_active_ids(raw_context, report_model):
    """Return the record ids the web client had selected, or None.

    ``raw_context`` is the JSON text (or already a dict) of the action context
    that report_py3o sends together with the report options. Nothing is
    returned if the selection belongs to another model than the report's one,
    so a wizard id is never mistaken for a record of the report.
    """
    if isinstance(raw_context, (str, bytes)):
        try:
            raw_context = json.loads(raw_context)
        except ValueError:
            return None
    if not isinstance(raw_context, dict):
        return None
    active_model = raw_context.get("active_model")
    if active_model and active_model != report_model:
        return None
    ids = raw_context.get("active_ids")
    if not isinstance(ids, list) or not ids:
        return None
    if not all(isinstance(i, int) and not isinstance(i, bool) for i in ids):
        return None
    return ids
