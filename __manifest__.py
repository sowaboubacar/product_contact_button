{
    'name': 'Product Contact Button',
    'version': '16.0.1.0.0',
    'summary': 'Remplace le prix des produits par un bouton Contactez-nous',
    'description': """
Module Odoo 16 pour remplacer l'affichage des prix par un bouton Contactez-nous
sur la page produit et dans la grille des produits du site web.
    """,
    'author': 'bouba',
    'depends': ['website_sale'],
    'data': [
        'views/templates.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
