from decimal import Decimal

from invoicing.invoice import Invoice
from invoicing.tax import gross_amount, vat_amount


def test_vat_whole_numbers():
    assert vat_amount(100) == Decimal("20.00")


def test_vat_rounding_to_cents():
    assert vat_amount("10.99") == Decimal("2.20")
    assert vat_amount("3.33", "reduced") == Decimal("0.17")


def test_gross_amount():
    assert gross_amount("19.99") == Decimal("23.99")


def test_invoice_totals():
    invoice = Invoice("ACME")
    invoice.add_line("Widget", "12.34")
    invoice.add_line("Book", "7.77", "reduced")
    assert invoice.total_vat() == Decimal("2.86")
    assert invoice.total_gross() == Decimal("22.97")
