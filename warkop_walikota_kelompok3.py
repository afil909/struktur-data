# ==============================================================================
# MODUL 1 & MODUL 3 BAGIAN A — ANGGOTA 1
# Modul 1  : Katalog Menu & Stok via Circular Singly Linked List
# Modul 3A : Fitur Undo Item via Stack Manual
# ==============================================================================

class Anggota1MenuNode:
    """Node Circular Singly Linked List untuk menyimpan data satu item menu."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class Anggota1MenuLinkedList:
    """
    [KHUSUS KELOMPOK 3]
    Circular Singly Linked List manual (pointer next node terakhir menunjuk kembali ke head).
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.anggota1_inisialisasi_menu_awal()

    def anggota1_inisialisasi_menu_awal(self):
        """Memuat 4 data master menu awal ke dalam Circular Singly Linked List."""
        self.anggota1_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
        self.anggota1_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
        self.anggota1_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
        self.anggota1_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    def anggota1_cari_menu(self, kode):
        """Mencari node menu pada Circular Singly Linked List dengan kondisi berhenti di head."""
        if self.head is None:
            return None
        curr = self.head
        while True:
            if curr.kode == kode:
                return curr
            curr = curr.next
            if curr == self.head:
                break
        return None

    def anggota1_tambah_menu(self, kode, nama, kategori, harga, stok):
        """Menambahkan node baru ke Circular Singly Linked List dan menjaga tail.next == head."""
        if self.anggota1_cari_menu(kode) is not None:
            return False
        node_baru = Anggota1MenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            node_baru.next = self.head
        else:
            node_baru.next = self.head
            self.tail.next = node_baru
            self.tail = node_baru
        return True

    def anggota1_kurangi_stok(self, kode, jumlah):
        """Mengurangi stok menu secara real-time saat kasir memasukkan item."""
        node = self.anggota1_cari_menu(kode)
        if node is None or jumlah <= 0 or node.stok < jumlah:
            return False
        node.stok -= jumlah
        return True

    def anggota1_kembalikan_stok(self, kode, jumlah):
        """Mengembalikan stok menu saat item dibatalkan (Undo / batal pesan)."""
        node = self.anggota1_cari_menu(kode)
        if node is None or jumlah <= 0:
            return False
        node.stok += jumlah
        return True

    def anggota1_hitung_jumlah_menu(self):
        """Menghitung jumlah node dalam Circular Singly Linked List."""
        if self.head is None:
            return 0
        hitung = 0
        curr = self.head
        while True:
            hitung += 1
            curr = curr.next
            if curr == self.head:
                break
        return hitung

    def anggota1_tampilkan_tautan_circular(self):
        """Memperlihatkan rantai tautan melingkar dari head -> ... -> tail -> head."""
        print("\n--- VISUALISASI RANTAI CIRCULAR LINKED LIST ---")
        if self.head is None:
            print("(List kosong)")
            return
        curr = self.head
        rantai = ""
        while True:
            rantai += f"[{curr.kode}: {curr.nama}] -> "
            curr = curr.next
            if curr == self.head:
                break
        rantai += f"(Kembali ke HEAD: [{self.head.kode}: {self.head.nama}])"
        print(rantai)
        print(f"Verifikasi pointer: tail.next == head -> {self.tail.next == self.head}")

    def anggota1_tampilkan_katalog(self):
        """Menampilkan seluruh katalog menu pada Circular Singly Linked List."""
        print("\n" + "=" * 72)
        print("KATALOG MENU WARKOP WALIKOTA (CIRCULAR SINGLY LINKED LIST - KELOMPOK 3)")
        print("=" * 72)
        if self.head is None:
            print("(Katalog menu kosong)")
            print("=" * 72)
            return
        print(f"{'Kode':<6} {'Nama Menu':<26} {'Kategori':<10} {'Harga':<14} {'Stok':<6}")
        print("-" * 72)
        curr = self.head
        while True:
            status_stok = f"{curr.stok} porsi" if curr.stok > 0 else "HABIS (0)"
            print(
                f"{curr.kode:<6} {curr.nama:<26} {curr.kategori:<10} "
                f"{format_rupiah(curr.harga):<14} {status_stok:<6}"
            )
            curr = curr.next
            if curr == self.head:
                break
        print("-" * 72)
        print(f"Tautan Circular: tail ([{self.tail.kode}]).next -> head ([{self.tail.next.kode}])")
        print("=" * 72)


class Anggota1UndoNode:
    """Node Stack manual untuk menyimpan satu baris item pesanan yang diinput."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class Anggota1UndoStack:
    """Stack manual (LIFO) berbasis pointer top untuk fitur Undo item kasir."""

    def __init__(self):
        self.top = None
        self.size = 0

    def anggota1_is_empty(self):
        """Memeriksa apakah stack keranjang kosong."""
        return self.top is None

    def anggota1_push_item(self, katalog, kode_menu, jumlah):
        """
        Memvalidasi stok, mengurangi stok di katalog secara real-time,
        lalu mendorong item ke puncak Stack (push).
        """
        menu = katalog.anggota1_cari_menu(kode_menu)
        if menu is None:
            return False, "Kode menu tidak ditemukan."
        if jumlah <= 0:
            return False, "Jumlah porsi harus lebih dari 0."
        if menu.stok < jumlah:
            return False, f"Stok tidak cukup. Sisa stok {menu.nama}: {menu.stok} porsi."
        if not katalog.anggota1_kurangi_stok(kode_menu, jumlah):
            return False, "Gagal mengurangi stok menu."
        node_baru = Anggota1UndoNode(
            menu.kode, menu.nama, menu.kategori, menu.harga, jumlah
        )
        node_baru.next = self.top
        self.top = node_baru
        self.size += 1
        return True, (
            f"Berhasil tambah: {menu.nama} x{jumlah} "
            f"({format_rupiah(node_baru.subtotal)})."
        )

    def anggota1_pop_undo(self, katalog):
        """
        Mengeluarkan item terakhir dari puncak Stack (pop) dan
        mengembalikan stoknya ke katalog menu.
        """
        if self.top is None:
            return None
        node_keluar = self.top
        self.top = self.top.next
        node_keluar.next = None
        self.size -= 1
        katalog.anggota1_kembalikan_stok(node_keluar.kode_menu, node_keluar.jumlah)
        return node_keluar

    def anggota1_hitung_total_harga(self):
        """Menghitung total harga seluruh item di dalam stack keranjang."""
        total = 0
        curr = self.top
        while curr is not None:
            total += curr.subtotal
            curr = curr.next
        return total

    def anggota1_hitung_total_porsi(self):
        """Menghitung total porsi seluruh item di dalam stack keranjang."""
        total_porsi = 0
        curr = self.top
        while curr is not None:
            total_porsi += curr.jumlah
            curr = curr.next
        return total_porsi

    def anggota1_tampilkan_keranjang(self):
        """Menampilkan isi stack keranjang dari puncak (item terbaru) ke bawah."""
        print("\n--- KERANJANG PESANAN AKTIF (STACK TOP -> BOTTOM) ---")
        if self.top is None:
            print("(Keranjang masih kosong)")
            return
        curr = self.top
        urutan = 1
        while curr is not None:
            label_top = " <-- TOP (akan di-Undo jika pilih Undo)" if urutan == 1 else ""
            print(
                f"{urutan}. [{curr.kode_menu}] {curr.nama_menu} ({curr.kategori}) "
                f"x{curr.jumlah} = {format_rupiah(curr.subtotal)}{label_top}"
            )
            curr = curr.next
            urutan += 1
        print(
            f"Total Porsi: {self.anggota1_hitung_total_porsi()} | "
            f"Total Tagihan: {format_rupiah(self.anggota1_hitung_total_harga())}"
        )

    def anggota1_ekspor_dan_kosongkan(self):
        """
        Mengonversi isi Stack menjadi Singly Linked List Anggota2ItemNode
        dalam urutan input asli, lalu mengosongkan stack.
        """
        head_item = None
        while self.top is not None:
            node_stack = self.top
            self.top = self.top.next
            node_stack.next = None
            item_baru = Anggota2ItemNode(
                node_stack.kode_menu,
                node_stack.nama_menu,
                node_stack.kategori,
                node_stack.harga_satuan,
                node_stack.jumlah,
            )
            item_baru.next = head_item
            head_item = item_baru
        self.size = 0
        return head_item

