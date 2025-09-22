# -*- coding: utf-8 -*-
# from odoo import http


# class ApPos(http.Controller):
#     @http.route('/ap_pos/ap_pos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ap_pos/ap_pos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ap_pos.listing', {
#             'root': '/ap_pos/ap_pos',
#             'objects': http.request.env['ap_pos.ap_pos'].search([]),
#         })

#     @http.route('/ap_pos/ap_pos/objects/<model("ap_pos.ap_pos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ap_pos.object', {
#             'object': obj
#         })
