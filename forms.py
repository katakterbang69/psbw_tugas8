from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, FloatField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Email, NumberRange, Optional

class KontakForm(FlaskForm):
    nama = StringField("Nama Pengirim", validators=[
        DataRequired(message="Nama wajib diisi."),
        Length(min=3, max=50, message="Nama harus antara 3 sampai 50 karakter.")
    ])
    email = StringField("Email", validators=[
        DataRequired(message="Email wajib diisi."),
        Email(message="Format email tidak valid (contoh: nama@email.com).")
    ])
    subjek = StringField("Subjek", validators=[
        Optional(),
        Length(max=80, message="Subjek maksimal 80 karakter.")
    ])
    pesan = TextAreaField("Pesan / Masukan", validators=[
        DataRequired(message="Pesan wajib diisi."),
        Length(min=10, max=500, message="Pesan minimal 10 dan maksimal 500 karakter.")
    ])
    submit = SubmitField("Kirim Pesan")


class MatkulForm(FlaskForm):
    kode = StringField("Kode MK", validators=[
        DataRequired(message="Kode mata kuliah wajib diisi."),
        Length(min=4, max=12, message="Kode MK harus 4 sampai 12 karakter.")
    ])
    nama = StringField("Nama Mata Kuliah", validators=[
        DataRequired(message="Nama mata kuliah wajib diisi."),
        Length(min=3, max=80, message="Nama mata kuliah harus 3 sampai 80 karakter.")
    ])
    sks = IntegerField("SKS", validators=[
        DataRequired(message="Jumlah SKS wajib diisi."),
        NumberRange(min=1, max=6, message="SKS harus bernilai antara 1 sampai 6.")
    ])
    nilai_angka = FloatField("Nilai Angka", validators=[
        DataRequired(message="Nilai angka wajib diisi."),
        NumberRange(min=0, max=24, message="Nilai angka harus antara 0 sampai 24.")
    ])
    nilai_huruf = SelectField("Nilai Huruf", choices=[
        ("A", "A"),
        ("AB", "AB"),
        ("B", "B"),
        ("BC", "BC"),
        ("C", "C"),
        ("D", "D")
    ], validators=[DataRequired(message="Pilih nilai huruf.")])
    submit = SubmitField("Tambah Mata Kuliah")