from odoo import api, fields, models


class FabricqPaymentPlan(models.Model):
    _name = 'fabricq.payment.plan'
    _description = 'Maksājumu plāns'
    _order = 'name desc'
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string='Plāna Nr.', required=True, tracking=True)
    partner_id = fields.Many2one('res.partner', string='Klients', required=True)
    amount_total = fields.Float(string='Parāda summa, EUR')
    date_start = fields.Date(string='Sākuma datums')
    installments = fields.Integer(string='Maksājumu skaits')
    state = fields.Selection([('draft', 'Melnraksts'), ('active', 'Aktīvs'), ('done', 'Izpildīts'), ('broken', 'Pārtraukts')], string='Statuss', default='draft')
    line_ids = fields.One2many('fabricq.payment.plan.line', 'plan_id', string='Maksājumu grafiks')
