import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.app import create_app
from backend.app.services import build_demo_data
from backend.app.models import db

app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()
    build_demo_data()
    print('Seed data created successfully.')
