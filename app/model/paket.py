from app import db

class Paket(db.Model):
    id_paket = db.Column(db.String(10), primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    deskripsi = db.Column(db.Text, nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    foto = db.Column(db.String(200), nullable=True)

def __repr__(self):
        return f'<Paket {self.id_paket}>'