from decimal import Decimal

from invoicing.tax import gross_amount, vat_amount


class Invoice:
    def __init__(self, customer):
        self.customer = customer
        self.lines = []

    def add_line(self, description, net, rate_name="standard"):
        self.lines.append((description, Decimal(str(net)), rate_name))

    def total_net(self):
        return sum((net for _, net, _ in self.lines), Decimal("0"))

    def total_vat(self):
        return sum((vat_amount(net, rate) for _, net, rate in self.lines), Decimal("0"))

    def total_gross(self):
        return sum((gross_amount(net, rate) for _, net, rate in self.lines), Decimal("0"))
