from odoo import fields, models
from odoo.exceptions import UserError


class Py3oRecordsTestWizard(models.TransientModel):
    _name = "py3o.records.test.wizard"
    _description = "Asistente de prueba de informe Py3o con opciones"

    title = fields.Char(
        string="Título del informe",
        required=True,
        default="Contactos seleccionados",
    )

    def action_print(self):
        self.ensure_one()
        partner_ids = self.env.context.get("active_ids") or []
        if not partner_ids:
            raise UserError("Seleccione al menos un contacto antes de imprimir.")
        report = self.env.ref("report_py3o_records.report_py3o_records_test")
        return report.report_action(
            partner_ids, data={"titulo": self.title}, config=False
        )
