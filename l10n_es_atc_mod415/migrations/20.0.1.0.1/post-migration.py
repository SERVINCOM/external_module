# Copyright 2026 SERVINCOM SOLUCIONES, S.L.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    """Repair only the known stale Spanish subject; preserve custom subjects."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    template = env.ref("l10n_es_atc_mod415.email_template_415")
    old_subject = (
        "Comprobación datos de modelo 415 año ${object.report_id.year} de "
        "${user.company_id.name}"
    )
    new_subject = (
        "Comprobación datos de modelo 415 año {{object.report_id.year}} de "
        "{{object.report_id.company_id.name}}"
    )
    for lang in env["res.lang"].search([("code", "=like", "es_%")]):
        translated = template.with_context(lang=lang.code)
        if translated.subject == old_subject:
            translated.subject = new_subject
