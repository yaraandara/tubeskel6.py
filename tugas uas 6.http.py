import csv
import io
import socketserver
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler

PORT = 8000

HTML_CONTENT = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Portal Bengkel Wededed</title>
  <style>
    :root {
      --bg-page: #f2fdf5;
      --bg-card: #ffffff;
      --bg-soft: #e3f9eb;
      --accent: #22c55e;
      --accent-dark: #15803d;
      --accent-soft: #bbf7d0;
      --text-main: #12301d;
      --text-muted: #4b6b57;
      --border: #c7eed5;
      --danger: #dc2626;
      --shadow: 0 10px 26px rgba(21, 128, 61, 0.08);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
    }

    body {
      background-color: var(--bg-page);
      color: var(--text-main);
      min-height: 100vh;
    }

    .login-wrapper {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }

    .login-card {
      width: 100%;
      max-width: 410px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 28px;
      box-shadow: var(--shadow);
    }

    .brand-header {
      text-align: center;
      margin-bottom: 20px;
    }

    .brand-badge {
      display: inline-block;
      background: var(--bg-soft);
      color: var(--accent-dark);
      border: 1px solid var(--accent-soft);
      padding: 4px 12px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 8px;
    }

    .brand-header h1 {
      font-size: 24px;
    }

    .brand-header p {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 4px;
    }

    .role-tabs {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      background: var(--bg-soft);
      padding: 5px;
      border-radius: 12px;
      margin-bottom: 16px;
    }

    .role-tab {
      border: none;
      background: transparent;
      padding: 10px;
      border-radius: 9px;
      font-weight: 600;
      font-size: 14px;
      color: var(--text-muted);
      cursor: pointer;
    }

    .role-tab.active {
      background: var(--bg-card);
      color: var(--accent-dark);
      box-shadow: 0 2px 6px rgba(21, 128, 61, 0.12);
    }

    .form-group {
      margin-bottom: 13px;
    }

    label {
      display: block;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 5px;
    }

    input, select {
      width: 100%;
      padding: 10px 12px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 14px;
      background: #ffffff;
      color: var(--text-main);
    }

    input:focus, select:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.15);
    }

    .btn {
      border: none;
      border-radius: 10px;
      padding: 10px 15px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }

    .btn-primary {
      background: var(--accent);
      color: #ffffff;
    }

    .btn-primary:hover {
      background: var(--accent-dark);
    }

    .btn-full {
      width: 100%;
    }

    .btn-outline {
      background: #ffffff;
      color: var(--accent-dark);
      border: 1px solid var(--border);
    }

    .btn-outline:hover {
      background: var(--bg-soft);
    }

    .btn-danger {
      background: #fee2e2;
      color: var(--danger);
      padding: 6px 10px;
      font-size: 12px;
    }

    .error-msg {
      color: var(--danger);
      background: #fef2f2;
      border: 1px solid #fecaca;
      padding: 9px 12px;
      border-radius: 8px;
      font-size: 13px;
      margin-bottom: 14px;
      display: none;
    }

    .dashboard {
      display: none;
      max-width: 1220px;
      margin: 0 auto;
      padding: 22px 18px 52px;
    }

    .topbar {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 16px 22px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: var(--shadow);
      margin-bottom: 20px;
    }

    .topbar-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }

    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 14px;
      margin-bottom: 20px;
    }

    .stat-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 16px;
      box-shadow: var(--shadow);
    }

    .stat-card span {
      font-size: 12px;
      color: var(--text-muted);
      font-weight: 600;
    }

    .stat-card strong {
      display: block;
      font-size: 20px;
      color: var(--accent-dark);
      margin-top: 5px;
    }

    .panel-grid {
      display: grid;
      grid-template-columns: 1.05fr 1.25fr;
      gap: 18px;
      margin-bottom: 20px;
    }

    @media (max-width: 900px) {
      .panel-grid {
        grid-template-columns: 1fr;
      }
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 18px;
      box-shadow: var(--shadow);
      margin-bottom: 18px;
    }

    .card h3 {
      font-size: 16px;
      margin-bottom: 12px;
      color: var(--text-main);
    }

    .row-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }

    .row-3 {
      display: grid;
      grid-template-columns: 1.4fr 0.8fr auto;
      gap: 10px;
      margin-bottom: 12px;
    }

    @media (max-width: 640px) {
      .row-2, .row-3 {
        grid-template-columns: 1fr;
      }
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
    }

    th, td {
      text-align: left;
      padding: 9px 8px;
      border-bottom: 1px solid var(--border);
    }

    th {
      background: var(--bg-soft);
      color: var(--accent-dark);
      font-weight: 700;
    }

    .total-box {
      margin-top: 12px;
      padding: 12px 14px;
      background: var(--bg-soft);
      border-radius: 10px;
      display: flex;
      justify-content: space-between;
      font-weight: 700;
      font-size: 15px;
      color: var(--accent-dark);
    }

    .struk-box {
      margin-top: 14px;
      padding: 14px;
      background: #f7fff9;
      border: 1px solid var(--accent);
      border-radius: 12px;
      font-size: 13px;
      line-height: 1.55;
      display: none;
    }

    .ascii-box {
      background: #f5fef8;
      border: 1px solid var(--accent-soft);
      border-radius: 10px;
      padding: 12px;
      font-family: Consolas, "Courier New", monospace;
      font-size: 13px;
      line-height: 1.45;
      white-space: pre-wrap;
      margin-bottom: 10px;
      color: var(--text-main);
    }

    .sim-result {
      background: var(--bg-soft);
      border-radius: 10px;
      padding: 12px;
      font-size: 13px;
      line-height: 1.55;
      margin-top: 10px;
    }
  </style>
</head>
<body>
  <!-- LOGIN -->
  <section class="login-wrapper" id="loginSection">
    <div class="login-card">
      <div class="brand-header">
        <div class="brand-badge">PORTAL RESMI</div>
        <h1>Bengkel Wededed</h1>
        <p>Masuk ke sistem Kasir atau Admin</p>
      </div>

      <div class="role-tabs">
        <button type="button" class="role-tab active" data-role="kasir" onclick="pilihRole('kasir')">Kasir</button>
        <button type="button" class="role-tab" data-role="admin" onclick="pilihRole('admin')">Admin</button>
      </div>

      <div class="error-msg" id="errorMsg">Username atau sandi salah.</div>

      <form id="loginForm" onsubmit="prosesLogin(event)">
        <div class="form-group">
          <label for="username">Username</label>
          <input type="text" id="username" required autocomplete="off" />
        </div>
        <div class="form-group">
          <label for="password">Sandi</label>
          <input type="password" id="password" required autocomplete="off" />
        </div>
        <button type="submit" class="btn btn-primary btn-full">Masuk</button>
      </form>
    </div>
  </section>

  <!-- DASHBOARD KASIR -->
  <section class="dashboard" id="kasirDashboard">
    <div class="topbar">
      <div>
        <h2>Bengkel Wededed — Kasir</h2>
        <p style="font-size:13px;color:var(--text-muted);">Akun aktif: <strong id="labelRoleKasir">Kasir</strong></p>
      </div>
      <div class="topbar-actions">
        <button type="button" class="btn btn-outline" onclick="exportCSV()">Export CSV</button>
        <button type="button" class="btn btn-outline" onclick="logout()">Keluar</button>
      </div>
    </div>

    <div class="panel-grid">
      <div>
        <div class="card">
          <h3>Multi Kendaraan & Progres Servis</h3>
          <div class="form-group">
            <label for="kendaraanKasirSelect">Pilih Kendaraan Pelanggan</label>
            <select id="kendaraanKasirSelect" onchange="renderProgresKasir()"></select>
          </div>
          <div id="asciiProgressKasir"></div>

          <hr style="border:none;border-top:1px solid var(--border);margin:14px 0;" />
          <h3>Tambah Kendaraan Baru</h3>
          <div class="row-2">
            <div class="form-group">
              <label for="nopolBaru">Nomor Polisi</label>
              <input type="text" id="nopolBaru" placeholder="B 1234 XYZ" />
            </div>
            <div class="form-group">
              <label for="motorBaru">Merk & Tipe</label>
              <input type="text" id="motorBaru" placeholder="Honda Beat" />
            </div>
          </div>
          <div class="row-2">
            <div class="form-group">
              <label for="kmBaru">KM Saat Ini</label>
              <input type="number" id="kmBaru" min="0" placeholder="17000" />
            </div>
            <div class="form-group">
              <label for="targetBaru">Target Servis (KM)</label>
              <input type="number" id="targetBaru" min="0" placeholder="17500" />
            </div>
          </div>
          <button type="button" class="btn btn-outline btn-full" onclick="tambahKendaraan()">+ Simpan Kendaraan</button>
        </div>

        <div class="card">
          <h3>Simulasi Biaya Perawatan 1 Tahun</h3>
          <div class="row-2">
            <div class="form-group">
              <label for="kmBulananInput">Estimasi Jarak Tempuh / Bulan (KM)</label>
              <input type="number" id="kmBulananInput" min="100" value="1000" oninput="hitungSimulasiTahun()" />
            </div>
            <div class="form-group">
              <label for="biayaOliInput">Biaya Servis Rutin / Kali (Rp)</label>
              <input type="number" id="biayaOliInput" min="1000" value="75000" oninput="hitungSimulasiTahun()" />
            </div>
          </div>
          <div class="sim-result" id="simulasiHasil"></div>
        </div>
      </div>

      <div>
        <div class="card">
          <h3>Kasir & Transaksi Bengkel</h3>
          <div class="row-2">
            <div class="form-group">
              <label for="pelangganInput">Nama Pelanggan</label>
              <input type="text" id="pelangganInput" placeholder="Contoh: Ahmad" />
            </div>
            <div class="form-group">
              <label for="kmTransaksiInput">Update KM Saat Servis</label>
              <input type="number" id="kmTransaksiInput" min="0" placeholder="Opsional" />
            </div>
          </div>

          <div class="row-3">
            <select id="itemKasirSelect"></select>
            <input type="number" id="qtyKasirInput" min="1" value="1" />
            <button type="button" class="btn btn-primary" onclick="tambahKeKeranjang()">+ Tambah</button>
          </div>

          <table>
            <thead>
              <tr>
                <th>Komponen / Layanan</th>
                <th>Qty</th>
                <th>Subtotal</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody id="keranjangBody"></tbody>
          </table>

          <div class="total-box">
            <span>Total Tagihan</span>
            <span id="totalKeranjangText">Rp0</span>
          </div>

          <div class="form-group" style="margin-top:12px;">
            <label for="bayarTunaiInput">Uang Tunai (Rp)</label>
            <input type="number" id="bayarTunaiInput" min="0" placeholder="Masukkan uang bayar" oninput="updateKembalian()" />
          </div>

          <p style="font-size:14px;margin-bottom:12px;">
            Kembalian: <strong id="kembalianText" style="color:var(--accent-dark);">Rp0</strong>
          </p>

          <button type="button" class="btn btn-primary btn-full" onclick="prosesBayarStruk()">Simpan Transaksi & Munculkan Struk</button>

          <div class="struk-box" id="strukOutput"></div>
        </div>

        <div class="card">
          <h3>Ranking Komponen Paling Sering Diganti</h3>
          <table>
            <thead>
              <tr>
                <th>Peringkat</th>
                <th>Komponen / Layanan</th>
                <th>Jumlah Diganti</th>
              </tr>
            </thead>
            <tbody id="rankingKasirBody"></tbody>
          </table>
        </div>
      </div>
    </div>
  </section>

  <!-- DASHBOARD ADMIN -->
  <section class="dashboard" id="adminDashboard">
    <div class="topbar">
      <div>
        <h2>Bengkel Wededed — Admin</h2>
        <p style="font-size:13px;color:var(--text-muted);">Kelola layanan, kendaraan, prediksi tahunan & laporan</p>
      </div>
      <div class="topbar-actions">
        <button type="button" class="btn btn-outline" onclick="exportCSV()">Export Laporan CSV</button>
        <button type="button" class="btn btn-outline" onclick="logout()">Keluar</button>
      </div>
    </div>

    <div class="stats-grid">
      <div class="stat-card">
        <span>Total Pendapatan Tercatat</span>
        <strong id="adminTotalPendapatan">Rp0</strong>
      </div>
      <div class="stat-card">
        <span>Prediksi Biaya Servis Tahunan</span>
        <strong id="adminPrediksiTahunan">Rp0</strong>
      </div>
      <div class="stat-card">
        <span>Jumlah Kendaraan Terdaftar</span>
        <strong id="adminTotalKendaraan">0</strong>
      </div>
      <div class="stat-card">
        <span>Total Transaksi</span>
        <strong id="adminTotalTrx">0</strong>
      </div>
    </div>

    <div class="panel-grid">
      <div class="card">
        <h3>Tambah Layanan / Komponen</h3>
        <div class="form-group">
          <label for="namaKomponenBaru">Nama Komponen / Layanan</label>
          <input type="text" id="namaKomponenBaru" placeholder="Contoh: Ganti Oli" />
        </div>
        <div class="row-2">
          <div class="form-group">
            <label for="hargaKomponenBaru">Harga (Rp)</label>
            <input type="number" id="hargaKomponenBaru" min="1000" step="1000" placeholder="75000" />
          </div>
          <div class="form-group">
            <label for="intervalKomponenBaru">Interval Servis (KM)</label>
            <input type="number" id="intervalKomponenBaru" min="500" step="500" placeholder="2000" />
          </div>
        </div>
        <button type="button" class="btn btn-primary btn-full" onclick="tambahKomponenAdmin()">Simpan Komponen</button>

        <hr style="border:none;border-top:1px solid var(--border);margin:16px 0;" />
        <h3>Progres Kilometer Kendaraan</h3>
        <div id="asciiProgressAdmin"></div>
      </div>

      <div>
        <div class="card">
          <h3>Daftar Komponen & Layanan</h3>
          <table>
            <thead>
              <tr>
                <th>Komponen</th>
                <th>Interval</th>
                <th>Harga</th>
                <th>Aksi</th>
              </tr>
            </thead>
            <tbody id="adminKomponenBody"></tbody>
          </table>
        </div>

        <div class="card">
          <h3>Ranking Komponen Paling Sering Diganti</h3>
          <table>
            <thead>
              <tr>
                <th>Peringkat</th>
                <th>Komponen</th>
                <th>Frekuensi</th>
              </tr>
            </thead>
            <tbody id="rankingAdminBody"></tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="card">
      <h3>Daftar Multi Kendaraan</h3>
      <table>
        <thead>
          <tr>
            <th>Nopol</th>
            <th>Motor</th>
            <th>Komponen Pantauan</th>
            <th>KM Saat Ini</th>
            <th>Target KM</th>
          </tr>
        </thead>
        <tbody id="adminKendaraanBody"></tbody>
      </table>
    </div>
  </section>

  <script>
    let roleDipilih = "kasir";
    let keranjang = [];

    let komponenList = [
      { id: 1, nama: "Ganti Oli", harga: 75000, interval: 2000, terpakai: 8 },
      { id: 2, nama: "Oli Gardan", harga: 35000, interval: 5000, terpakai: 4 },
      { id: 3, nama: "Tune Up", harga: 150000, interval: 8000, terpakai: 3 },
      { id: 4, nama: "Kampas Rem", harga: 65000, interval: 10000, terpakai: 2 },
      { id: 5, nama: "Ban", harga: 220000, interval: 20000, terpakai: 1 }
    ];

    let kendaraanList = [
      { id: 1, nopol: "B 1234 XYZ", motor: "Honda Beat", komponen: "GANTI OLI", kmSaatIni: 17000, targetKm: 17500 },
      { id: 2, nopol: "T 5678 KWG", motor: "Yamaha NMAX", komponen: "GANTI OLI", kmSaatIni: 11200, targetKm: 12000 }
    ];

    let riwayatTransaksi = [
      { waktu: "09:15", pelanggan: "Budi", nopol: "B 1234 XYZ", items: [{ nama: "Ganti Oli", qty: 1, subtotal: 75000 }], total: 75000, bayar: 100000, kembali: 25000 }
    ];

    function formatRp(n) {
      return "Rp" + Number(n || 0).toLocaleString("id-ID");
    }

    function formatKm(n) {
      return Number(n || 0).toLocaleString("id-ID") + " Km";
    }

    function pilihRole(role) {
      roleDipilih = role;
      document.querySelectorAll(".role-tab").forEach((el) => {
        el.classList.toggle("active", el.dataset.role === role);
      });
      document.getElementById("errorMsg").style.display = "none";
      document.getElementById("loginForm").reset();
    }

    function prosesLogin(e) {
      e.preventDefault();
      const user = document.getElementById("username").value.trim();
      const sandi = document.getElementById("password").value;
      const err = document.getElementById("errorMsg");

      if (user === "wededed" && sandi === "karawang3") {
        err.style.display = "none";
        document.getElementById("loginSection").style.display = "none";
        if (roleDipilih === "kasir") {
          document.getElementById("kasirDashboard").style.display = "block";
          document.getElementById("adminDashboard").style.display = "none";
          document.getElementById("labelRoleKasir").textContent = "Kasir (wededed)";
          renderKasir();
        } else {
          document.getElementById("adminDashboard").style.display = "block";
          document.getElementById("kasirDashboard").style.display = "none";
          renderAdmin();
        }
      } else {
        err.style.display = "block";
      }
    }

    function logout() {
      keranjang = [];
      document.getElementById("loginForm").reset();
      document.getElementById("strukOutput").style.display = "none";
      document.getElementById("kasirDashboard").style.display = "none";
      document.getElementById("adminDashboard").style.display = "none";
      document.getElementById("loginSection").style.display = "flex";
    }

    function buatAsciiProgress(k) {
      const target = Math.max(k.targetKm, 1);
      const awal = Math.max(target - 2000, 0);
      const rentang = Math.max(target - awal, 1);
      const persen = Math.min(Math.max(Math.round(((k.kmSaatIni - awal) / rentang) * 100), 0), 100);
      const terisi = Math.round((persen / 100) * 20);
      const bar = "[" + "#".repeat(terisi) + "-".repeat(20 - terisi) + "]";
      return `${k.komponen}\n\n${bar}\n\n${persen}%\n\nTarget : ${formatKm(k.targetKm)}\nSaat Ini : ${formatKm(k.kmSaatIni)}`;
    }

    function renderKasir() {
      const selKend = document.getElementById("kendaraanKasirSelect");
      selKend.innerHTML = kendaraanList
        .map((k) => `<option value="${k.id}">${k.nopol} — ${k.motor} (${formatKm(k.kmSaatIni)})</option>`)
        .join("");

      const selItem = document.getElementById("itemKasirSelect");
      selItem.innerHTML = komponenList
        .map((c) => `<option value="${c.id}">${c.nama} — ${formatRp(c.harga)}</option>`)
        .join("");

      renderProgresKasir();
      renderKeranjang();
      renderRanking("rankingKasirBody");
      hitungSimulasiTahun();
    }

    function renderProgresKasir() {
      const id = Number(document.getElementById("kendaraanKasirSelect").value);
      const k = kendaraanList.find((item) => item.id === id) || kendaraanList[0];
      const box = document.getElementById("asciiProgressKasir");
      if (!k) {
        box.innerHTML = `<div class="ascii-box">Belum ada kendaraan.</div>`;
        return;
      }
      box.innerHTML = `<div class="ascii-box">${buatAsciiProgress(k)}</div>`;
    }

    function tambahKendaraan() {
      const nopol = document.getElementById("nopolBaru").value.trim().toUpperCase();
      const motor = document.getElementById("motorBaru").value.trim();
      const km = Number(document.getElementById("kmBaru").value);
      const target = Number(document.getElementById("targetBaru").value);

      if (!nopol || !motor || isNaN(km) || km < 0 || isNaN(target) || target <= 0) {
        alert("Lengkapi data kendaraan dengan benar.");
        return;
      }

      const nextId = kendaraanList.length ? Math.max(...kendaraanList.map((x) => x.id)) + 1 : 1;
      kendaraanList.push({
        id: nextId,
        nopol,
        motor,
        komponen: "GANTI OLI",
        kmSaatIni: km,
        targetKm: target
      });

      document.getElementById("nopolBaru").value = "";
      document.getElementById("motorBaru").value = "";
      document.getElementById("kmBaru").value = "";
      document.getElementById("targetBaru").value = "";
      renderKasir();
    }

    function tambahKeKeranjang() {
      const id = Number(document.getElementById("itemKasirSelect").value);
      const qty = Math.max(1, Number(document.getElementById("qtyKasirInput").value) || 1);
      const comp = komponenList.find((c) => c.id === id);
      if (!comp) return;

      const ada = keranjang.find((item) => item.id === comp.id);
      if (ada) {
        ada.qty += qty;
        ada.subtotal = ada.qty * ada.harga;
      } else {
        keranjang.push({ id: comp.id, nama: comp.nama, harga: comp.harga, qty, subtotal: comp.harga * qty });
      }
      document.getElementById("qtyKasirInput").value = 1;
      renderKeranjang();
    }

    function hapusKeranjang(id) {
      keranjang = keranjang.filter((item) => item.id !== id);
      renderKeranjang();
    }

    function totalKeranjang() {
      return keranjang.reduce((sum, item) => sum + item.subtotal, 0);
    }

    function renderKeranjang() {
      const tbody = document.getElementById("keranjangBody");
      if (keranjang.length === 0) {
        tbody.innerHTML = `<tr><td colspan="4" style="text-align:center;color:var(--text-muted);">Keranjang kosong</td></tr>`;
      } else {
        tbody.innerHTML = keranjang
          .map(
            (item) => `
          <tr>
            <td>${item.nama}</td>
            <td>${item.qty}</td>
            <td>${formatRp(item.subtotal)}</td>
            <td><button type="button" class="btn btn-danger" onclick="hapusKeranjang(${item.id})">Hapus</button></td>
          </tr>
        `
          )
          .join("");
      }
      document.getElementById("totalKeranjangText").textContent = formatRp(totalKeranjang());
      updateKembalian();
    }

    function updateKembalian() {
      const total = totalKeranjang();
      const bayar = Number(document.getElementById("bayarTunaiInput").value) || 0;
      const kembali = Math.max(0, bayar - total);
      document.getElementById("kembalianText").textContent = formatRp(kembali);
    }

    function prosesBayarStruk() {
      const total = totalKeranjang();
      const bayar = Number(document.getElementById("bayarTunaiInput").value) || 0;
      if (keranjang.length === 0) {
        alert("Tambahkan item terlebih dahulu.");
        return;
      }
      if (bayar < total) {
        alert("Uang tunai kurang dari total tagihan.");
        return;
      }

      const pelanggan = document.getElementById("pelangganInput").value.trim() || "Pelanggan Umum";
      const kendId = Number(document.getElementById("kendaraanKasirSelect").value);
      const kend = kendaraanList.find((k) => k.id === kendId);
      const kmInput = Number(document.getElementById("kmTransaksiInput").value);

      keranjang.forEach((item) => {
        const comp = komponenList.find((c) => c.id === item.id);
        if (comp) {
          comp.terpakai += item.qty;
          if (kend && item.nama.toLowerCase().includes("oli")) {
            const kmAcuan = !isNaN(kmInput) && kmInput >= kend.kmSaatIni ? kmInput : kend.kmSaatIni;
            kend.kmSaatIni = kmAcuan;
            kend.targetKm = kmAcuan + comp.interval;
          }
        }
      });

      const kembali = bayar - total;
      const waktu = new Date().toLocaleTimeString("id-ID", { hour: "2-digit", minute: "2-digit" });
      const detail = keranjang.map((i) => `${i.nama} x${i.qty} = ${formatRp(i.subtotal)}`).join("<br />");

      riwayatTransaksi.unshift({
        waktu,
        pelanggan,
        nopol: kend ? kend.nopol : "-",
        items: [...keranjang],
        total,
        bayar,
        kembali
      });

      const struk = document.getElementById("strukOutput");
      struk.innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong>STRUK PEMBAYARAN — BENGKEL WEDEDED</strong>
          <button type="button" class="btn btn-outline" style="padding:4px 10px;font-size:12px;" onclick="window.print()">Cetak Struk</button>
        </div>
        <div style="margin-top:6px;">
          Waktu: ${waktu} | Kasir: wededed<br />
          Pelanggan: ${pelanggan} (${kend ? kend.nopol : "-"})<br />
          <hr style="margin:8px 0;border:none;border-top:1px dashed var(--accent);" />
          ${detail}<br />
          <hr style="margin:8px 0;border:none;border-top:1px dashed var(--accent);" />
          Total: <strong>${formatRp(total)}</strong><br />
          Tunai: ${formatRp(bayar)}<br />
          Kembalian: <strong>${formatRp(kembali)}</strong>
        </div>
      `;
      struk.style.display = "block";

      keranjang = [];
      document.getElementById("pelangganInput").value = "";
      document.getElementById("kmTransaksiInput").value = "";
      document.getElementById("bayarTunaiInput").value = "";
      renderKasir();
    }

    function hitungSimulasiTahun() {
      const kmBulan = Math.max(0, Number(document.getElementById("kmBulananInput").value) || 0);
      const biayaRutin = Math.max(0, Number(document.getElementById("biayaOliInput").value) || 0);
      const kmTahun = kmBulan * 12;
      const frekOliTahun = Math.floor(kmTahun / 2000);
      const estimasiOli = frekOliTahun * biayaRutin;
      const estimasiTuneUp = Math.floor(kmTahun / 8000) * 150000;
      const totalSimulasi = estimasiOli + estimasiTuneUp;

      document.getElementById("simulasiHasil").innerHTML = `
        Jarak tempuh 1 tahun: <strong>${formatKm(kmTahun)}</strong><br />
        Estimasi ganti oli (tiap 2.000 Km): <strong>${frekOliTahun}x</strong> (${formatRp(estimasiOli)})<br />
        Estimasi tune up (tiap 8.000 Km): <strong>${formatRp(estimasiTuneUp)}</strong><br />
        Total Simulasi 1 Tahun: <strong style="color:var(--accent-dark);">${formatRp(totalSimulasi)}</strong>
      `;
    }

    function renderRanking(targetId) {
      const sorted = [...komponenList].sort((a, b) => b.terpakai - a.terpakai);
      document.getElementById(targetId).innerHTML = sorted
        .map(
          (c, idx) => `
        <tr>
          <td>#${idx + 1}</td>
          <td>${c.nama}</td>
          <td><strong>${c.terpakai} kali</strong></td>
        </tr>
      `
        )
        .join("");
    }

    function renderAdmin() {
      const totalPendapatan = riwayatTransaksi.reduce((sum, t) => sum + t.total, 0);
      const prediksiTahunan = totalPendapatan > 0 ? totalPendapatan * 12 : 1850000;

      document.getElementById("adminTotalPendapatan").textContent = formatRp(totalPendapatan);
      document.getElementById("adminPrediksiTahunan").textContent = formatRp(prediksiTahunan);
      document.getElementById("adminTotalKendaraan").textContent = kendaraanList.length;
      document.getElementById("adminTotalTrx").textContent = riwayatTransaksi.length;

      document.getElementById("adminKomponenBody").innerHTML = komponenList
        .map(
          (c) => `
        <tr>
          <td>${c.nama}</td>
          <td>${formatKm(c.interval)}</td>
          <td>${formatRp(c.harga)}</td>
          <td><button type="button" class="btn btn-danger" onclick="hapusKomponen(${c.id})">Hapus</button></td>
        </tr>
      `
        )
        .join("");

      document.getElementById("adminKendaraanBody").innerHTML = kendaraanList
        .map(
          (k) => `
        <tr>
          <td>${k.nopol}</td>
          <td>${k.motor}</td>
          <td>${k.komponen}</td>
          <td>${formatKm(k.kmSaatIni)}</td>
          <td>${formatKm(k.targetKm)}</td>
        </tr>
      `
        )
        .join("");

      const progBox = document.getElementById("asciiProgressAdmin");
      progBox.innerHTML = kendaraanList
        .map((k) => `<div class="ascii-box">${k.nopol} (${k.motor})\n${buatAsciiProgress(k)}</div>`)
        .join("");

      renderRanking("rankingAdminBody");
    }

    function tambahKomponenAdmin() {
      const nama = document.getElementById("namaKomponenBaru").value.trim();
      const harga = Number(document.getElementById("hargaKomponenBaru").value);
      const interval = Number(document.getElementById("intervalKomponenBaru").value);

      if (!nama || harga <= 0 || interval <= 0) {
        alert("Isi nama, harga, dan interval yang valid.");
        return;
      }

      const nextId = komponenList.length ? Math.max(...komponenList.map((c) => c.id)) + 1 : 1;
      komponenList.push({ id: nextId, nama, harga, interval, terpakai: 0 });
      document.getElementById("namaKomponenBaru").value = "";
      document.getElementById("hargaKomponenBaru").value = "";
      document.getElementById("intervalKomponenBaru").value = "";
      renderAdmin();
    }

    function hapusKomponen(id) {
      komponenList = komponenList.filter((c) => c.id !== id);
      renderAdmin();
    }

    function exportCSV() {
      window.location.href = "/export.csv";
    }
  </script>
</body>
</html>
"""


class PortalBengkelHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            payload = HTML_CONTENT.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        elif self.path == "/export.csv":
            output = io.StringIO()
            writer = csv.writer(output)
            writer.writerow(["Portal", "Bengkel Wededed"])
            writer.writerow([])
            writer.writerow(["No Polisi", "Motor", "Komponen", "KM Saat Ini", "Target KM"])
            writer.writerow(["B 1234 XYZ", "Honda Beat", "GANTI OLI", "17000", "17500"])
            writer.writerow(["T 5678 KWG", "Yamaha NMAX", "GANTI OLI", "11200", "12000"])
            writer.writerow([])
            writer.writerow(["Komponen", "Interval KM", "Harga", "Frekuensi Diganti"])
            writer.writerow(["Ganti Oli", "2000", "75000", "8"])
            writer.writerow(["Oli Gardan", "5000", "35000", "4"])
            writer.writerow(["Tune Up", "8000", "150000", "3"])
            writer.writerow(["Kampas Rem", "10000", "65000", "2"])
            writer.writerow(["Ban", "20000", "220000", "1"])

            csv_bytes = output.getvalue().encode("utf-8-sig")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="laporan_bengkel_wededed.csv"')
            self.send_header("Content-Length", str(len(csv_bytes)))
            self.end_headers()
            self.wfile.write(csv_bytes)
        else:
            self.send_error(404, "Halaman tidak ditemukan")

    def log_message(self, format, *args):
        pass


def main():
    url = f"http://localhost:{PORT}"
    with socketserver.TCPServer(("127.0.0.1", PORT), PortalBengkelHandler) as server:
        print(f"Portal Bengkel Wededed aktif di {url}")
        print("Tekan Ctrl+C untuk menghentikan.")
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer dihentikan.")


if __name__ == "__main__":
    main()