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