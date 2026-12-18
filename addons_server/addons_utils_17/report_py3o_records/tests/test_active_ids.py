import json

from odoo.tests.common import BaseCase

from odoo.addons.report_py3o_records.controllers.active_ids import get_active_ids


class TestGetActiveIds(BaseCase):
    def test_ids_from_json_text(self):
        raw = json.dumps({"active_model": "res.partner", "active_ids": [3, 5]})
        self.assertEqual(get_active_ids(raw, "res.partner"), [3, 5])

    def test_ids_without_active_model(self):
        self.assertEqual(get_active_ids({"active_ids": [7]}, "res.partner"), [7])

    def test_other_model_is_ignored(self):
        raw = {"active_model": "sale.order", "active_ids": [1]}
        self.assertIsNone(get_active_ids(raw, "res.partner"))

    def test_bad_input_is_ignored(self):
        for raw in (None, "", "no json", "[1, 2]", {}, {"active_ids": []}):
            self.assertIsNone(get_active_ids(raw, "res.partner"))
        for ids in ("1,2", [1, "2"], [True], [None]):
            self.assertIsNone(get_active_ids({"active_ids": ids}, "res.partner"))
