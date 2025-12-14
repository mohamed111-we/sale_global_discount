{
    'name': 'Sale Order Global Discount',
    'version': '1.0.0',
    'category': 'Sales',
    'summary': 'Apply a global discount on Sale Orders using a wizard',
    'description':
        """
            Sale Order Global Discount
            ==========================
            - Add a button above order totals
            - Open a wizard to enter discount percentage
            - Apply discount to all product lines
            - Post a message in chatter after applying discount
        """,
    'author': 'Mohamed',
    'website': 'https://yourcompany.com',
    'license': 'OEEL-1',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_view.xml',
        'wizard/discount_wizard_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sale_order_global_discount/static/src/css/wizard.css',
        ],
    },

    'installable': True,
    'application': False,
    'auto_install': False,
}
