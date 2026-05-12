def persegi():
    # menampilkan judul program
    print("=== Program Menghitung Luas dan Keliling Persegi ===")

    # meminta input sisi dari pengguna
    s = float(input("Masukkan panjang sisi persegi: "))

    # menghitung luas persegi
    luas = s ** 2

    # menghitung keliling persegi
    keliling = 4 * s

    # menampilkan hasil
    print(F"Luas persegi: {luas}")
    print(f"Keliling persegi: {keliling}")

if __name__ == "__main__":
    persegi()

def persegi_panjang():
    # menampilkan judul program
    print("=== Program Menghitung Luas dan Keliling Persegi Panjang ===")

    # meminta input panjang dan lebar dari pengguna
    p  = float(input("Masukkan nilai panjang persegi panjang: "))
    l  = float(input("masukkan nilai lebar persegi panjang: "))

    # menghitung luas persegi_panjang
    luas =  p*l

    # menghitung keliling persegi
    keliling = 2*(p*l)

    # menampilkan hasil 
    print(F"Luas persegi panjang: {luas}")
    print(f"Keliling persegi panjang: {keliling}")

if __name__ == "__main__":
    persegi_panjang()

def jajar_genjang():
    # menampilkan judul program
    print("=== Program Menghitung Luas  jajar genjang ===")

    # meminta input alas dan tinggi dari pengguna
    a = float(input("Masukkan alas jajar genjang: "))
    t = float(input("masukkan tinggi jajar genjang: "))


    # menghitung luas jajar genjang
    luas = a*t


    # menampilkan hasil
    print(F"Luas jajar genjang: {luas}")
   
if __name__ == "__main__":
    jajar_genjang()

def trapesium():
    # menampilkan judul program
    print("=== Program Menghitung Luas trapesum ===")

    # meminta input sisi dari pengguna
    a = float(input("Masukkan sisi sejajar trapesium: "))
    b = float(input("masukkan sisi sejajar trapesium: "))
    t = float(input("masukkan tinggi trapesium: "))

    # menghitung luas persegi
    luas = 0.5*(a+b)*t

    
    # menampilkan hasil
    print(F"Luas trapesium: {luas}")
   

if __name__ == "__main__":
    trapesium()

def layang_layang():
    # menampilkan judul program
    print("=== Program Menghitung Luas layang layang ===")

    # meminta input sisi dari pengguna
    d1 = float(input("Masukkan diagonal layang layang: "))
    d2 = float(input("masukkan diagonal layang layang: "))

    # menghitung luas layang layang
    luas = 0.5*d1*d2

   

    # menampilkan hasil
    print(F"Luas layang layang: {luas}")
    

if __name__ == "__main__":
    layang_layang()
    
def belah_ketupat():
    # menampilkan judul program
    print("=== Program Menghitung Luas belah ketupat===")

    # meminta input sisi dari pengguna
    d1 = float(input("Masukkan diagonal belah ketupat: "))
    d2 = float(input("masukkan diagonal belah ketupat: "))

    # menghitung luas belah ketupat
    luas =0.5*d1*d2

    

    # menampilkan hasil
    print(F"Luas jajar genjang: {luas}")
   

if __name__ == "__main__":
    belah_ketupat()

def segitiga():
    # menampilkan judul program
    print("=== Program Menghitung Luas segitiga ===")

    # meminta input sisi dari pengguna
    t = float(input("Masukkan tinggi segitiga: "))
    a = float(input("masukkan sisi sisi segitiga: "))
   

    # menghitung luas segitiga
    luas = 0.5*a*t

    
    # menampilkan hasil
    print(F"Luas segitiga: {luas}")


if __name__ == "__main__":
    segitiga()

def lingkaran():
    # menampilkan judul program
    print("=== Program Menghitung Luas lingkaran===")

    # meminta input sisi dari pengguna
    PHI = 3.14
    r = float(input("masukkan jari jari lingkaran: "))

    # menghitung luas lingkaran
    luas = PHI * r *r
    # luas = 3.14 * r *r

    
    # menampilkan hasil
    print(F"Luas lingkaran: {luas}")


if __name__ == "__main__":
    lingkaran() 