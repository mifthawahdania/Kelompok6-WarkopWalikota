class MifthaMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class MifthaMenuLinkedList:
    def __init__(self):
        self.head = None

    def miftha_tambah_menu(self, kode, nama, kategori, harga, stok):
        node_baru = MifthaMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = node_baru

    def miftha_cari_menu(self, kode):
        curr = self.head
        while curr is not None:
            if curr.kode == kode:
                return curr
            curr = curr.next
        return None

    def miftha_tampilkan_katalog(self):
        print("\n================ KATALOG MENU WARKOP WALIKOTA ================")
        if self.head is None:
            print("Katalog menu kosong.")
            return
        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Harga':<12} | {'Stok'}")
        print("-" * 74)
        curr = self.head
        while curr is not None:
            print(f"{curr.kode:<6} | {curr.nama:<26} | {curr.kategori:<10} | Rp {curr.harga:<9,} | {curr.stok} porsi")
            curr = curr.next
        print("-" * 74)

    def miftha_kurangi_stok(self, kode, jumlah):
        menu = self.miftha_cari_menu(kode)
        if menu is None:
            return False, "Kode menu tidak ditemukan."
        if jumlah <= 0:
            return False, "Jumlah pesanan harus lebih dari 0."
        if menu.stok < jumlah:
            return False, f"Stok tidak cukup! Sisa stok {menu.nama}: {menu.stok} porsi."
        menu.stok -= jumlah
        return True, menu

    def miftha_kembalikan_stok(self, kode, jumlah):
        menu = self.miftha_cari_menu(kode)
        if menu is not None:
            menu.stok += jumlah

    def miftha_total_aset(self):
        total = 0
        curr = self.head
        while curr is not None:
            total += curr.harga * curr.stok
            curr = curr.next
        return total

class MifthaUndoNode:
    def __init__(self, kode, nama, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.harga = harga
        self.jumlah = jumlah
        self.subtotal = harga * jumlah
        self.next = None


class MifthaUndoStack:
    def __init__(self):
        self.top = None

    def miftha_is_empty(self):
        return self.top is None

    def miftha_push(self, kode, nama, harga, jumlah):
        node_baru = MifthaUndoNode(kode, nama, harga, jumlah)
        node_baru.next = self.top
        self.top = node_baru

    def miftha_pop(self):
        if self.top is None:
            return None
        node_hapus = self.top
        self.top = self.top.next
        node_hapus.next = None
        return node_hapus

    def miftha_tampilkan_keranjang(self):
        if self.top is None:
            print("  [Keranjang masih kosong]")
            return
        print("  --- Isi Keranjang (Item Terakhir di Paling Atas) ---")
        curr = self.top
        while curr is not None:
            print(f"  - {curr.nama} x{curr.jumlah} = Rp {curr.subtotal:,}")
            curr = curr.next

def miftha_demo_output():
    print("\n--- [OUTPUT MIFTHA - MODUL 1: SLL KATALOG & TOTAL ASET] ---")
    katalog = MifthaMenuLinkedList()
    katalog.miftha_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog.miftha_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog.miftha_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog.miftha_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
    katalog.miftha_tampilkan_katalog()
    print(f"Total Nilai Aset Awal Seluruh Stok : Rp {katalog.miftha_total_aset():,}")

    print("\n--- [OUTPUT MIFTHA - MODUL 3A: STACK UNDO] ---")
    keranjang = MifthaUndoStack()
    ok1, m1 = katalog.miftha_kurangi_stok(104, 3)
    if ok1:
        keranjang.miftha_push(m1.kode, m1.nama, m1.harga, 3)
        print(f">> Push ke Stack: {m1.nama} x3")
    ok2, m2 = katalog.miftha_kurangi_stok(101, 1)
    if ok2:
        keranjang.miftha_push(m2.kode, m2.nama, m2.harga, 1)
        print(f">> Push ke Stack: {m2.nama} x1")
    keranjang.miftha_tampilkan_keranjang()
    batal = keranjang.miftha_pop()
    if batal is not None:
        katalog.miftha_kembalikan_stok(batal.kode, batal.jumlah)
        print(f">> UNDO (Pop) berhasil: {batal.nama} x{batal.jumlah} dikembalikan ke stok.")
    keranjang.miftha_tampilkan_keranjang()
    print(f"Sisa stok Jalangkote: {katalog.miftha_cari_menu(101).stok} porsi | Kopi Susu: {katalog.miftha_cari_menu(104).stok} porsi")

class RahmaniaAntreanNode:
    def __init__(self, no_pesanan, nama_pelanggan, rincian, total_item, total_bayar):
        self.no_pesanan = no_pesanan
        self.nama_pelanggan = nama_pelanggan
        self.rincian = rincian
        self.total_item = total_item
        self.total_bayar = total_bayar
        self.prev = None
        self.next = None


class RahmaniaDapurDeque:
    def __init__(self):
        self.head = None
        self.tail = None
        # [LIVE-EDIT NABILA]: Ubah angka 2 menjadi 4
        self.batas_prioritas = 2

    def rahmania_enqueue(self, no_pesanan, nama_pelanggan, rincian, total_item, total_bayar):
        node_baru = RahmaniaAntreanNode(no_pesanan, nama_pelanggan, rincian, total_item, total_bayar)
        if total_item <= self.batas_prioritas:
            self.rahmania_enqueue_depan(node_baru)
            return f"DEPAN (Jalur Cepat <= {self.batas_prioritas} item)"
        else:
            self.rahmania_enqueue_belakang(node_baru)
            return f"BELAKANG (Antrean Reguler > {self.batas_prioritas} item)"

    def rahmania_enqueue_depan(self, node_baru):
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.next = self.head
            self.head.prev = node_baru
            self.head = node_baru

    def rahmania_enqueue_belakang(self, node_baru):
        if self.tail is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            node_baru.prev = self.tail
            self.tail = node_baru

    def rahmania_dequeue(self):
        if self.head is None:
            return None
        node_diproses = self.head
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        node_diproses.next = None
        return node_diproses

    def rahmania_peek(self):
        return self.head

    def rahmania_tampilkan_antrean(self):
        print("\n================ ANTREAN DAPUR (DEQUE) ================")
        if self.head is None:
            print("Antrean dapur sedang kosong.")
            return
        curr = self.head
        urutan = 1
        while curr is not None:
            label = f"PRIORITAS <={self.batas_prioritas}" if curr.total_item <= self.batas_prioritas else f"REGULER >{self.batas_prioritas}"
            print(f"{urutan}. [#{curr.no_pesanan}] {curr.nama_pelanggan} ({curr.total_item} item - {label})")
            print(f"   Pesanan: {curr.rincian} | Total: Rp {curr.total_bayar:,}")
            curr = curr.next
            urutan += 1
        print("=======================================================")

class RahmaniaStrukNode:
    def __init__(self, no_pesanan, nama_pelanggan, rincian, total_item, total_bayar):
        self.no_pesanan = no_pesanan
        self.nama_pelanggan = nama_pelanggan
        self.rincian = rincian
        self.total_item = total_item
        self.total_bayar = total_bayar
        self.prev = None
        self.next = None


class RahmaniaStrukDLL:
    def __init__(self):
        self.head = None
        self.tail = None

    def rahmania_tambah_struk(self, no_pesanan, nama_pelanggan, rincian, total_item, total_bayar):
        node_baru = RahmaniaStrukNode(no_pesanan, nama_pelanggan, rincian, total_item, total_bayar)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            node_baru.prev = self.tail
            self.tail = node_baru

    def rahmania_navigasi_struk(self):
        if self.head is None:
            print("\nBelum ada riwayat struk transaksi.")
            return

        curr = self.head
        while True:
            print("\n---------------- RIWAYAT STRUK LUNAS ----------------")
            print(f"No Pesanan : #{curr.no_pesanan}")
            print(f"Pelanggan  : {curr.nama_pelanggan}")
            print(f"Rincian    : {curr.rincian}")
            print(f"Total Item : {curr.total_item} porsi")
            print(f"Total Bayar: Rp {curr.total_bayar:,}")
            print("-----------------------------------------------------")
            status_prev = "Ada" if curr.prev is not None else "Awal"
            status_next = "Ada" if curr.next is not None else "Akhir"
            print(f"Navigasi: [P] Mundur ({status_prev}) | [N] Maju ({status_next}) | [K] Keluar")

            pilihan = input("Pilih navigasi (P/N/K): ").strip().upper()
            if pilihan == "N":
                if curr.next is not None:
                    curr = curr.next
                else:
                    print(">> Sudah berada di struk paling terakhir.")
            elif pilihan == "P":
                if curr.prev is not None:
                    curr = curr.prev
                else:
                    print(">> Sudah berada di struk paling pertama.")
            elif pilihan == "K":
                break
            else:
                print(">> Pilihan tidak valid.")

def rahmania_demo_output():
    print("\n--- [OUTPUT RAHMANIA - MODUL 2: DEQUE ANTREAN DAPUR] ---")
    dapur = RahmaniaDapurDeque()
    pos1 = dapur.rahmania_enqueue(1, "Budi", "Kopi Susu Gula Aren (x3)", 3, 45000)
    print(f"[MASUK] Pesanan #1 Budi (3 item) -> {pos1}")
    pos2 = dapur.rahmania_enqueue(2, "Sari", "Es Teh Tarik (x1)", 1, 12000)
    print(f"[MASUK] Pesanan #2 Sari (1 item) -> {pos2}")
    dapur.rahmania_tampilkan_antrean()
    depan = dapur.rahmania_peek()
    print(f"Hasil PEEK (Antrean Terdepan): #{depan.no_pesanan} - {depan.nama_pelanggan} ({depan.total_item} item)")
    selesai = dapur.rahmania_dequeue()
    print(f"[DEQUEUE SELESAI] Pesanan #{selesai.no_pesanan} a.n {selesai.nama_pelanggan} sudah disajikan!")
    dapur.rahmania_tampilkan_antrean()

    print("\n--- [OUTPUT RAHMANIA - MODUL 3B: DLL RIWAYAT STRUK] ---")
    riwayat = RahmaniaStrukDLL()
    riwayat.rahmania_tambah_struk(1, "Budi", "Kopi Susu Gula Aren (x3)", 3, 45000)
    riwayat.rahmania_tambah_struk(2, "Sari", "Es Teh Tarik (x1)", 1, 12000)
    riwayat.rahmania_tambah_struk(3, "Andi", "Pisang Epe Cokelat Keju (x3)", 3, 54000)
    curr = riwayat.head
    print(f"[AWAL / HEAD        ] Struk #{curr.no_pesanan} | {curr.nama_pelanggan} | Rp {curr.total_bayar:,}")
    curr = curr.next
    print(f"[MAJU -> curr.next  ] Struk #{curr.no_pesanan} | {curr.nama_pelanggan} | Rp {curr.total_bayar:,}")
    curr = curr.next
    print(f"[MAJU -> curr.next  ] Struk #{curr.no_pesanan} | {curr.nama_pelanggan} | Rp {curr.total_bayar:,}")
    curr = curr.prev
    print(f"[MUNDUR -> curr.prev] Struk #{curr.no_pesanan} | {curr.nama_pelanggan} | Rp {curr.total_bayar:,}")

class NabilaShellSorter:
    def nabila_konversi_ke_array(self, head):
        arr = []
        curr = head
        while curr is not None:
            arr.append(curr)
            curr = curr.next
        return arr

    def nabila_shell_sort_menu_harga(self, head_menu):
        arr = self.nabila_konversi_ke_array(head_menu)
        n = len(arr)
        gap = n // 2

        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                # [LIVE-EDIT MIFTHA]: Ubah tanda '>' menjadi '<' (Harga Termahal)
                while j >= gap and arr[j - gap].harga > temp.harga:
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2

        return arr

    def nabila_tampilkan_menu_terurut(self, head_menu):
        hasil = self.nabila_shell_sort_menu_harga(head_menu)
        print("\n========== MENU URUT HARGA TERMURAH (SHELL SORT) ==========")
        if len(hasil) == 0:
            print("Menu kosong.")
            return
        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Harga':<12} | {'Stok'}")
        print("-" * 74)
        for item in hasil:
            print(f"{item.kode:<6} | {item.nama:<26} | {item.kategori:<10} | Rp {item.harga:<9,} | {item.stok} porsi")
        print("-" * 74)

    def nabila_shell_sort_struk_omzet(self, head_struk):
        arr = self.nabila_konversi_ke_array(head_struk)
        n = len(arr)
        gap = n // 2

        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                while j >= gap and arr[j - gap].total_bayar < temp.total_bayar:
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2

        return arr

    def nabila_tutup_kasir_simpan(self, struk_dll, menu_sll):
        hasil_urut = self.nabila_shell_sort_struk_omzet(struk_dll.head)
        total_omzet = 0
        for s in hasil_urut:
            total_omzet += s.total_bayar

        nilai_aset_sisa = menu_sll.miftha_total_aset()
        nama_file = "laporan_warkop_walikota.txt"

        with open(nama_file, "w") as f:
            f.write("==============================================================\n")
            f.write("         LAPORAN TUTUP KASIR - WARKOP WALIKOTA (KEL 6)        \n")
            f.write("         DIURUTKAN BERDASARKAN OMZET TERBESAR (SHELL SORT)    \n")
            f.write("==============================================================\n\n")

            if len(hasil_urut) == 0:
                f.write("Belum ada transaksi yang tercatat hari ini.\n")
            else:
                peringkat = 1
                for s in hasil_urut:
                    f.write(f"{peringkat}. Struk #{s.no_pesanan} | Pelanggan: {s.nama_pelanggan}\n")
                    f.write(f"   Pesanan : {s.rincian} ({s.total_item} porsi)\n")
                    f.write(f"   Omzet   : Rp {s.total_bayar:,}\n\n")
                    peringkat += 1

            f.write("--------------------------------------------------------------\n")
            f.write(f"TOTAL OMZET HARI INI      : Rp {total_omzet:,}\n")
            f.write(f"TOTAL NILAI ASET STOK SISA: Rp {nilai_aset_sisa:,}\n")
            f.write("==============================================================\n")

        print(f"\n[BERHASIL] Kasir ditutup. Laporan tersimpan ke '{nama_file}'.")
        print(f"Total Omzet Hari Ini       : Rp {total_omzet:,}")
        print(f"Total Nilai Aset Stok Sisa : Rp {nilai_aset_sisa:,}")

def nabila_jalankan_aplikasi():
    katalog = MifthaMenuLinkedList()
    dapur = RahmaniaDapurDeque()
    riwayat_struk = RahmaniaStrukDLL()
    sorter = NabilaShellSorter()

    katalog.miftha_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog.miftha_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog.miftha_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog.miftha_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    nomor_pesanan = 1

    while True:
        print("\n================ WARKOP WALIKOTA (KELOMPOK 6) ================")
        print("1. Lihat Katalog Menu & Total Nilai Aset Stok (Modul 1)")
        print("2. Buat Pesanan Baru + Fitur Undo Stack (Modul 1 & 3A)")
        print("3. Lihat Antrean Dapur / Peek (Modul 2 - Deque)")
        print("4. Proses / Sajikan Pesanan Terdepan (Modul 2 - Dequeue)")
        print("5. Navigasi Riwayat Struk Maju/Mundur (Modul 3B - DLL)")
        print("6. Urutkan Menu Harga Termurah (Modul 4 - Shell Sort)")
        print("7. TUTUP KASIR & Simpan Laporan Omzet (Modul 4 - File I/O)")
        print("==============================================================")

        pilih = input("Pilih menu (1-7): ").strip()

        if pilih == "1":
            katalog.miftha_tampilkan_katalog()
            aset = katalog.miftha_total_aset()
            print(f"Total Nilai Aset Seluruh Stok: Rp {aset:,}")

        elif pilih == "2":
            nama_pelanggan = input("\nNama Pelanggan: ").strip()
            if nama_pelanggan == "":
                nama_pelanggan = "Pelanggan Umum"

            keranjang = MifthaUndoStack()

            while True:
                katalog.miftha_tampilkan_katalog()
                keranjang.miftha_tampilkan_keranjang()
                print("\nOpsi Transaksi: [1] Tambah Item | [2] Undo Item Terakhir | [3] Bayar & Kirim ke Dapur | [4] Batal")
                sub = input("Pilih aksi: ").strip()

                if sub == "1":
                    try:
                        kode_in = int(input("Masukkan Kode Menu: "))
                        qty_in = int(input("Masukkan Jumlah Porsi: "))
                    except ValueError:
                        print(">> Input harus berupa angka!")
                        continue

                    sukses, hasil = katalog.miftha_kurangi_stok(kode_in, qty_in)
                    if sukses:
                        keranjang.miftha_push(hasil.kode, hasil.nama, hasil.harga, qty_in)
                        print(f">> Ditambahkan: {hasil.nama} x{qty_in}")
                    else:
                        print(f">> Gagal: {hasil}")

                elif sub == "2":
                    item_batal = keranjang.miftha_pop()
                    if item_batal is None:
                        print(">> Keranjang kosong, tidak ada item untuk di-Undo.")
                    else:
                        katalog.miftha_kembalikan_stok(item_batal.kode, item_batal.jumlah)
                        print(f">> UNDO berhasil: {item_batal.nama} x{item_batal.jumlah} dikembalikan ke stok.")

                elif sub == "3":
                    if keranjang.miftha_is_empty():
                        print(">> Keranjang masih kosong, belum bisa dibayar.")
                        continue

                    total_item = 0
                    total_bayar = 0
                    rincian = ""

                    while not keranjang.miftha_is_empty():
                        item = keranjang.miftha_pop()
                        total_item += item.jumlah
                        total_bayar += item.subtotal
                        teks_item = f"{item.nama} (x{item.jumlah})"
                        if rincian == "":
                            rincian = teks_item
                        else:
                            rincian = teks_item + ", " + rincian

                    posisi = dapur.rahmania_enqueue(nomor_pesanan, nama_pelanggan, rincian, total_item, total_bayar)
                    riwayat_struk.rahmania_tambah_struk(nomor_pesanan, nama_pelanggan, rincian, total_item, total_bayar)

                    print(f"\n[LUNAS] Pesanan #{nomor_pesanan} a.n {nama_pelanggan} (Total: Rp {total_bayar:,})")
                    print(f"Masuk Antrean Dapur lewat: {posisi}")
                    nomor_pesanan += 1
                    break

                elif sub == "4":
                    while not keranjang.miftha_is_empty():
                        item = keranjang.miftha_pop()
                        katalog.miftha_kembalikan_stok(item.kode, item.jumlah)
                    print(">> Pesanan dibatalkan, seluruh stok dikembalikan.")
                    break
                else:
                    print(">> Opsi tidak dikenal.")

        elif pilih == "3":
            dapur.rahmania_tampilkan_antrean()
            depan = dapur.rahmania_peek()
            if depan is not None:
                print(f"Pesanan Paling Depan (PEEK): #{depan.no_pesanan} - {depan.nama_pelanggan} ({depan.total_item} item)")

        elif pilih == "4":
            selesai = dapur.rahmania_dequeue()
            if selesai is None:
                print("\nAntrean dapur kosong, tidak ada pesanan yang bisa diproses.")
            else:
                print(f"\n[SELESAI DIMASAK] Pesanan #{selesai.no_pesanan} a.n {selesai.nama_pelanggan} ({selesai.rincian}) sudah disajikan!")

        elif pilih == "5":
            riwayat_struk.rahmania_navigasi_struk()

        elif pilih == "6":
            sorter.nabila_tampilkan_menu_terurut(katalog.head)

        elif pilih == "7":
            sorter.nabila_tutup_kasir_simpan(riwayat_struk, katalog)
            break

        else:
            print(">> Pilihan tidak valid, masukkan angka 1 sampai 7.")    

def nabila_demo_output():
    print("\n--- [OUTPUT NABILA - MODUL 4: SHELL SORT HARGA TERMURAH] ---")
    katalog_nabila = MifthaMenuLinkedList()
    katalog_nabila.miftha_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog_nabila.miftha_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog_nabila.miftha_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog_nabila.miftha_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
    sorter = NabilaShellSorter()
    sorter.nabila_tampilkan_menu_terurut(katalog_nabila.head)

    print("\n--- [OUTPUT NABILA - MODUL 4: SHELL SORT OMZET & FILE TXT] ---")
    katalog_sisa = MifthaMenuLinkedList()
    katalog_sisa.miftha_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 7)
    katalog_sisa.miftha_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 7)
    katalog_sisa.miftha_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 2)
    katalog_sisa.miftha_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)
    riwayat_uji = RahmaniaStrukDLL()
    riwayat_uji.rahmania_tambah_struk(1, "Budi", "Kopi Susu Gula Aren (x3)", 3, 45000)
    riwayat_uji.rahmania_tambah_struk(2, "Sari", "Es Teh Tarik (x1)", 1, 12000)
    riwayat_uji.rahmania_tambah_struk(3, "Andi", "Pisang Epe Cokelat Keju (x3)", 3, 54000)
    sorter.nabila_tutup_kasir_simpan(riwayat_uji, katalog_sisa)


if __name__ == "__main__":
    miftha_demo_output()
    rahmania_demo_output()
    nabila_demo_output()