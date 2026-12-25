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