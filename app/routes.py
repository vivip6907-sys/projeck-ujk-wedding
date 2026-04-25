from datetime import datetime
from openpyxl import Workbook
import tempfile
import pandas as pd
import os, io, pdfkit
from flask_login import LoginManager, current_user, login_required
from flask import render_template, request, redirect, send_file, session, url_for, flash
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from pymysql import IntegrityError
from werkzeug.security import generate_password_hash, check_password_hash
from app import app,db
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from app.model.bank import Bank
from app.model.galery import Galery
from app.model.pemesanan import Pemesanan
from app.model.user import User
from app.model.paket import Paket
from werkzeug.utils import secure_filename


app.secret_key = 'della'

app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'images')

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    return 'Hello Flask'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session['id'] = user.id
            session['role'] = user.role

            if user.role == 'admin':
                return redirect(url_for('dashboard_admin'))
            else:
                return redirect(url_for('dashboard_user'))
        else:
            flash('Email atau Password salah!', 'danger')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role')

        if not name or not email or not password or not confirm_password or not role:
            flash('Semua field harus diisi!', 'danger')
            return render_template('register.html')

        if password != confirm_password:
            flash('Password dan Konfirmasi Password tidak cocok!', 'danger')
            return render_template('register.html')

        hashed_password = generate_password_hash(password)
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash('Email sudah terdaftar.', 'danger')
        else:
            new_user = User(name=name, email=email, password=hashed_password, role=role)
            db.session.add(new_user)
            db.session.commit()
            flash('Registrasi Berhasil', 'success')
            return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/dashboard_user')
def dashboard_user():
    return render_template('dashboard_user.html')

@app.route('/dashboard_admin')
def dashboard_admin():
    return render_template('dashboard_admin.html')

@app.route('/data_user')
def data_user():
    users = User.query.all()  # Mengambil semua data user dari tabel User
    return render_template('data_user.html', users=users)

@app.route('/logout', methods=['GET'])
def logout():
    # Menghapus session
    session.pop('user_id', None)  # Menghapus session user_id
    flash('Anda telah berhasil logout!', 'success')  # Pesan sukses
    return redirect(url_for('login'))

@app.route('/data_paket')
def data_paket():
    pakets = Paket.query.all()  # Fetch all packages from the database
    return render_template('data_paket.html', pakets=pakets)

@app.route('/tambah_paket', methods=['GET', 'POST'])
def tambah_paket():
    if request.method == 'POST':
        id_paket = request.form.get('id_paket')
        nama = request.form.get('nama')
        deskripsi = request.form.get('deskripsi')
        harga = request.form.get('harga')
        foto_file = request.files.get('foto')

        # Check required fields
        if not id_paket or not nama or not harga:
            flash('ID Paket, Nama, dan Harga harus diisi!', 'danger')
            return render_template('tambah_paket.html')

        # Handle image file upload
        foto_filename = None
        if foto_file:
            if not os.path.exists(app.config['UPLOAD_FOLDER']):
                os.makedirs(app.config['UPLOAD_FOLDER'])
            
            # Save the file with its original filename
            foto_filename = foto_file.filename
            foto_path = os.path.join(app.config['UPLOAD_FOLDER'], foto_filename)
            foto_file.save(foto_path)

        # Create new Paket instance
        new_paket = Paket(
            id_paket=id_paket,
            nama=nama,
            deskripsi=deskripsi,
            harga=int(harga),
            foto=foto_filename
        )

        # Add new Paket to the database
        db.session.add(new_paket)
        db.session.commit()
        flash('Paket berhasil ditambahkan!', 'success')
        return redirect(url_for('data_paket'))

    return render_template('tambah_paket.html')

@app.route('/edit_paket/<id>', methods=['GET', 'POST'])
def edit_paket(id):
    # Retrieve the paket data based on the ID
    paket = Paket.query.get(id)
    
    if request.method == 'POST':
        # Update the paket's data with the form values
        paket.id_paket = request.form.get('id_paket')
        paket.nama = request.form.get('nama')
        
        # Remove commas and convert to an integer
        harga_str = request.form.get('harga').replace(",", "")
        paket.harga = int(harga_str)  # Convert to integer for database compatibility
        
        paket.deskripsi = request.form.get('deskripsi')

        # Handle file upload
        foto_file = request.files.get('foto')
        if foto_file and foto_file.filename:
            if not os.path.exists(app.config['UPLOAD_FOLDER']):
                os.makedirs(app.config['UPLOAD_FOLDER'])
            # Save the new photo
            foto_filename = foto_file.filename
            foto_path = os.path.join(app.config['UPLOAD_FOLDER'], foto_filename)
            foto_file.save(foto_path)
            # Update the paket's photo
            paket.foto = foto_filename
        
        # Commit changes to the database
        db.session.commit()
        flash('Paket berhasil diperbarui!', 'success')
        return redirect(url_for('data_paket'))

    return render_template('edit_paket.html', paket=paket)

@app.route('/paket_wedding')
def paket_wedding():
    paket = Paket.query.all()  # Fetch all packages from the database
    return render_template('paket_wedding.html', paket=paket)

@app.route('/paket_wedding/<id_paket>')
def paket_detail(id_paket):
    paket = Paket.query.get_or_404(id_paket)  # Fetch specific package by ID
    return render_template('paket_detail.html', paket=paket)

@app.route('/pemesanan/<id_paket>')
def pemesanan_detail(id_paket):
    paket = Paket.query.filter_by(id_paket=id_paket).first()  # Ambil paket berdasarkan ID

    if not paket:
        return "Paket tidak ditemukan", 404

    paket_list = Paket.query.all()
    bank_list = Bank.query.all()# Ambil semua paket untuk dropdown
    return render_template('pemesanan.html', paket_list=paket_list, selected_paket=paket, bank_list=bank_list)

@app.route('/pemesanan')
def pemesanan():
    paket = Paket.query.filter_by().first()  # Ambil paket berdasarkan ID

    if not paket:
        return "Paket tidak ditemukan", 404

    paket_list = Paket.query.all()
    bank_list = Bank.query.all()# Ambil semua paket untuk dropdown
    return render_template('pemesanan.html', paket_list=paket_list, selected_paket=paket, bank_list=bank_list)


@app.route('/submit_order', methods=['POST'])
def submit_order():
    # Ambil data dari formulir
    nama = request.form['nama']
    alamat = request.form['alamat']
    telepon = request.form['telepon']
    tanggal_acara = request.form['tanggal_acara']
    tanggal_booking = request.form['tanggal_booking']
    note = request.form['note']
    paket = request.form['paket']
    harga = request.form['harga']
    payment = request.form['payment_method']

    # Mengambil file bukti pembayaran
    proof_of_payment = request.files.get('proof_of_payment')
    if not proof_of_payment or proof_of_payment.filename == '':
        flash("Bukti Pembayaran tidak boleh kosong", "error")
        return redirect(url_for('pemesanan'))  # Redirect kembali dengan pesan kesalahan

    # Menyimpan file dengan aman
    proof_filename = proof_of_payment.filename
    proof_of_payment.save(os.path.join(app.config['UPLOAD_FOLDER'], proof_filename))

    # Membuat instance Pemesanan
    new_order = Pemesanan(
        nama=nama,
        alamat=alamat,
        telepon=telepon,
        tanggal_acara=tanggal_acara,
        tanggal_booking=tanggal_booking,
        note=note,
        paket=paket,
        harga=harga,
        payment=payment,
        bukti_tf=proof_filename  # Simpan nama file bukti transfer
    )

    # Menambahkan pemesanan ke database
    db.session.add(new_order)
    db.session.commit()
    
    new_order_id = new_order.id

    flash("Pemesanan berhasil dilakukan!", "success")
    return redirect(url_for('bukti_transaksi', id=new_order_id))

@app.route('/transaksi')
def transaksi():
    # Fetch all pemesanan records from the database
    pemesanan_list = Pemesanan.query.all()
    return render_template('transaksi.html', pemesanan_list=pemesanan_list)

@app.route('/data_galery')
def data_galery():
    items = Galery.query.all()  # Mengambil semua item dari database
    return render_template('data_galery.html', items=items)

@app.route('/tambah_galery', methods=['GET', 'POST'])
def tambah_galery():
    if request.method == 'POST':
        # Ambil data dari form
        id_foto = request.form.get('id_foto')
        nama_foto = request.form.get('nama_foto')
        foto_file = request.files.get('foto')

        # Validasi input yang wajib diisi
        if not id_foto or not nama_foto:
            flash('ID Foto dan Nama Foto harus diisi!', 'danger')
            return render_template('tambah_galery.html')

        # Menangani file gambar yang diunggah
        foto_filename = None
        if foto_file:
            # Buat folder jika belum ada
            if not os.path.exists(app.config['UPLOAD_FOLDER']):
                os.makedirs(app.config['UPLOAD_FOLDER'])
            
            # Simpan file dengan nama aslinya
            foto_filename = foto_file.filename
            foto_path = os.path.join(app.config['UPLOAD_FOLDER'], foto_filename)
            foto_file.save(foto_path)

        # Membuat instance Galery baru
        new_galery = Galery(
            id_foto=id_foto,
            nama_foto=nama_foto,
            foto=foto_filename
        )

        # Menyimpan data galeri baru ke database
        db.session.add(new_galery)
        db.session.commit()
        flash('Galeri berhasil ditambahkan!', 'success')
        return redirect(url_for('data_galery'))

    return render_template('tambah_galery.html')

@app.route('/galery')
def galery():
    galery_items = Galery.query.all()
    return render_template('galery.html', Galery=galery_items)

@app.route('/edit_galery/<id>', methods=['GET', 'POST'])
def edit_galery(id):
    galery = Galery.query.get(id)
    if request.method == 'POST':
        galery.nama_foto = request.form['nama_foto']
        
        # Handle image upload if a new file is provided
        if 'foto' in request.files:
            file = request.files['foto']
            if file.filename != '':
                filename = file.filename
                file.save(os.path.join('static/images', filename))
                galery.foto = filename
        
        db.session.commit()
        return redirect(url_for('data_galery'))
    
    return render_template('edit_galery.html', galery=galery)

@app.route('/data_bank')
def data_bank():
    banks = Bank.query.all()  # Fetch all bank records from the database
    return render_template('data_bank.html', banks=banks)

@app.route('/tambah_bank', methods=['GET', 'POST'])
def tambah_bank():
    if request.method == 'POST':
        id_bank = request.form.get('id_bank', '').strip()
        nama_bank = request.form.get('nama_bank', '').strip()
        nama_pemilik = request.form.get('nama_pemilik', '').strip()
        nomor_rekening = request.form.get('nomor_rekening', '').strip()

        if not id_bank or not nama_bank or not nomor_rekening:
            flash("Data wajib diisi!", "danger")
            return redirect(url_for('tambah_bank'))

        new_bank = Bank(
            id_bank=id_bank,
            nama_bank=nama_bank,
            nama_pemilik=nama_pemilik,
            nomor_rekening=nomor_rekening,
            logo_bank=None  # tidak pakai gambar
        )

        db.session.add(new_bank)
        db.session.commit()

        flash("Bank berhasil ditambahkan!", "success")
        return redirect(url_for('data_bank'))

    return render_template('tambah_bank.html')
@app.route('/edit_bank/<id>', methods=['GET', 'POST'])
def edit_bank(id):
    # Retrieve the bank data based on the ID
    bank = Bank.query.get_or_404(id)  # Use get_or_404 to handle not found case
    
    if request.method == 'POST':
        # Update the bank's data with the form values
        bank.nama_bank = request.form.get('nama_bank').strip()
        bank.nama_pemilik = request.form.get('nama_pemilik').strip()
        bank.nomor_rekening = request.form.get('nomor_rekening').strip()
        
        # Handle file upload for the bank logo if provided
        logo_file = request.files.get('logo_bank')
        if logo_file and logo_file.filename != '':
            # Create directory if it doesn't exist
            if not os.path.exists(app.config['UPLOAD_FOLDER']):
                os.makedirs(app.config['UPLOAD_FOLDER'])
            
            # Save the new logo
            logo_filename = logo_file.filename
            logo_path = os.path.join(app.config['UPLOAD_FOLDER'], logo_filename)
            logo_file.save(logo_path)
            # Update the bank's logo
            bank.logo_bank = logo_filename
        
        # Commit changes to the database
        db.session.commit()
        flash('Bank berhasil diperbarui!', 'success')
        return redirect(url_for('data_bank'))  # Redirect to the bank data page

    # For GET requests, render the edit form
    return render_template('edit_bank.html', bank=bank)

@app.route('/data_transaksi')
def data_transaksi():
    pesanan_items = Pemesanan.query.all()
    return render_template('data_transaksi.html', Pemesanan=pesanan_items)

@app.route('/history_pemesanan')
def history_pemesanan():
    user_id = session.get('id')
    if user_id:
        pemesanan = Pemesanan.query.filter_by(user_id=user_id).all()
        return render_template('history_pemesanan.html', pemesanan=pemesanan)
    else:
        flash("Anda harus login untuk mengakses halaman ini!", "danger")
        return redirect(url_for('login'))
    
@app.route('/bukti_transaksi/<int:id>', methods=['GET'])
def bukti_transaksi(id):
    # Retrieve the specific Pemesanan by ID
    pemesanan = Pemesanan.query.get(id)  # Use get() to retrieve a single record by primary key

    if not pemesanan:
        flash("Pemesanan tidak ditemukan.", "error")
        return redirect(url_for('some_redirect_page'))  # Redirect to an appropriate page if not found

    return render_template('bukti_transaksi.html', pemesanan=pemesanan)

@app.route('/download-pdf/<int:pemesanan_id>')
def download_pdf(pemesanan_id):
    # Mengambil data pemesanan berdasarkan ID
    pemesanan = Pemesanan.query.get_or_404(pemesanan_id)

    # Membuat PDF
    pdf_io = io.BytesIO()
    doc = SimpleDocTemplate(pdf_io, pagesize=letter)

    # Setting styles
    styles = getSampleStyleSheet()
    custom_style = ParagraphStyle(
        name='CustomStyle',
        fontSize=12,
        leading=15,
        spaceAfter=10,
        textColor=colors.black
    )

    story = []

    # Judul
    title = Paragraph("Nota Pemesanan", styles["Title"])
    story.append(title)
    story.append(Spacer(1, 12))  # Space after title

    # Data Pemesanan
    data = [
        ["Field", "Detail"],  # Header
        ["ID", str(pemesanan.id)],
        ["Nama", pemesanan.nama],
        ["Alamat", pemesanan.alamat],
        ["Telepon", pemesanan.telepon],
        ["Tanggal Acara", pemesanan.tanggal_acara],
        ["Tanggal Booking", pemesanan.tanggal_booking],
        ["Paket", pemesanan.paket],
        ["Harga", str(pemesanan.harga)],
        ["Payment", pemesanan.payment],
        ["Bukti Transfer", pemesanan.bukti_tf if pemesanan.bukti_tf else 'Belum Dikirim'],
    ]

    # Membuat tabel
    table = Table(data, colWidths=[100, 300])
    table.setStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),  # Header background
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),  # Body background
        ('GRID', (0, 0), (-1, -1), 1, colors.black),  # Grid lines
    ])
    
    story.append(table)

    # Mengakhiri dokumen
    doc.build(story)
    pdf_io.seek(0)

    # Mengirim file PDF untuk diunduh
    return send_file(pdf_io, as_attachment=True, download_name='nota_pemesanan.pdf', mimetype='application/pdf')

@app.route('/hapus_paket/<string:id_paket>', methods=['POST'])
def hapus_paket(id_paket):
    paket_to_delete = Paket.query.filter_by(id_paket=id_paket).first()
    
    if paket_to_delete:
        db.session.delete(paket_to_delete)
        db.session.commit()
        flash('Paket berhasil dihapus!', 'success')
    else:
        flash('Paket tidak ditemukan!', 'danger')

    return redirect(url_for('data_paket'))

@app.route('/hapus_galery/<string:id_foto>', methods=['POST'])
def hapus_galery(id_foto):
    galery_to_delete = Galery.query.filter_by(id_foto=id_foto).first()
    
    if galery_to_delete:
        db.session.delete(galery_to_delete)
        db.session.commit()
        flash('Foto berhasil dihapus!', 'success')
    else:
        flash('Foto tidak ditemukan!', 'danger')

    return redirect(url_for('data_galery'))

@app.route('/hapus_bank/<string:id_bank>', methods=['POST'])
def hapus_bank(id_bank):
    bank_to_delete = Bank.query.filter_by(id_bank=id_bank).first()
    
    if bank_to_delete:
        db.session.delete(bank_to_delete)
        db.session.commit()
        flash('bank berhasil dihapus!', 'success')
    else:
        flash('bank tidak ditemukan!', 'danger')

    return redirect(url_for('data_bank'))

@app.route('/download_pemesanan')
def download_pemesanan():
    # Create a new workbook and add a worksheet
    wb = Workbook()
    ws = wb.active
    ws.title = "Detail Pemesanan"

    # Define the headers
    headers = [
        "ID Trx.",
        "Nama Customer",
        "Nomor Telepon",
        "Tgl Booking",
        "Tgl Acara",
        "Note",
        "Paket",
        "Total",
        "Payment",
        "Bukti Tf"
    ]
    ws.append(headers)

    # Fetch data from the database
    pemesanans = Pemesanan.query.all()

    for pemesanan in pemesanans:
        row = [
            pemesanan.id,
            pemesanan.nama,
            pemesanan.telepon,
            pemesanan.tanggal_booking,
            pemesanan.tanggal_acara,
            pemesanan.note,
            pemesanan.paket,
            pemesanan.harga,
            pemesanan.payment,
            pemesanan.bukti_tf if pemesanan.bukti_tf else "Tidak ada foto"
        ]
        ws.append(row)

    # Save the workbook to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as temp_file:
        wb.save(temp_file.name)
        temp_file_path = temp_file.name

    # Send the file to the client
    return send_file(temp_file_path, as_attachment=True)