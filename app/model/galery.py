from app import db

class Galery(db.Model):
    id_foto = db.Column(db.String(10), primary_key=True)
    nama_foto = db.Column(db.String(100), nullable=False)
    foto = db.Column(db.String(200), nullable=False)

def __repr__(self):
        return f'<Galery {self.id_foto}>'