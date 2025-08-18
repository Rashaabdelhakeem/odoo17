from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class Patient(models.Model):
    _name = 'hospital.patient'
    _description = 'Patient'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', tracking=True)
    age = fields.Integer(string="Age", tracking=True)
    phone_number = fields.Char(string='Phone Number')
    address = fields.Char(string='Address')

    appointment_ids = fields.One2many(
        'hospital.appointment', 'patient_id', string="Appointments"
    )

    def action_print_hello_patient(self):
        print("Hello Patient")
