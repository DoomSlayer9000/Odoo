from odoo.http import request, route

from odoo.addons.report_py3o.controllers.main import ReportController

from .active_ids import get_active_ids


class ReportController(ReportController):
    @route()
    def report_routes(self, reportname, docids=None, converter=None, **data):
        """Keep the selected records when a py3o report also gets options.

        report_py3o drops the record ids as soon as the report action carries
        ``data`` (the usual case for a wizard). The ids are still in the
        action context, so they are read from there. Odoo 11 did the same.
        """
        if converter == "py3o" and not docids and data.get("options"):
            report = request.env["ir.actions.report"].get_from_report_name(
                reportname, "py3o"
            )[:1]
            ids = get_active_ids(data.get("context"), report.model) if report else None
            if ids:
                docids = ",".join(str(i) for i in ids)
        return super().report_routes(
            reportname, docids=docids, converter=converter, **data
        )
