# -*- coding: utf-8 -*-

from odoo import models, fields, api


class PosSession(models.Model):
    _inherit = 'pos.session'

    def action_pos_session_open(self):
        """in the addon/point_of_sale model action_pos_session_open method has condition if session.config_id.cash_control and not session.rescue: etc, in this method I remove it, so when opening cash control it will not based on cash_register_balance_end_real"""
        for session in self.filtered(lambda session: session.state == 'opening_control'):
            values = {}
            if not session.start_at:
                values['start_at'] = fields.Datetime.now()
            else:
                values['state'] = 'opened'
            session.write(values)
        return True
