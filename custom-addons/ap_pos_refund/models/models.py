# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class chk_pos_refund(models.Model):
#     _name = 'chk_pos_refund.chk_pos_refund'
#     _description = 'chk_pos_refund.chk_pos_refund'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

