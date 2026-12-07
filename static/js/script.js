$(document).ready(function () {
  let daftarNilai = [
    { kode: "MK101", nama: "Pemrograman Berorientasi Objek", sks: 3, angka: 88, huruf: "A" },
    { kode: "MK102", nama: "Basis Data & Keamanan", sks: 3, angka: 85, huruf: "A" },
    { kode: "MK103", nama: "Sistem Informasi Enterprise", sks: 3, angka: 80, huruf: "AB" },
    { kode: "MK104", nama: "Interaksi Manusia & Komputer", sks: 2, angka: 78, huruf: "AB" }
  ];

  function renderTabel(items) {
    const $tbody = $("#tabelNilai");
    $tbody.empty();

    let totalSKS = 0;
    let jumlahNilai = 0;

    items.forEach(function (mk) {
      totalSKS += mk.sks;
      jumlahNilai += mk.angka;

      const tr = document.createElement("tr");
      if (mk.huruf === "A") {
        tr.classList.add("nilai-tinggi");
      }

      tr.innerHTML = `
        <td>${mk.kode}</td>
        <td>${mk.nama}</td>
        <td>${mk.sks}</td>
        <td>${mk.angka}</td>
        <td>${mk.huruf}</td>
      `;
      $tbody.append(tr);
    });

    $("#totalSKS").text(totalSKS);
    const rataRata = items.length > 0 ? (jumlahNilai / items.length).toFixed(2) : "0.00";
    $("#totalNilaiAngka").text(rataRata);
  }

  function isiDropdownMK() {
    const $select = $("#selectMK");
    if (!$select.length) return;
    $select.empty();
    daftarNilai.forEach(function (mk) {
      $select.append(`<option value="${mk.kode}">${mk.kode} - ${mk.nama}</option>`);
    });
  }

  renderTabel(daftarNilai);
  isiDropdownMK();

  $("#inputCariMK").on("input", function () {
    const keyword = $(this).val().toLowerCase().trim();
    const hasil = daftarNilai.filter(function (mk) {
      return mk.nama.toLowerCase().includes(keyword) || mk.kode.toLowerCase().includes(keyword);
    });
    renderTabel(hasil);
  });

  $("#btnFilterA").on("click", function () {
    const hasil = daftarNilai.filter(function (mk) {
      return mk.huruf === "A";
    });
    renderTabel(hasil);
  });

  $("#btnResetFilter").on("click", function () {
    $("#inputCariMK").val("");
    renderTabel(daftarNilai);
  });

  $("#formUbahNilai").on("submit", function (e) {
    e.preventDefault();
    const kode = $("#selectMK").val();
    const angka = parseInt($("#inputNilaiAngka").val(), 10);
    const huruf = $("#selectNilaiHuruf").val();
    const $pesan = $("#pesanForm");

    if (isNaN(angka) || angka < 0 || angka > 100) {
      $pesan.text("Nilai angka harus berada di antara 0 sampai 100.");
      return;
    }

    daftarNilai = daftarNilai.map(function (mk) {
      if (mk.kode === kode) {
        return { ...mk, angka: angka, huruf: huruf };
      }
      return mk;
    });

    renderTabel(daftarNilai);

    fetch("/ubah-nilai", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ kode: kode, angka: angka, huruf: huruf })
    })
      .then(function (res) {
        if (res.status === 403) {
          $pesan.text("403 Forbidden: hanya admin yang boleh mengubah nilai.");
          return null;
        }
        return res.json();
      })
      .then(function (data) {
        if (data) {
          $pesan.text(`Nilai ${kode} berhasil diperbarui oleh ${data.updated_by}.`);
        }
      })
      .catch(function () {
        $pesan.text("Nilai diperbarui di tampilan (validasi server gagal dihubungi).");
      });
  });
});