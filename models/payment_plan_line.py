from odoo import api, fields, models


class FabricqPaymentPlanLine(models.Model):
    _name = 'fabricq.payment.plan.line'
    _description = 'Maksājuma grafika rinda'
    _order = 'date'

    plan_id = fields.Many2one('fabricq.payment.plan', string='Plāns', required=True, ondelete='cascade')
    date = fields.Date(string='Termiņš')
    amount = fields.Float(string='Summa, EUR')
    paid = fields.Boolean(string='Samaksāts')
