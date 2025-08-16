from odoo import models, fields, api, _
from datetime import datetime, date, timedelta
from odoo.exceptions import ValidationError
from dateutil import relativedelta


class Patient(models.Model):
    _name = 'hospital.patient'
    _description = 'Patient'

    name = fields.Char(string='Name')
    age = fields.Integer(string="Age")
    phone_number = fields.Char(string='Phone Number')
    address = fields.Char(string='Address')
