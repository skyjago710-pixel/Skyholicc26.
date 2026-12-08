from flask import Flask, render_template_string

app = Flask(__name__)

HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>SKYHOLICC26</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" />
  <style>
    :root {
      --bg: #f4f6f8;
      --card: #ffffff;
      --text: #1f2937;
      --muted: #6b7280;
      --accent: #2563eb;
      --border: #e5e7eb;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: "Segoe UI", Roboto, Arial, sans-serif; }
    body { background: var(--bg); color: var(--text); line-height: 1.6; }
    .container { max-width: 1080px; margin: 24px auto; background: var(--card); border-radius: 12px; box-shadow: 0 10px 25px rgba(0, 0, 0, 0.06); overflow: hidden; }
    header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; padding: 18px 32px; border-bottom: 1px solid var(--border); gap: 16px; }
    .brand-logo {
      font-size: 1.65rem; font-weight: 900; font-style: italic; letter-spacing: 1px; color: #111827; text-transform: uppercase;
      background: linear-gradient(135deg, #e5e7eb 25%, transparent 25%) -8px 0, linear-gradient(225deg, #e5e7eb 25%, transparent 25%) -8px 0, linear-gradient(315deg, #e5e7eb 25%, transparent 25%), linear-gradient(45deg, #e5e7eb 25%, transparent 25%);
      background-size: 16px 16px; padding: 4px 12px; border-radius: 6px; text-decoration: none;
    }
    nav { display: flex; flex-wrap: wrap; gap: 10px; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.5px; color: #4b5563; }
    nav a { text-decoration: none; color: inherit; padding: 4px 6px; border-radius: 4px; transition: color 0.2s, background 0.2s; }
    nav a:hover { color: var(--accent); background: #eff6ff; }
    main { padding: 28px 32px; }
    .grid-2 { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 28px; align-items: start; }
    .section-title { font-size: 1.15rem; font-weight: 700; margin-bottom: 14px; padding-left: 10px; border-left: 4px solid var(--accent); color: #111827; }
    .intro-lead { font-size: 1.25rem; font-weight: 700; margin-bottom: 12px; color: #111827; }
    .intro-sub { display: flex; align-items: center; gap: 10px; color: #374151; margin-bottom: 24px; }
    .intro-sub i { font-size: 1.5rem; color: var(--accent); }
    .about-card { background: #f9fafb; border: 1px solid var(--border); border-radius: 10px; padding: 18px 20px; margin-bottom: 24px; }
    .about-card h3 { font-size: 1rem; margin-bottom: 8px; color: #111827; }
    .about-quote { border-left: 3px solid #9ca3af; padding-left: 12px; color: #374151; margin-bottom: 8px; font-size: 0.95rem; }
    .about-closing { color: #4b5563; font-size: 0.92rem; }
    .exp-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin-bottom: 28px; }
    .exp-card { background: linear-gradient(145deg, #4b5563, #374151); color: #ffffff; border-radius: 10px; padding: 18px; display: flex; flex-direction: column; justify-content: space-between; min-height: 145px; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08); }
    .exp-card h4 { font-size: 1rem; margin-bottom: 6px; }
    .exp-card p { font-size: 0.9rem; color: #e5e7eb; margin-bottom: 14px; }
    .exp-footer { display: flex; justify-content: space-between; align-items: center; font-size: 0.85rem; border-top: 1px solid rgba(255, 255, 255, 0.15); padding-top: 10px; }
    .exp-footer a { color: #93c5fd; text-decoration: none; font-weight: 600; }
    .exp-footer a:hover { text-decoration: underline; }
    .tech-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px; }
    .tech-item { background: #f9fafb; border: 1px solid var(--border); border-radius: 10px; padding: 14px 8px; text-align: center; font-size: 0.85rem; font-weight: 600; color: #374151; }
    .tech-item i { display: block; font-size: 1.8rem; margin-bottom: 6px; }
    .sosmed-bar { display: flex; flex-wrap: wrap; gap: 14px; padding-top: 6px; }
    .sosmed-btn { display: inline-flex; align-items: center; gap: 8px; padding: 9px 15px; border-radius: 8px; border: 1px solid var(--border); background: #ffffff; color: #1f2937; text-decoration: none; font-size: 0.92rem; font-weight: 600; transition: transform 0.15s, box-shadow 0.15s, border-color 0.15s; }
    .sosmed-btn:hover { transform: translateY(-2px); box-shadow: 0 4px 10px rgba(0, 0, 0, 0.06); border-color: var(--accent); color: var(--accent); }
    footer { text-align: center; padding: 16px; font-size: 0.85rem; color: var(--muted); border-top: 1px solid var(--border); background: #fafafa; }
    @media (max-width: 820px) { .grid-2, .exp-grid { grid-template-columns: 1fr; } .tech-grid { grid-template-columns: repeat(2, 1fr); } }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <a href="/" class="brand-logo">SKYHOLICC26</a>
      <nav>
        <a href="#home">HOME</a> |
        <a href="#projek">PROJEK</a> |
        <a href="/speedometer">SPEEDOMETER GPS</a> |
        <a href="#kontak">HUBUNGI SAYA</a>
      </nav>
    </header>
    <main id="home">
      <div class="grid-2">
        <div>
          <h2 class="section-title">Perkenalan</h2>
          <p class="intro-lead">Halo, saya [Nama Anda] – Mahasiswa yang lagi hobi ngoding.</p>
          <div class="intro-sub">
            <i class="fa-solid fa-graduation-cap"></i>
            <span>Ini adalah tempat saya berbagi eksperimen dan hasil belajar saya.</span>
          </div>

          <h2 class="section-title" id="projek">Kotak Eksperimen</h2>
          <div class="exp-grid">
            <div class="exp-card">
              <div>
                <h4>A. GPS Speedometer Motor</h4>
                <p>Speedometer digital dengan pencatat Top Speed otomatis via GPS HP.</p>
              </div>
              <div class="exp-footer">
                <div><a href="/speedometer">Buka Speedometer &rarr;</a></div>
                <span>GPS</span>
              </div>
            </div>

            <div class="exp-card">
              <div>
                <h4>B. Eksperimen HTML #1</h4>
                <p>Landing page pertama buatan sendiri.</p>
              </div>
              <div class="exp-footer">
                <div><a href="#home">Lihat Halaman</a></div>
                <span>&lt;/&gt;</span>
              </div>
            </div>
          </div>

          <h2 class="section-title" id="kontak">Kontak &amp; Sosmed</h2>
          <div class="sosmed-bar">
            <a class="sosmed-btn" href="https://www.instagram.com/muhammadkholik26?gwpx=MW80aWx6ZGRyZG9xdQ==" target="_blank"><i class="fa-brands fa-instagram" style="color:#e1306c;"></i> Instagram</a>
            <a class="sosmed-btn" href="https://tiktok.com/@username_kamu" target="_blank"><i class="fa-brands fa-tiktok" style="color:#111827;"></i> TikTok</a>
            <a class="sosmed-btn" href="https://github.com/username_kamu" target="_blank"><i class="fa-brands fa-github" style="color:#111827;"></i> GitHub</a>
            <a class="sosmed-btn" href="https://linkedin.com/in/username_kamu" target="_blank"><i class="fa-brands fa-linkedin" style="color:#0a66c2;"></i> LinkedIn</a>
            <a class="sosmed-btn" href="mailto:emailanda@student.ac.id"><i class="fa-solid fa-envelope" style="color:#374151;"></i> Email</a>
          </div>
        </div>

        <div>
          <h2 class="section-title" id="tentang">Tentang Saya</h2>
          <div class="about-card">
            <h3>Kenapa Saya Bikin Website Ini?</h3>
            <p class="about-quote">Murni iseng dan penasaran sama cara bikin website sendiri.</p>
            <p class="about-closing">Selamat mengeksplorasi!</p>
          </div>

          <h2 class="section-title">Yang Lagi Dipelajari</h2>
          <div class="tech-grid">
            <div class="tech-item"><i class="fa-brands fa-python" style="color:#3776ab;"></i>Python</div>
            <div class="tech-item"><i class="fa-brands fa-html5" style="color:#e34f26;"></i>HTML5</div>
            <div class="tech-item"><i class="fa-brands fa-css3-alt" style="color:#1572b6;"></i>CSS3</div>
            <div class="tech-item"><i class="fa-brands fa-git-alt" style="color:#f05032;"></i>Git</div>
          </div>
        </div>
      </div>
    </main>
    <footer>&copy; 2026 SKYHOLICC26. Dibuat dengan Python &amp; Flask.</footer>
  </div>
</body>
</html>
"""

SPEEDOMETER_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>SKYHOLICC26 - Digital GPS Speedometer</title>
  <style>
    :root {
      --bg: #090d16;
      --panel: #111827;
      --panel-border: #1f2937;
      --cyan: #38bdf8;
      --green: #22c55e;
      --amber: #f59e0b;
      --red: #ef4444;
      --text: #f8fafc;
      --muted: #94a3b8;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: "Segoe UI", Roboto, Arial, sans-serif;
    }

    body {
      background: radial-gradient(circle at top, #131c31 0%, var(--bg) 75%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 16px;
    }

    .topbar {
      width: 100%;
      max-width: 520px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
    }

    .brand {
      font-weight: 900;
      font-style: italic;
      letter-spacing: 1px;
      color: var(--cyan);
      font-size: 1.1rem;
      text-decoration: none;
    }

    .back-link {
      color: var(--muted);
      text-decoration: none;
      font-size: 0.85rem;
      border: 1px solid var(--panel-border);
      padding: 5px 10px;
      border-radius: 6px;
    }

    .dash-card {
      width: 100%;
      max-width: 520px;
      background: var(--panel);
      border: 1px solid var(--panel-border);
      border-radius: 20px;
      padding: 22px 20px;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.55);
    }

    .status-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 0.8rem;
      color: var(--muted);
      margin-bottom: 14px;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 10px;
      border-radius: 999px;
      background: rgba(148, 163, 184, 0.12);
      font-weight: 600;
    }

    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--amber);
    }

    .dot.active {
      background: var(--green);
      box-shadow: 0 0 10px var(--green);
    }

    .dot.error {
      background: var(--red);
    }

    /* Digital Speed Display */
    .speed-box {
      text-align: center;
      padding: 18px 10px 14px;
      border-radius: 16px;
      background: linear-gradient(180deg, rgba(15, 23, 42, 0.95), rgba(2, 6, 23, 0.95));
      border: 1px solid #1e293b;
      margin-bottom: 18px;
    }

    .speed-value {
      font-family: "Courier New", Consolas, monospace;
      font-size: 5.4rem;
      font-weight: 800;
      line-height: 1;
      letter-spacing: -2px;
      color: #ffffff;
      text-shadow: 0 0 24px rgba(56, 189, 248, 0.35);
    }

    .speed-unit {
      font-size: 1rem;
      font-weight: 700;
      letter-spacing: 3px;
      color: var(--cyan);
      margin-top: 6px;
    }

    /* Digital Bar Gauge */
    .gauge-wrap {
      margin-top: 16px;
      padding: 0 8px;
    }

    .gauge-bar {
      width: 100%;
      height: 14px;
      background: #0f172a;
      border-radius: 999px;
      overflow: hidden;
      border: 1px solid #1e293b;
    }

    .gauge-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #22c55e 0%, #38bdf8 55%, #f59e0b 80%, #ef4444 100%);
      transition: width 0.25s ease-out;
    }

    .gauge-scale {
      display: flex;
      justify-content: space-between;
      font-size: 0.72rem;
      color: var(--muted);
      margin-top: 4px;
      font-family: monospace;
    }

    /* Metrics Grid */
    .metrics-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin-bottom: 18px;
    }

    .metric-card {
      background: #0f172a;
      border: 1px solid #1e293b;
      border-radius: 14px;
      padding: 14px;
    }

    .metric-card.highlight {
      border-color: rgba(245, 158, 11, 0.45);
      background: linear-gradient(145deg, rgba(245, 158, 11, 0.08), #0f172a);
    }

    .metric-label {
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      color: var(--muted);
      margin-bottom: 4px;
    }

    .metric-num {
      font-family: "Courier New", Consolas, monospace;
      font-size: 1.75rem;
      font-weight: 800;
      color: #ffffff;
    }

    .metric-card.highlight .metric-num {
      color: var(--amber);
    }

    .metric-sub {
      font-size: 0.75rem;
      color: var(--muted);
      margin-top: 3px;
    }

    /* Controls */
    .btn-row {
      display: grid;
      grid-template-columns: 1.3fr 1fr;
      gap: 10px;
      margin-bottom: 14px;
    }

    button {
      border: none;
      border-radius: 12px;
      padding: 14px 16px;
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      transition: transform 0.1s, opacity 0.2s;
    }

    button:active {
      transform: scale(0.98);
    }

    .btn-start {
      background: var(--green);
      color: #052e16;
    }

    .btn-stop {
      background: var(--red);
      color: #ffffff;
    }

    .btn-reset {
      background: #1e293b;
      color: #e2e8f0;
      border: 1px solid #334155;
    }

    .tips-box {
      background: rgba(56, 189, 248, 0.08);
      border: 1px solid rgba(56, 189, 248, 0.2);
      border-radius: 10px;
      padding: 11px 13px;
      font-size: 0.8rem;
      color: #cbd5e1;
      line-height: 1.45;
    }
  </style>
</head>
<body>
  <div class="topbar">
    <a href="/" class="brand">SKYHOLICC26 // GPS</a>
    <a href="/" class="back-link">&larr; Kembali</a>
  </div>

  <div class="dash-card">
    <div class="status-row">
      <div class="badge">
        <span class="dot" id="gps-dot"></span>
        <span id="gps-status">GPS Siap (Klik Mulai)</span>
      </div>
      <div id="accuracy-text">Akurasi: -- m</div>
    </div>

    <div class="speed-box">
      <div class="speed-value" id="current-speed">0</div>
      <div class="speed-unit">KM/H</div>

      <div class="gauge-wrap">
        <div class="gauge-bar">
          <div class="gauge-fill" id="gauge-fill"></div>
        </div>
        <div class="gauge-scale">
          <span>0</span>
          <span>40</span>
          <span>80</span>
          <span>120</span>
          <span>160+</span>
        </div>
      </div>
    </div>

    <div class="metrics-grid">
      <div class="metric-card highlight">
        <div class="metric-label">Top Speed Tertinggi</div>
        <div class="metric-num"><span id="top-speed">0.0</span> <small style="font-size:0.85rem;">km/h</small></div>
        <div class="metric-sub" id="top-speed-time">Belum ada rekor</div>
      </div>

      <div class="metric-card">
        <div class="metric-label">Jarak Tempuh Sesi</div>
        <div class="metric-num"><span id="distance-m">0</span> <small style="font-size:0.85rem;">m</small></div>
        <div class="metric-sub" id="distance-km">0.00 km</div>
      </div>
    </div>

    <div class="btn-row">
      <button id="toggle-btn" class="btn-start" onclick="toggleTracking()">MULAI REKAM</button>
      <button class="btn-reset" onclick="resetRecords()">RESET REKOR</button>
    </div>

    <div class="tips-box">
      <strong>Tips Tes di Dalam Tas:</strong> Klik <b>MULAI REKAM</b> dulu sebelum HP dimasukkan ke tas agar izin GPS &amp; mode layar tetap menyala aktif. Rekor Top Speed otomatis tersimpan di perangkat.
    </div>
  </div>

  <script>
    let watchId = null;
    let isTracking = false;
    let lastCoords = null;
    let totalDistanceMeters = 0;
    let wakeLock = null;

    // Muat top speed tersimpan dari localStorage
    let topSpeed = parseFloat(localStorage.getItem("skyholicc_top_speed") || "0");
    let topSpeedTime = localStorage.getItem("skyholicc_top_speed_time") || "Belum ada rekor";

    document.getElementById("top-speed").textContent = topSpeed.toFixed(1);
    document.getElementById("top-speed-time").textContent = topSpeedTime;

    // Rumus Haversine untuk menghitung jarak antar 2 titik GPS dalam meter
    function calcDistanceMeters(lat1, lon1, lat2, lon2) {
      const R = 6371000; // Radius bumi (meter)
      const toRad = (deg) => (deg * Math.PI) / 180;
      const dLat = toRad(lat2 - lat1);
      const dLon = toRad(lon2 - lon1);
      const a =
        Math.sin(dLat / 2) * Math.sin(dLat / 2) +
        Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) *
        Math.sin(dLon / 2) * Math.sin(dLon / 2);
      const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
      return R * c;
    }

    async function requestWakeLock() {
      try {
        if ("wakeLock" in navigator) {
          wakeLock = await navigator.wakeLock.request("screen");
        }
      } catch (err) {
        console.log("WakeLock tidak didukung/ditolak:", err);
      }
    }

    function releaseWakeLock() {
      if (wakeLock) {
        wakeLock.release();
        wakeLock = null;
      }
    }

    function toggleTracking() {
      if (!isTracking) {
        startTracking();
      } else {
        stopTracking();
      }
    }

    function startTracking() {
      if (!("geolocation" in navigator)) {
        alert("Browser HP ini tidak mendukung GPS Geolocation.");
        return;
      }

      isTracking = true;
      lastCoords = null;
      requestWakeLock();

      const btn = document.getElementById("toggle-btn");
      btn.textContent = "BERHENTI";
      btn.className = "btn-stop";

      setStatus("Mencari sinyal GPS...", "waiting");

      watchId = navigator.geolocation.watchPosition(
        onPositionUpdate,
        onPositionError,
        {
          enableHighAccuracy: true,
          maximumAge: 0,
          timeout: 10000
        }
      );
    }

    function stopTracking() {
      isTracking = false;
      if (watchId !== null) {
        navigator.geolocation.clearWatch(watchId);
        watchId = null;
      }
      releaseWakeLock();

      const btn = document.getElementById("toggle-btn");
      btn.textContent = "MULAI REKAM";
      btn.className = "btn-start";

      document.getElementById("current-speed").textContent = "0";
      document.getElementById("gauge-fill").style.width = "0%";
      setStatus("Perekaman dihentikan", "waiting");
    }

    function onPositionUpdate(pos) {
      const { latitude, longitude, speed, accuracy } = pos.coords;

      document.getElementById("accuracy-text").textContent = `Akurasi: ±${Math.round(accuracy)} m`;

      // Filter akurasi: abaikan lonjakan sinyal buruk (> 25 meter)
      if (accuracy && accuracy > 25) {
        setStatus("Sinyal GPS lemah (menunggu akurasi...)", "waiting");
        return;
      }

      setStatus("GPS Terkunci & Merekam", "active");

      // Hitung jarak tempuh dalam meter
      let segmentDist = 0;
      if (lastCoords) {
        segmentDist = calcDistanceMeters(
          lastCoords.latitude,
          lastCoords.longitude,
          latitude,
          longitude
        );
        // Tambahkan jarak hanya jika perpindahan realistis (> 1.5 meter agar tidak drift saat diam)
        if (segmentDist > 1.5 && segmentDist < 150) {
          totalDistanceMeters += segmentDist;
          document.getElementById("distance-m").textContent = Math.round(totalDistanceMeters);
          document.getElementById("distance-km").textContent = (totalDistanceMeters / 1000).toFixed(2) + " km";
        }
      }
      lastCoords = { latitude, longitude };

      // Hitung kecepatan (m/s -> km/h)
      let speedKmh = 0;
      if (speed !== null && !isNaN(speed)) {
        speedKmh = speed * 3.6;
      }

      // Hilangkan noise kecil saat motor berhenti (< 2 km/h)
      if (speedKmh < 2) speedKmh = 0;

      // Update angka speedometer digital
      document.getElementById("current-speed").textContent = Math.round(speedKmh);

      // Update bar gauge (skala maksimal bar 160 km/h)
      const pct = Math.min((speedKmh / 160) * 100, 100);
      document.getElementById("gauge-fill").style.width = pct + "%";

      // Cek & catat Top Speed tertinggi otomatis
      if (speedKmh > topSpeed) {
        topSpeed = parseFloat(speedKmh.toFixed(1));
        const now = new Date();
        const timeStr = "Tercatat pukul " + now.toLocaleTimeString("id-ID");

        localStorage.setItem("skyholicc_top_speed", topSpeed.toString());
        localStorage.setItem("skyholicc_top_speed_time", timeStr);

        document.getElementById("top-speed").textContent = topSpeed.toFixed(1);
        document.getElementById("top-speed-time").textContent = timeStr;
      }
    }

    function onPositionError(err) {
      setStatus("Gagal akses GPS: " + err.message, "error");
    }

    function setStatus(text, state) {
      document.getElementById("gps-status").textContent = text;
      const dot = document.getElementById("gps-dot");
      dot.className = "dot";
      if (state === "active") dot.classList.add("active");
      if (state === "error") dot.classList.add("error");
    }

    function resetRecords() {
      topSpeed = 0;
      totalDistanceMeters = 0;
      lastCoords = null;
      localStorage.removeItem("skyholicc_top_speed");
      localStorage.removeItem("skyholicc_top_speed_time");

      document.getElementById("top-speed").textContent = "0.0";
      document.getElementById("top-speed-time").textContent = "Belum ada rekor";
      document.getElementById("distance-m").textContent = "0";
      document.getElementById("distance-km").textContent = "0.00 km";
    }
  </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HOME_TEMPLATE)

@app.route("/speedometer")
def speedometer():
    return render_template_string(SPEEDOMETER_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)