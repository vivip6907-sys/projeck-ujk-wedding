from app import db

class Pemesanan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    alamat = db.Column(db.String(200), nullable=False)
    telepon = db.Column(db.String(20), nullable=False)
    tanggal_acara = db.Column(db.Date, nullable=False)
    tanggal_booking = db.Column(db.Date, nullable=False)
    note = db.Column(db.Text, nullable=True)
    paket = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    payment = db.Column(db.String(50), nullable=False)
    bukti_tf = db.Column(db.String(50), nullable=True)