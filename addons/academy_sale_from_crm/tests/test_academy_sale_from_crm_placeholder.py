from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install", "academy_sale_from_crm")
class TestPlaceholder(TransactionCase):
    def test_placeholder(self):
        self.assertTrue(True)
