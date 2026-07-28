// Menyimpan toast koreksi yang sedang tampil, key = teks pesan koreksi
const activeToasts = new Map();
const MAX_VISIBLE_TOASTS = 4;
const TOAST_MIN_DISPLAY_MS = 2000; // supaya toast tidak berkedip terlalu cepat

function showToast(message, type) {
    const container = document.getElementById('toast-container');

    // Jika toast dengan pesan ini sudah tampil, jangan buat duplikat
    if (activeToasts.has(message)) {
        return;
    }

    // Batasi jumlah toast yang tampil sekaligus
    if (activeToasts.size >= MAX_VISIBLE_TOASTS) {
        return;
    }

    const toast = document.createElement('div');
    toast.className = 'toast' + (type === 'ok' ? ' toast--ok' : '');
    toast.innerHTML =
        '<span class="toast__icon">' + (type === 'ok' ? '✓' : '⚠') + '</span>' +
        '<span class="toast__message"></span>' +
        '<button class="toast__close" aria-label="Tutup">×</button>';
    toast.querySelector('.toast__message').innerText = message;

    toast.querySelector('.toast__close').addEventListener('click', function () {
        removeToast(message);
    });

    container.appendChild(toast);
    activeToasts.set(message, { el: toast, shownAt: Date.now() });
}

function removeToast(message) {
    const entry = activeToasts.get(message);
    if (!entry) return;

    entry.el.classList.add('toast--leaving');
    entry.el.addEventListener('animationend', function () {
        entry.el.remove();
    });
    activeToasts.delete(message);
}

function syncToasts(corrections) {
    const currentMessages = new Set(corrections);

    // Hapus toast yang koreksinya sudah tidak berlaku lagi (pose sudah dibetulkan)
    // tapi tunggu durasi minimum tampil supaya tidak berkedip
    activeToasts.forEach(function (entry, message) {
        const elapsed = Date.now() - entry.shownAt;
        if (!currentMessages.has(message) && elapsed >= TOAST_MIN_DISPLAY_MS) {
            removeToast(message);
        }
    });

    // Tambahkan toast baru untuk koreksi yang baru muncul
    corrections.forEach(function (message) {
        showToast(message, 'warning');
    });
}

function updatePoseStatus() {
    fetch('/pose_status')
        .then(response => response.json())
        .then(data => {
            document.getElementById('pose-name').innerText = data.pose;

            const confidenceBar = document.getElementById('confidence-bar');
            const confidenceText = document.getElementById('confidence-text');
            confidenceBar.style.width = data.confidence + '%';
            confidenceText.innerText = data.confidence + '%';

            if (data.confidence >= 70) {
                confidenceBar.style.backgroundColor = '#22c55e';
            } else if (data.confidence >= 40) {
                confidenceBar.style.backgroundColor = '#eab308';
            } else {
                confidenceBar.style.backgroundColor = '#ef4444';
            }

            // Notifikasi toast untuk koreksi pose
            syncToasts(data.corrections);
        })
        .catch(error => console.error('Gagal mengambil status pose:', error));
}

setInterval(updatePoseStatus, 500);