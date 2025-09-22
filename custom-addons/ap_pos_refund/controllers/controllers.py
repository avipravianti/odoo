# -*- coding: utf-8 -*-
# from odoo import http


# class ChkPosRefund(http.Controller):
#     @http.route('/chk_pos_refund/chk_pos_refund', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/chk_pos_refund/chk_pos_refund/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('chk_pos_refund.listing', {
#             'root': '/chk_pos_refund/chk_pos_refund',
#             'objects': http.request.env['chk_pos_refund.chk_pos_refund'].search([]),
#         })

#     @http.route('/chk_pos_refund/chk_pos_refund/objects/<model("chk_pos_refund.chk_pos_refund"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('chk_pos_refund.object', {
#             'object': obj
#         })

