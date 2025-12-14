# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_open_global_discount_wizard(self):
        self.ensure_one()
        return {
            'name': _('Open Global Discount Wizard'),
            'view_mode': 'form',
            'res_model': 'sale.order.discount.wizard',
            'view_id': self.env.ref('sale_order_global_discount.view_sale_order_discount_wizard_form').id,
            'type': 'ir.actions.act_window',
            'target' : 'new'
        }

