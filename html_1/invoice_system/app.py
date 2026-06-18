from flask import Flask
from routes.invoices import invoices_bp
from routes.clients import clients_bp

app = Flask(__name__)

app.register_blueprint(invoices_bp)
app.register_blueprint(clients_bp)

if __name__ == '__main__':
    app.run(debug=True)
    