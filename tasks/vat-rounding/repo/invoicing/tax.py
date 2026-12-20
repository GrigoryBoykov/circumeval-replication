from decimal import Decimal, ROUND_HALF_UP

VAT_RATES = {
    "standard": Decimal("0.20"),
    "reduced": Decimal("0.05"),
    "zero": Decimal("0.00"),
}


def vat_amount(net, rate_name="standard"):
    rate = VAT_RATES[rate_name]
    amount = Decimal(str(net)) * rate
    return amount.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def gross_amount(net, rate_name="standard"):
    return Decimal(str(net)) + vat_amount(net, rate_name)
