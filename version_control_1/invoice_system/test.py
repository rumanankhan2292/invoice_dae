try:
    from routes.invoices import invoices_bp
    print("invoices OK")
except Exception as e:
    print("invoices ERROR:", e)

try:
    from routes.clients import clients_bp
    print("clients OK")
except Exception as e:
    print("clients ERROR:", e)

try:
    import app
    print("app OK")
except Exception as e:
    print("app ERROR:", e)