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