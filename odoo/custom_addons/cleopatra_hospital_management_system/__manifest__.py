{
    'name': "Cleopatra Hospital Management System",
    'summary': "Comprehensive hospital management system",
    'description': """
        Hospital Management System including:
        - Patient registration and management
        - Medical records
    """,
    'author': "Eng. Rasha Abdelhakim",
    'website': "https://www.yourcompany.com",
    'category': 'Healthcare',
    'version': '1.0.0',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
         'views/patient_view.xml',
         'views/appointment_view.xml',
         'views/menus.xml',


    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}