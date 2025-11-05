def format_currency(val):
    try:
        if val is None:
            return ""
        return u"\u20B9{:.2f}".format(float(val))
    except Exception:
        return val
