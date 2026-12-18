{
    "name": "Informes Py3o con registros y opciones",
    "summary": "Envía los registros seleccionados junto con las opciones "
    "de la ventana emergente a los informes Py3o",
    "version": "17.0.1.0.0",
    "category": "Reporting",
    "license": "AGPL-3",
    "author": "Local",
    "depends": ["report_py3o"],
    "data": [
        "security/ir.model.access.csv",
        "data/report_py3o_records_test.xml",
        "views/py3o_records_test_wizard.xml",
    ],
    "installable": True,
}
