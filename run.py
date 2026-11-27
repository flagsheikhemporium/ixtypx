# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from app.server import create_app
import os

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("FLASK_PORT", "5050")), debug=True)
