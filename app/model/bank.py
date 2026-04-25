from app import db

class Bank(db.Model):
    id_bank = db.Column(db.String(10), primary_key=True)
    nama_bank = db.Column(db.String(50), nullable=False)
    nama_pemilik = db.Column(db.String(50), nullable=False)
    nomor_rekening = db.Column(db.String(50), nullable=False)
    logo_bank = db.Column(db.String(50), nullable=False)
    
    def __repr__(self):
        return f'<Bank {self.id_bank}>'