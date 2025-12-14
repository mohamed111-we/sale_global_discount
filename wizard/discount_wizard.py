from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class SaleOrderDiscountWizard(models.TransientModel):
    _name = 'sale.order.discount.wizard'
    _description = 'Sale Order Global Discount Wizard'

    order_id = fields.Many2one(
        'sale.order',
        string='Sale Order',
        required=True,
        readonly=True
    )
    discount_percent = fields.Float(
        string='Discount %',
        required=True
    )

    @api.model
    def default_get(self, fields):
        res = super().default_get(fields)
        context = self.env.context
        if context.get('active_model') == 'sale.order' and context.get('active_id'):
            line = self.env['sale.order'].browse(context['active_id'])
            res['order_id'] = line.id
        return res

    @api.constrains('discount_percent')
    def _check_discount_percent(self):
        for wizard in self:
            if wizard.discount_percent <= 0 or wizard.discount_percent > 100:
                raise ValidationError(_('Discount must be between 0 and 100.'))

    def action_apply_discount(self):
        self.ensure_one()
        order = self.order_id
        order_lines = order.order_line.filtered(lambda l: not l.display_type)

        # for line in order.order_line:
        #     print('display_type========>>', line.display_type)
        # print('order_lines========>>',order_lines)

        if not order_lines:
            raise ValidationError(_('There are no product lines to apply discount.'))

        for line in order_lines:
            line.discount = self.discount_percent

        order.message_post(
            body=_(f"🔻 Global Discount Applied Discount {self.discount_percent} has been applied to all order lines by {self.env.user.name}"),
        )

        return {'type': 'ir.actions.act_window_close'}


