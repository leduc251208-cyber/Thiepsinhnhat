import base64
import io
import json
import os
import random
from PIL import Image, ImageOps
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Thiệp Sinh Nhật 3D", page_icon="🎂", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_EXTS = (".jpg", ".jpeg", ".png", ".webp")

def find_asset(candidates):
    for name in candidates:
        path = os.path.join(BASE_DIR, name)
        if os.path.exists(path):
            return path
    return None

def find_all_photos():
    paths = []
    for fname in sorted(os.listdir(BASE_DIR)):
        if fname.lower().endswith(IMG_EXTS):
            paths.append(os.path.join(BASE_DIR, fname))
    photos_dir = os.path.join(BASE_DIR, "photos")
    if os.path.isdir(photos_dir):
        for fname in sorted(os.listdir(photos_dir)):
            if fname.lower().endswith(IMG_EXTS):
                paths.append(os.path.join(photos_dir, fname))
    return paths[:8]

def prepare_photo_b64(photo_path, size=(420, 420)):
    img = Image.open(photo_path).convert("RGB")
    img = ImageOps.fit(img, size, centering=(0.5, 0.5))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("utf-8")

st.markdown(
    """
    <style>
    .stApp {
        background: #030511;
        color: #f8fafc;
        font-family: 'Segoe UI', Arial, sans-serif;
        overflow: hidden;
    }
    .block-container {
        padding-top: 0.4rem !important;
        padding-bottom: 0 !important;
        padding-left: 0.6rem !important;
        padding-right: 0.6rem !important;
        max-width: 100% !important;
    }
    header[data-testid="stHeader"] {
        background: transparent;
        height: 1.8rem;
    }
    .aurora {
        position: fixed;
        border-radius: 50%;
        filter: blur(95px);
        opacity: 0.42;
        pointer-events: none;
        z-index: 0;
        animation: driftAurora 9s ease-in-out infinite alternate;
    }
    .a1 { width: 520px; height: 520px; background: #7e22ce; top: -120px; left: -80px; }
    .a2 { width: 560px; height: 560px; background: #be185d; bottom: -150px; right: -80px; animation-delay: 2s; }
    .a3 { width: 420px; height: 420px; background: #0284c7; top: 30%; left: 38%; opacity: 0.28; animation-delay: 4s; }
    @keyframes driftAurora {
        0% { transform: translate(0, 0) scale(1); }
        100% { transform: translate(45px, -35px) scale(1.12); }
    }
    .sp {
        position: fixed;
        border-radius: 50%;
        pointer-events: none;
        z-index: 1;
        box-shadow: 0 0 12px currentColor, 0 0 24px currentColor;
        animation: floatSparkle 4s ease-in-out infinite;
    }
    @keyframes floatSparkle {
        0%, 100% { transform: translateY(0px) scale(0.7); opacity: 0.25; }
        50% { transform: translateY(-28px) scale(1.35); opacity: 1; }
    }
    .invite-card {
        position: relative;
        max-width: 580px;
        margin: 10vh auto 22px auto;
        padding: 44px 38px 38px 38px;
        border-radius: 28px;
        background: rgba(12, 18, 38, 0.72);
        backdrop-filter: blur(20px);
        border: 2px solid rgba(253, 224, 71, 0.55);
        box-shadow:
            0 0 70px rgba(244, 114, 182, 0.38),
            0 0 120px rgba(56, 189, 248, 0.28),
            inset 0 0 30px rgba(253, 224, 71, 0.08);
        text-align: center;
        z-index: 2;
    }
    .invite-badge {
        display: inline-block;
        padding: 6px 18px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        color: #fef08a;
        background: rgba(253, 224, 71, 0.14);
        border: 1px solid rgba(253, 224, 71, 0.45);
        box-shadow: 0 0 16px rgba(253, 224, 71, 0.25);
        margin-bottom: 16px;
    }
    .invite-icon {
        font-size: 66px;
        margin-bottom: 10px;
        display: inline-block;
        animation: floatIcon 2.6s ease-in-out infinite;
        filter: drop-shadow(0 0 24px rgba(253, 224, 71, 0.85));
    }
    @keyframes floatIcon {
        0%, 100% { transform: translateY(0px) rotate(-3deg); }
        50% { transform: translateY(-12px) rotate(3deg); }
    }
    .invite-title {
        font-size: 35px;
        font-weight: 800;
        background: linear-gradient(90deg, #fef08a, #f472b6, #38bdf8, #fef08a);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shineText 3.5s linear infinite;
        margin-bottom: 12px;
    }
    @keyframes shineText {
        to { background-position: 200% center; }
    }
    .invite-sub {
        font-size: 15.5px;
        line-height: 1.6;
        color: #e2e8f0;
    }
    div.stButton > button {
        position: relative;
        z-index: 3;
        background: linear-gradient(135deg, #fde047 0%, #fb7185 50%, #a855f7 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 17px !important;
        border: 1.5px solid rgba(255, 255, 255, 0.85) !important;
        border-radius: 999px !important;
        padding: 14px 30px !important;
        animation: pulseBtn 2s infinite !important;
        transition: transform 0.2s ease !important;
    }
    @keyframes pulseBtn {
        0%, 100% { box-shadow: 0 0 28px rgba(244, 114, 182, 0.65), 0 0 55px rgba(56, 189, 248, 0.25); }
        50% { box-shadow: 0 0 46px rgba(253, 224, 71, 0.9), 0 0 80px rgba(244, 114, 182, 0.45); }
    }
    div.stButton > button:hover {
        transform: translateY(-2px) scale(1.05) !important;
    }
    div[data-testid="stAudio"] {
        position: fixed;
        opacity: 0;
        pointer-events: none;
        height: 0;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- TÙY CHỈNH THÔNG TIN TẠI ĐÂY ---
recipient = "Bảo"
title_text = "Chúc mừng sinh nhật!"
wish = "Chúc bạn tuổi mới thật nhiều niềm vui, sức khỏe và những kỷ niệm đáng nhớ. Cảm ơn vì đã luôn ở đây, năm nay hay mãi về sau."
secret_code = ""

photo_paths = find_all_photos()
photos_b64 = [prepare_photo_b64(p) for p in photo_paths]
music_file = find_asset(["nhac.mp3", "nhac.wav"])

if "opened" not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:
    random.seed(7)
    sparks_html = "".join(
        f'<span class="sp" style="left:{random.randint(2,98)}%; top:{random.randint(2,98)}%; '
        f'width:{random.randint(3,8)}px; height:{random.randint(3,8)}px; '
        f'color:{random.choice(["#fef08a","#f472b6","#38bdf8","#c084fc","#ffffff"])}; '
        f'background:currentColor; animation-delay:{random.uniform(0,4):.2f}s; '
        f'animation-duration:{random.uniform(2.5,5.5):.2f}s;"></span>'
        for _ in range(55)
    )
    st.markdown(
        f"""
        <div class="aurora a1"></div>
        <div class="aurora a2"></div>
        <div class="aurora a3"></div>
        {sparks_html}
        <div class="invite-card">
            <div class="invite-badge">✨ Special Birthday Gift ✨</div><br>
            <div class="invite-icon">🎂</div>
            <div class="invite-title">Thiệp Sinh Nhật Gửi {recipient}</div>
            <div class="invite-sub">
                Một bầu trời Ngân Hà, bánh kem hạt 3D điều khiển bằng cử chỉ tay,<br>
                thổi nến bằng micro và pháo hoa điều ước đang chờ bạn mở ra!
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col1, col2, col3 = st.columns([1.4, 1, 1.4])
    with col2:
        entered_code = ""
        if secret_code:
            entered_code = st.text_input("🔐 Nhập mật mã kỷ niệm để mở:", type="password")
        if st.button("🎁 Mở thiệp & Phát nhạc", use_container_width=True):
            if not secret_code or entered_code.strip() == secret_code:
                st.session_state.opened = True
                st.rerun()
            else:
                st.error("Sai mật mã mất rồi, thử lại nhé!")
else:
    if music_file:
        audio_ext = os.path.splitext(music_file)[1].lstrip(".")
        with open(music_file, "rb") as f:
            st.audio(f.read(), format=f"audio/{audio_ext}", autoplay=True, loop=True)

    data_json = json.dumps({
        "name": recipient,
        "title": title_text,
        "wish": wish,
        "photos": photos_b64,
    })

    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8" />
    <script src="https://cdn.jsdelivr.net/npm/@mediapipe/hands/hands.js" crossorigin="anonymous"></script>
    <style>
      html, body {{
        margin: 0;
        padding: 0;
        width: 100%;
        height: 100%;
        overflow: hidden;
        background: #02030a;
        font-family: 'Segoe UI', Arial, sans-serif;
        user-select: none;
      }}
      .stage {{
        position: relative;
        width: 100vw;
        height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
      }}
      canvas#c {{
        position: absolute;
        inset: 0;
        width: 100vw;
        height: 100vh;
        display: block;
        cursor: grab;
        touch-action: none;
      }}
      canvas#c.draw-mode {{
        cursor: crosshair;
      }}
      canvas#c:active {{
        cursor: grabbing;
      }}
      #topTitle {{
        position: absolute;
        top: 4%;
        text-align: center;
        opacity: 0;
        transition: opacity 0.8s ease;
        pointer-events: none;
        z-index: 5;
      }}
      #topTitle h1 {{
        margin: 0;
        font-size: 42px;
        font-weight: 700;
        color: #fef08a;
        text-shadow: 0 0 22px rgba(244, 114, 182, 0.85);
      }}
      #topTitle p {{
        margin: 4px 0 0 0;
        font-size: 20px;
        font-weight: 600;
        color: #bae6fd;
        text-shadow: 0 0 12px rgba(56, 189, 248, 0.8);
      }}
      #camBox {{
        position: absolute;
        top: 16px;
        left: 16px;
        width: 184px;
        background: rgba(15, 23, 42, 0.82);
        border: 1.5px solid rgba(56, 189, 248, 0.65);
        border-radius: 14px;
        padding: 6px;
        box-shadow: 0 0 24px rgba(56, 189, 248, 0.35);
        display: none;
        z-index: 25;
        text-align: center;
      }}
      #camVideo {{
        display: none;
      }}
      #camPreview {{
        width: 172px;
        height: 128px;
        border-radius: 10px;
        transform: scaleX(-1);
        background: #020617;
        display: block;
      }}
      #camStatus {{
        font-size: 11px;
        color: #bae6fd;
        margin-top: 5px;
        font-weight: 600;
      }}
      #controlsBar {{
        position: absolute;
        bottom: 14px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: nowrap;
        justify-content: center;
        z-index: 25;
        opacity: 0;
        transition: opacity 0.8s ease;
        max-width: 98vw;
      }}
      .glass-pill {{
        display: flex;
        align-items: center;
        gap: 6px;
        background: rgba(15, 23, 42, 0.72);
        backdrop-filter: blur(10px);
        padding: 4px 8px;
        border-radius: 999px;
        border: 1px solid rgba(253, 224, 71, 0.4);
        box-shadow: 0 0 24px rgba(56, 189, 248, 0.22);
      }}
      #wishFwInput {{
        background: transparent;
        border: none;
        outline: none;
        color: #ffffff;
        font-size: 13.5px;
        padding: 5px 8px;
        width: 155px;
        font-family: 'Segoe UI', Arial, sans-serif;
      }}
      #wishFwInput::placeholder {{
        color: #94a3b8;
      }}
      .fancy-btn {{
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, #f43f5e 0%, #ec4899 50%, #a855f7 100%);
        color: #ffffff;
        border: 1.5px solid rgba(255, 255, 255, 0.65);
        border-radius: 999px;
        padding: 8px 15px;
        font-size: 13px;
        font-weight: 700;
        cursor: pointer;
        box-shadow: 0 0 18px rgba(236, 72, 153, 0.45), inset 0 1px 1px rgba(255, 255, 255, 0.45);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        white-space: nowrap;
      }}
      .fancy-btn.gold {{
        background: linear-gradient(135deg, #fde047 0%, #fb923c 55%, #f43f5e 100%);
        color: #0f172a;
      }}
      .fancy-btn.cyan {{
        background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
        color: #ffffff;
      }}
      .fancy-btn.active-draw {{
        background: linear-gradient(135deg, #4ade80 0%, #06b6d4 100%);
        color: #0f172a;
        box-shadow: 0 0 28px rgba(74, 222, 128, 0.8);
      }}
      .fancy-btn:hover {{
        transform: translateY(-2px) scale(1.05);
        box-shadow: 0 0 30px rgba(253, 224, 71, 0.75);
      }}
      #hintText {{
        position: absolute;
        bottom: 76px;
        font-size: 13px;
        color: #fde68a;
        background: rgba(15, 23, 42, 0.65);
        padding: 5px 16px;
        border-radius: 999px;
        opacity: 0;
        transition: opacity 0.8s ease;
        pointer-events: none;
        z-index: 5;
      }}
      #wishOverlay {{
        position: absolute;
        inset: 0;
        background: rgba(5, 8, 22, 0.6);
        backdrop-filter: blur(6px);
        display: flex;
        justify-content: center;
        align-items: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.4s ease;
        z-index: 30;
      }}
      #wishOverlay.show {{
        opacity: 1;
        pointer-events: auto;
      }}
      .wish-card {{
        width: min(520px, 90vw);
        background: rgba(255, 255, 255, 0.96);
        border-radius: 24px;
        padding: 34px 30px;
        text-align: center;
        box-shadow: 0 0 50px rgba(244, 114, 182, 0.35), 0 24px 60px rgba(0, 0, 0, 0.45);
        transform: scale(0.92);
        transition: transform 0.35s ease;
      }}
      #wishOverlay.show .wish-card {{
        transform: scale(1);
      }}
      .wish-card h2 {{
        margin: 0 0 14px 0;
        font-size: 26px;
        color: #be185d;
      }}
      .wish-card p {{
        margin: 0 0 24px 0;
        font-size: 16px;
        line-height: 1.65;
        color: #374151;
        min-height: 60px;
      }}
      #galleryLayer {{
        position: absolute;
        inset: 0;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.55s ease;
        z-index: 15;
      }}
      #galleryLayer.show {{
        opacity: 1;
        pointer-events: auto;
      }}
      .marquee-wrap {{
        width: 100vw;
        overflow: hidden;
        padding: 40px 0 24px 0;
        margin-top: 24px;
      }}
      .marquee-track {{
        display: flex;
        align-items: center;
        gap: 28px;
        width: max-content;
        animation: scrollLeftToRight 22s linear infinite;
      }}
      .marquee-wrap:hover .marquee-track {{
        animation-play-state: paused;
      }}
      @keyframes scrollLeftToRight {{
        0% {{ transform: translateX(-50%); }}
        100% {{ transform: translateX(0%); }}
      }}
      .polaroid {{
        flex-shrink: 0;
        background: #ffffff;
        padding: 12px 12px 32px 12px;
        border-radius: 12px;
        box-shadow: 0 0 28px rgba(244, 114, 182, 0.35), 0 12px 30px rgba(0, 0, 0, 0.45);
        cursor: pointer;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        width: 175px;
      }}
      .polaroid:hover {{
        transform: translateY(-12px) scale(1.09) rotate(0deg) !important;
        box-shadow: 0 0 42px rgba(253, 224, 71, 0.8);
        z-index: 5;
      }}
      .polaroid img {{
        width: 100%;
        height: 185px;
        object-fit: cover;
        border-radius: 6px;
        display: block;
      }}
      .polaroid .placeholder {{
        width: 100%;
        height: 185px;
        border-radius: 6px;
        background: linear-gradient(135deg, #fce7f3, #fbcfe8);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #be185d;
        font-weight: 600;
        font-size: 13px;
        text-align: center;
        padding: 8px;
        box-sizing: border-box;
      }}
      #zoomModal {{
        position: absolute;
        inset: 0;
        background: rgba(5, 8, 22, 0.78);
        backdrop-filter: blur(6px);
        display: flex;
        justify-content: center;
        align-items: center;
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.3s ease;
        z-index: 40;
      }}
      #zoomModal.show {{
        opacity: 1;
        pointer-events: auto;
      }}
      #zoomModal img {{
        max-width: 78vw;
        max-height: 78vh;
        border-radius: 16px;
        border: 12px solid #ffffff;
        box-shadow: 0 0 50px rgba(244, 114, 182, 0.45);
        transform: scale(0.85);
        transition: transform 0.3s ease;
      }}
      #zoomModal.show img {{
        transform: scale(1);
      }}
    </style>
    </head>
    <body>
    <div class="stage">
      <canvas id="c"></canvas>
      <div id="topTitle">
        <h1>{title_text}</h1>
        <p>✨ Gửi {recipient} ✨</p>
      </div>

      <div id="camBox">
        <video id="camVideo" autoplay playsinline></video>
        <canvas id="camPreview" width="172" height="128"></canvas>
        <div id="camStatus">Đang nhận diện tay...</div>
      </div>

      <div id="hintText">🖱️ Kéo (hoặc dùng tay) xoay bánh 3D • ✊ Nắm tay / chạm bánh để thổi nến</div>

      <div id="controlsBar">
        <button class="fancy-btn cyan" id="handBtn">✋ Điều khiển bằng Tay</button>
        <button class="fancy-btn cyan" id="micBtn">🎤 Thổi nến Micro</button>
        <button class="fancy-btn" id="drawModeBtn">✏️ Vẽ pháo hoa</button>
        <div class="glass-pill">
          <input id="wishFwInput" type="text" maxlength="24" placeholder="Gõ điều ước lên bầu trời..." />
          <button class="fancy-btn gold" id="shootTextBtn">✨ Bắn chữ</button>
        </div>
      </div>

      <div id="wishOverlay">
        <div class="wish-card">
          <h2>{title_text}</h2>
          <p id="typedWish"></p>
          <button class="fancy-btn" id="closeWishBtn">✨ Đóng & Xem ảnh ✨</button>
        </div>
      </div>

      <div id="galleryLayer">
        <div class="marquee-wrap">
          <div class="marquee-track" id="marqueeTrack"></div>
        </div>
        <button class="fancy-btn gold" id="backCakeBtn" style="margin-bottom: 62px;">🎂 Quay lại Bánh sinh nhật</button>
      </div>

      <div id="zoomModal">
        <img id="zoomImg" src="" alt="zoom" />
      </div>
    </div>

    <script>
      const DATA = {data_json};
      const canvas = document.getElementById("c");
      const ctx = canvas.getContext("2d");
      const topTitle = document.getElementById("topTitle");
      const hintText = document.getElementById("hintText");
      const controlsBar = document.getElementById("controlsBar");
      const handBtn = document.getElementById("handBtn");
      const camBox = document.getElementById("camBox");
      const camVideo = document.getElementById("camVideo");
      const camPreview = document.getElementById("camPreview");
      const camCtx = camPreview.getContext("2d");
      const camStatus = document.getElementById("camStatus");
      const micBtn = document.getElementById("micBtn");
      const drawModeBtn = document.getElementById("drawModeBtn");
      const wishFwInput = document.getElementById("wishFwInput");
      const shootTextBtn = document.getElementById("shootTextBtn");
      const wishOverlay = document.getElementById("wishOverlay");
      const typedWish = document.getElementById("typedWish");
      const closeWishBtn = document.getElementById("closeWishBtn");
      const galleryLayer = document.getElementById("galleryLayer");
      const marqueeTrack = document.getElementById("marqueeTrack");
      const backCakeBtn = document.getElementById("backCakeBtn");
      const zoomModal = document.getElementById("zoomModal");
      const zoomImg = document.getElementById("zoomImg");

      let W = window.innerWidth, H = window.innerHeight;
      let HORIZON_Y = H - 105;
      function resize() {{
        W = canvas.width = window.innerWidth;
        H = canvas.height = window.innerHeight;
        HORIZON_Y = H - 105;
      }}
      window.addEventListener("resize", resize);
      resize();

      const rotations = [-5, 3, -3, 4, -4, 2];
      const baseItems = DATA.photos.length > 0 ? DATA.photos : [null, null, null, null, null, null];
      const loopItems = [...baseItems, ...baseItems, ...baseItems, ...baseItems];
      loopItems.forEach((src, i) => {{
        const card = document.createElement("div");
        card.className = "polaroid";
        card.style.transform = `rotate(${{rotations[i % rotations.length]}}deg)`;
        if (src) {{
          const im = document.createElement("img");
          im.src = src;
          card.appendChild(im);
          card.addEventListener("click", () => {{
            zoomImg.src = src;
            zoomModal.classList.add("show");
          }});
        }} else {{
          const ph = document.createElement("div");
          ph.className = "placeholder";
          ph.innerText = "Thêm ảnh vào\\nthư mục để hiện";
          card.appendChild(ph);
        }}
        marqueeTrack.appendChild(card);
      }});
      zoomModal.addEventListener("click", () => zoomModal.classList.remove("show"));

      const spriteCache = {{}};
      function getGlow(color) {{
        if (spriteCache[color]) return spriteCache[color];
        const sc = document.createElement("canvas");
        sc.width = 36; sc.height = 36;
        const sctx = sc.getContext("2d");
        const g = sctx.createRadialGradient(18, 18, 0.5, 18, 18, 18);
        g.addColorStop(0, "#ffffff");
        g.addColorStop(0.24, color);
        g.addColorStop(0.55, color + "55");
        g.addColorStop(1, "rgba(0,0,0,0)");
        sctx.fillStyle = g;
        sctx.fillRect(0, 0, 36, 36);
        spriteCache[color] = sc;
        return sc;
      }}

      function drawGlowPx(px, py, color, radius = 5, alpha = 1) {{
        if (px < -40 || px > W + 40 || py < -40 || py > H + 40) return;
        ctx.globalAlpha = Math.max(0, Math.min(1, alpha));
        ctx.drawImage(getGlow(color), px - radius, py - radius, radius * 2, radius * 2);
      }}

      const nebulae = Array.from({{ length: 52 }}, (_, i) => ({{
        tx: i / 52,
        ox: (Math.random() - 0.5) * 160,
        oy: (Math.random() - 0.5) * 130,
        r: 95 + Math.random() * 115,
        color: ["#4c1d95", "#1e3a8a", "#701a75", "#0f766e"][i % 4],
        alpha: 0.08 + Math.random() * 0.07
      }}));

      const milkyWay = Array.from({{ length: 1600 }}, () => ({{
        t: Math.random(),
        gauss: (Math.random() + Math.random() + Math.random() - 1.5) * 98,
        color: ["#e0e7ff", "#c084fc", "#38bdf8", "#f472b6", "#fef08a", "#2dd4bf"][Math.floor(Math.random() * 6)],
        alpha: 0.16 + Math.random() * 0.55,
        r: 1.8 + Math.random() * 3.0
      }}));

      const stars = Array.from({{ length: 480 }}, () => ({{
        rx: Math.random(),
        ry: Math.random(),
        phase: Math.random() * Math.PI * 2,
        speed: 0.03 + Math.random() * 0.06,
        isCross: Math.random() < 0.16,
        color: ["#fef08a", "#bae6fd", "#f472b6", "#ffffff"][Math.floor(Math.random() * 4)]
      }}));

      const balloonTemplate = [];
      for (let lat = -Math.PI / 2; lat <= Math.PI / 2; lat += 0.2) {{
        const rLat = Math.cos(lat);
        const cnt = Math.max(5, Math.floor(rLat * 24));
        for (let i = 0; i < cnt; i++) {{
          const lon = (Math.PI * 2 * i) / cnt;
          const taper = lat > 0 ? 1 - lat * 0.14 : 1;
          const nx = rLat * Math.cos(lon) * taper, ny = Math.sin(lat) * 1.24, nz = rLat * Math.sin(lon) * taper;
          if (nz < -0.25) continue;
          const isSpec = nx < -0.25 && ny < -0.25 && nz > 0.4;
          const light = Math.max(0.3, nx * -0.4 + ny * -0.4 + nz * 0.8);
          balloonTemplate.push({{ nx, ny, nz, isSpec, light }});
        }}
      }}
      const BALLOON_COLORS = ["#ff4d6d", "#38bdf8", "#fde047", "#c084fc", "#4ade80", "#fb923c", "#f472b6"];
      const balloons = Array.from({{ length: 28 }}, (_, i) => ({{
        x: 40 + (i * (W / 28)) + (Math.random() - 0.5) * 40,
        y: H + 40 + Math.random() * 520,
        vy: 0.75 + Math.random() * 0.75,
        sway: Math.random() * Math.PI * 2,
        r: 18 + Math.random() * 14,
        color: BALLOON_COLORS[i % BALLOON_COLORS.length]
      }}));

      const lanterns = Array.from({{ length: 12 }}, (_, i) => ({{
        x: 80 + i * 115,
        y: HORIZON_Y - 20 + Math.random() * 240,
        vy: 0.36 + Math.random() * 0.28,
        sway: Math.random() * Math.PI * 2,
        scale: 0.75 + Math.random() * 0.5
      }}));

      const shells = [], sparks = [], flashes = [];
      const textShells = [], textParticles = [], drawParticles = [];
      const FW_COLORS = ["#ff4d6d", "#fde047", "#4ade80", "#38bdf8", "#c084fc", "#fb923c", "#f472b6"];

      function launchFirework(customX = null, customY = null, customKind = null) {{
        const tx = customX !== null ? customX : 140 + Math.random() * (W - 280);
        const ty = customY !== null ? customY : 80 + Math.random() * 200;
        const startY = HORIZON_Y - 10;
        const startX = tx + (Math.random() - 0.5) * 110;
        const distY = Math.max(120, startY - ty);
        const vy = -Math.sqrt(2 * 0.25 * distY);
        const steps = Math.abs(vy / 0.25);
        shells.push({{
          x: startX, y: startY, vx: (tx - startX) / Math.max(15, steps), vy, ty,
          color: FW_COLORS[Math.floor(Math.random() * FW_COLORS.length)],
          kind: customKind !== null ? customKind : Math.floor(Math.random() * 4),
          trail: []
        }});
      }}

      function explode(x, y, color, kind) {{
        flashes.push({{ x, y, color, life: 1.0 }});
        const color2 = FW_COLORS[Math.floor(Math.random() * FW_COLORS.length)];
        const count = kind === 2 ? 110 : 145;
        for (let i = 0; i < count; i++) {{
          if (kind === 2) {{
            const t = (Math.PI * 2 * i) / count;
            const hx = 16 * Math.pow(Math.sin(t), 3);
            const hy = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
            sparks.push({{ x, y, vx: hx * 0.65, vy: hy * 0.65, life: 1.0, decay: 0.011, gravity: 0.06, color: "#ff4d6d", trail: [] }});
          }} else {{
            const ang = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.14;
            const spd = 6.5 + Math.random() * 8.5;
            sparks.push({{
              x, y, vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd * 0.85,
              life: 1.0, decay: 0.012 + Math.random() * 0.007, gravity: 0.13,
              color: Math.random() < 0.2 ? "#ffffff" : color, trail: []
            }});
          }}
        }}
        if (kind !== 2) {{
          for (let i = 0; i < 36; i++) {{
            const ang = (Math.PI * 2 * i) / 36;
            const spd = 2.6 + Math.random() * 3.2;
            sparks.push({{ x, y, vx: Math.cos(ang) * spd, vy: Math.sin(ang) * spd * 0.85, life: 1.0, decay: 0.015, gravity: 0.1, color: color2, trail: [] }});
          }}
        }}
      }}

      function sampleWishText(text, cx, cy) {{
        const tc = document.createElement("canvas");
        tc.width = 1000; tc.height = 180;
        const tctx = tc.getContext("2d");
        tctx.fillStyle = "#ffffff";
        const fSize = text.length > 14 ? 54 : 74;
        tctx.font = `bold ${{fSize}}px 'Segoe UI', Arial, sans-serif`;
        tctx.textAlign = "center";
        tctx.textBaseline = "middle";
        tctx.fillText(text, 500, 90);
        const data = tctx.getImageData(0, 0, 1000, 180).data;
        const pts = [];
        for (let y = 0; y < 180; y += 5) {{
          for (let x = 0; x < 1000; x += 5) {{
            if (data[(y * 1000 + x) * 4 + 3] > 128) {{
              pts.push({{ tx: cx - 500 + x, ty: cy - 90 + y }});
            }}
          }}
        }}
        return pts;
      }}

      function launchTextFirework(text) {{
        const clean = text.trim();
        if (!clean) return;
        const tx = W / 2 + (Math.random() - 0.5) * 160;
        const ty = H * 0.27;
        const startY = HORIZON_Y - 10;
        const distY = Math.max(120, startY - ty);
        const vy = -Math.sqrt(2 * 0.25 * distY);
        textShells.push({{
          x: W / 2, y: startY,
          vx: (tx - W / 2) / Math.abs(vy / 0.25),
          vy, ty, text: clean, trail: []
        }});
      }}

      function explodeText(x, y, text) {{
        flashes.push({{ x, y, color: "#fde047", life: 1.2 }});
        const targets = sampleWishText(text, x, y);
        const palette = ["#fde047", "#f472b6", "#38bdf8", "#4ade80", "#ffffff"];
        targets.forEach((pt, idx) => {{
          textParticles.push({{
            x, y, tx: pt.tx, ty: pt.ty,
            age: 0, life: 1.0,
            color: palette[idx % palette.length]
          }});
        }});
      }}

      shootTextBtn.addEventListener("click", () => {{
        launchTextFirework(wishFwInput.value || DATA.name);
        wishFwInput.value = "";
      }});
      wishFwInput.addEventListener("keydown", (e) => {{
        if (e.key === "Enter") {{
          launchTextFirework(wishFwInput.value || DATA.name);
          wishFwInput.value = "";
        }}
      }});

      const cakeTargets = [];
      function add3DTier(R, yTop, height, bodyC1, bodyC2, topC, icingC, hasGarland) {{
        const angleSteps = Math.max(54, Math.floor((2 * Math.PI * R) / 4.8));
        for (let vy = 0; vy <= height; vy += 4.8) {{
          for (let i = 0; i < angleSteps; i++) {{
            const a = (Math.PI * 2 * i) / angleSteps;
            const isRim = vy <= 2 || vy >= height - 4;
            const isSprinkle = !isRim && Math.random() < 0.09;
            cakeTargets.push({{
              x: R * Math.cos(a), y: yTop + vy, z: R * Math.sin(a),
              color: isRim ? topC : (isSprinkle ? "#fde047" : (vy < height * 0.45 ? bodyC1 : bodyC2)),
              size: isRim ? 4.4 : 3.6
            }});
          }}
        }}
        for (let i = 0; i < angleSteps; i++) {{
          const a = (Math.PI * 2 * i) / angleSteps;
          const drip = 8 + Math.sin(a * 7) * 7;
          for (let d = 2; d <= drip; d += 3.5) {{
            cakeTargets.push({{ x: (R + 2) * Math.cos(a), y: yTop + d, z: (R + 2) * Math.sin(a), color: icingC, size: 3.9 }});
          }}
        }}
        for (let i = 0; i < angleSteps; i += 2) {{
          const a = (Math.PI * 2 * i) / angleSteps;
          cakeTargets.push({{ x: (R + 3) * Math.cos(a), y: yTop + height, z: (R + 3) * Math.sin(a), color: "#fef08a", size: 4.8 }});
        }}
        if (hasGarland) {{
          for (let i = 0; i < angleSteps * 2; i++) {{
            const a = (Math.PI * 2 * i) / (angleSteps * 2);
            const gy = yTop + height * 0.55 + Math.sin(a * 6) * 10;
            cakeTargets.push({{ x: (R + 2.5) * Math.cos(a), y: gy, z: (R + 2.5) * Math.sin(a), color: "#fde047", size: 3.8 }});
          }}
        }}
        for (let rr = 6; rr <= R - 4; rr += 7) {{
          const cnt = Math.max(8, Math.floor((2 * Math.PI * rr) / 7));
          for (let i = 0; i < cnt; i++) {{
            const a = (Math.PI * 2 * i) / cnt;
            cakeTargets.push({{ x: rr * Math.cos(a), y: yTop, z: rr * Math.sin(a), color: topC, size: 3.5 }});
          }}
        }}
      }}

      for (let rr = 152; rr <= 184; rr += 7) {{
        const cnt = Math.floor((2 * Math.PI * rr) / 8);
        for (let i = 0; i < cnt; i++) {{
          const a = (Math.PI * 2 * i) / cnt;
          cakeTargets.push({{ x: rr * Math.cos(a), y: 74, z: rr * Math.sin(a), color: "#fde047", size: 4.2 }});
        }}
      }}
      add3DTier(146, 12, 60, "#f472b6", "#be185d", "#fbcfe8", "#ffffff", true);
      add3DTier(108, -46, 56, "#f9a8d4", "#db2777", "#fce7f3", "#fef08a", true);
      add3DTier(72, -98, 50, "#fbcfe8", "#ec4899", "#fef9c3", "#ffffff", false);

      for (let i = 0; i < 6; i++) {{
        const a = (Math.PI * 2 * i) / 6 + 0.3;
        cakeTargets.push({{ x: 56 * Math.cos(a), y: -102, z: 56 * Math.sin(a), color: "#ff4d6d", size: 5.5 }});
      }}

      const candles = [];
      for (let i = 0; i < 5; i++) {{
        const a = (Math.PI * 2 * i) / 5;
        const cx = 38 * Math.cos(a), cz = 38 * Math.sin(a);
        const col = ["#38bdf8", "#4ade80", "#fde047", "#c084fc", "#fb7185"][i];
        for (let h = 0; h <= 36; h += 3.5) {{
          cakeTargets.push({{ x: cx, y: -98 - h, z: cz, color: col, size: 4.2 }});
        }}
        candles.push({{ x: cx, y: -140, z: cz }});
      }}

      const particles = cakeTargets.map((t) => ({{
        x: Math.random() * W, y: Math.random() * H,
        vx: 0, vy: 0, target: t
      }}));

      let rotY = 0, tiltX = 0.45;
      let isDragging = false, dragMoved = 0, lastX = 0, lastY = 0;
      let drawMode = false;
      const FOV = 700;

      drawModeBtn.addEventListener("click", () => {{
        drawMode = !drawMode;
        drawModeBtn.classList.toggle("active-draw", drawMode);
        canvas.classList.toggle("draw-mode", drawMode);
        drawModeBtn.textContent = drawMode ? "✏️ Đang bật Vẽ (kéo trên trời)" : "✏️ Vẽ pháo hoa";
      }});

      function project3D(px, py, pz) {{
        const cosR = Math.cos(rotY), sinR = Math.sin(rotY);
        const cosT = Math.cos(tiltX), sinT = Math.sin(tiltX);
        const rx = px * cosR - pz * sinR;
        const rz = px * sinR + pz * cosR;
        const ty = py * cosT - rz * sinT;
        const tz = py * sinT + rz * cosT;
        const persp = FOV / (FOV + tz);
        return {{ sx: W / 2 + rx * persp, sy: H * 0.54 + ty * persp, persp, tz }};
      }}

      let mode = "ASSEMBLE";
      let tick = 0;
      let typeTimer = null;
      let micLevel = 0;
      let micStream = null, micAnalyser = null, micData = null;

      // --- CỬ CHỈ TAY SIÊU MƯỢT 60 FPS ---
      let handActive = false, handStream = null, handsModel = null, handDetecting = false;
      let handSeen = false, lastBurst = 0, fistFrames = 0;
      let targetRotY = 0, targetTiltX = 0.45;
      let rawCursorX = W / 2, rawCursorY = H / 2;
      let smoothCursorX = W / 2, smoothCursorY = H / 2;
      let prevDrawX = null, prevDrawY = null;
      let activeGesture = "NONE"; // ROTATE, DRAW, HEART, BURST, FIST

      function pDist(a, b) {{
        return Math.hypot(a.x - b.x, a.y - b.y);
      }}

      function spawnSmoothLine(x1, y1, x2, y2) {{
        const d = Math.hypot(x2 - x1, y2 - y1);
        const steps = Math.max(1, Math.min(18, Math.ceil(d / 6)));
        for (let s = 0; s <= steps; s++) {{
          const t = s / steps;
          drawParticles.push({{
            x: x1 + (x2 - x1) * t + (Math.random() - 0.5) * 4,
            y: y1 + (y2 - y1) * t + (Math.random() - 0.5) * 4,
            vx: (Math.random() - 0.5) * 0.5,
            vy: (Math.random() - 0.5) * 0.5 + 0.12,
            life: 1.0,
            color: FW_COLORS[Math.floor(Math.random() * FW_COLORS.length)]
          }});
        }}
      }}

      handBtn.addEventListener("click", async () => {{
        if (handActive) {{
          handActive = false;
          handSeen = false;
          activeGesture = "NONE";
          camBox.style.display = "none";
          handBtn.textContent = "✋ Điều khiển bằng Tay";
          handBtn.classList.remove("active-draw");
          if (handStream) {{
            handStream.getTracks().forEach((tr) => tr.stop());
            handStream = null;
          }}
          return;
        }}
        if (typeof Hands === "undefined") {{
          handBtn.textContent = "❌ Chưa tải được AI Hand Tracking";
          return;
        }}
        try {{
          handBtn.textContent = "⏳ Đang mở Camera...";
          handStream = await navigator.mediaDevices.getUserMedia({{ video: {{ width: 320, height: 240 }} }});
          camVideo.srcObject = handStream;
          await camVideo.play();
          camBox.style.display = "block";
          handActive = true;
          handBtn.textContent = "✋ Tắt Camera tay";
          handBtn.classList.add("active-draw");

          if (!handsModel) {{
            handsModel = new Hands({{
              locateFile: (file) => `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${{file}}`
            }});
            handsModel.setOptions({{
              maxNumHands: 1,
              modelComplexity: 1,
              minDetectionConfidence: 0.65,
              minTrackingConfidence: 0.65
            }});
            handsModel.onResults((res) => {{
              camCtx.clearRect(0, 0, 172, 128);
              camCtx.drawImage(camVideo, 0, 0, 172, 128);
              if (res.multiHandLandmarks && res.multiHandLandmarks.length > 0) {{
                handSeen = true;
                const lm = res.multiHandLandmarks[0];
                camCtx.fillStyle = "#38bdf8";
                for (const pt of lm) {{
                  camCtx.beginPath();
                  camCtx.arc(pt.x * 172, pt.y * 128, 2.5, 0, Math.PI * 2);
                  camCtx.fill();
                }}

                // Đo khoảng cách tới cổ tay lm[0] để nhận diện chuẩn khi xoay/nghiêng tay
                const indexUp = pDist(lm[8], lm[0]) > pDist(lm[6], lm[0]) * 1.12;
                const midUp = pDist(lm[12], lm[0]) > pDist(lm[10], lm[0]) * 1.12;
                const ringUp = pDist(lm[16], lm[0]) > pDist(lm[14], lm[0]) * 1.12;
                const pinkyUp = pDist(lm[20], lm[0]) > pDist(lm[18], lm[0]) * 1.12;
                const thumbUp = pDist(lm[4], lm[17]) > pDist(lm[3], lm[17]) * 1.08;
                const upCount = [thumbUp, indexUp, midUp, ringUp, pinkyUp].filter(Boolean).length;

                if (upCount === 0) {{
                  activeGesture = "FIST";
                  fistFrames++;
                  camStatus.textContent = "✊ Nắm tay: Thổi nến!";
                  if (fistFrames > 8 && mode === "ASSEMBLE") triggerBlowOut();
                }} else {{
                  fistFrames = 0;
                  if (upCount === 1 && indexUp) {{
                    activeGesture = "DRAW";
                    rawCursorX = (1 - lm[8].x) * W;
                    rawCursorY = lm[8].y * H;
                    camStatus.textContent = "☝️ 1 ngón: Vẽ dải sáng mượt!";
                  }} else if (upCount === 2 && indexUp && midUp) {{
                    activeGesture = "HEART";
                    rawCursorX = (1 - lm[9].x) * W;
                    rawCursorY = lm[9].y * H;
                    camStatus.textContent = "✌️ 2 ngón: Pháo hoa Trái Tim!";
                    const now = performance.now();
                    if (now - lastBurst > 550) {{
                      launchFirework(smoothCursorX, Math.min(smoothCursorY, HORIZON_Y - 120), 2);
                      lastBurst = now;
                    }}
                  }} else if (upCount === 5) {{
                    activeGesture = "BURST";
                    rawCursorX = (1 - lm[9].x) * W;
                    rawCursorY = lm[9].y * H;
                    camStatus.textContent = "🖐️ 5 ngón: Bắn pháo hoa!";
                    const now = performance.now();
                    if (now - lastBurst > 420) {{
                      launchFirework(smoothCursorX, Math.min(smoothCursorY, HORIZON_Y - 120));
                      lastBurst = now;
                    }}
                  }} else {{
                    activeGesture = "ROTATE";
                    prevDrawX = null;
                    rawCursorX = (1 - lm[9].x) * W;
                    rawCursorY = lm[9].y * H;
                    targetRotY = (0.5 - lm[9].x) * Math.PI * 2.4;
                    targetTiltX = Math.max(-0.1, Math.min(1.05, lm[9].y * 1.15));
                    camStatus.textContent = "✋ Di chuyển: Xoay bánh 3D";
                  }}
                }}
              }} else {{
                handSeen = false;
                activeGesture = "NONE";
                prevDrawX = null;
                fistFrames = 0;
                camStatus.textContent = "👀 Đưa bàn tay vào trước Camera";
              }}
            }});
          }}
        }} catch (err) {{
          handBtn.textContent = "❌ Không mở được Camera";
        }}
      }});

      function startTypingWish() {{
        typedWish.textContent = "";
        let idx = 0;
        clearInterval(typeTimer);
        typeTimer = setInterval(() => {{
          typedWish.textContent += DATA.wish[idx] || "";
          idx++;
          if (idx >= DATA.wish.length) clearInterval(typeTimer);
        }}, 35);
      }}

      function triggerBlowOut() {{
        if (mode !== "ASSEMBLE") return;
        mode = "SCATTER";
        topTitle.style.opacity = "0";
        hintText.style.opacity = "0";
        micBtn.style.display = "none";
        if (micStream) {{
          micStream.getTracks().forEach((tr) => tr.stop());
          micStream = null;
          micAnalyser = null;
        }}
        particles.forEach((p) => {{
          const ang = Math.random() * Math.PI * 2;
          const spd = 4 + Math.random() * 14;
          p.vx = Math.cos(ang) * spd;
          p.vy = Math.sin(ang) * spd;
        }});
        for (let i = 0; i < 4; i++) setTimeout(launchFirework, i * 160);
        setTimeout(() => {{
          wishOverlay.classList.add("show");
          startTypingWish();
        }}, 650);
      }}

      micBtn.addEventListener("click", async () => {{
        if (micAnalyser) return;
        try {{
          micStream = await navigator.mediaDevices.getUserMedia({{ audio: true }});
          const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
          const src = audioCtx.createMediaStreamSource(micStream);
          micAnalyser = audioCtx.createAnalyser();
          micAnalyser.fftSize = 256;
          src.connect(micAnalyser);
          micData = new Uint8Array(micAnalyser.frequencyBinCount);
          micBtn.textContent = "🌬️ Hãy thổi mạnh vào micro...";
          micBtn.classList.remove("cyan");
          micBtn.classList.add("gold");
        }} catch (err) {{
          micBtn.textContent = "❌ Không mở được Micro";
        }}
      }});

      canvas.addEventListener("pointerdown", (e) => {{
        isDragging = true;
        dragMoved = 0;
        lastX = e.clientX;
        lastY = e.clientY;
        prevDrawX = e.clientX;
        prevDrawY = e.clientY;
      }});
      window.addEventListener("pointermove", (e) => {{
        if (!isDragging) return;
        if (drawMode) {{
          spawnSmoothLine(prevDrawX ?? e.clientX, prevDrawY ?? e.clientY, e.clientX, e.clientY);
          prevDrawX = e.clientX;
          prevDrawY = e.clientY;
          return;
        }}
        if (mode !== "ASSEMBLE") return;
        const dx = e.clientX - lastX;
        const dy = e.clientY - lastY;
        rotY += dx * 0.008;
        tiltX = Math.max(-0.2, Math.min(1.15, tiltX + dy * 0.006));
        dragMoved += Math.abs(dx) + Math.abs(dy);
        lastX = e.clientX;
        lastY = e.clientY;
      }});
      window.addEventListener("pointerup", (e) => {{
        if (!isDragging) return;
        isDragging = false;
        prevDrawX = null;
        if (!drawMode && dragMoved < 10 && mode === "ASSEMBLE" && tick > 65) {{
          const dist = Math.hypot(e.clientX - W / 2, e.clientY - H * 0.54);
          if (dist < 230) triggerBlowOut();
        }}
      }});

      closeWishBtn.addEventListener("click", () => {{
        wishOverlay.classList.remove("show");
        mode = "GALLERY";
        topTitle.style.opacity = "1";
        galleryLayer.classList.add("show");
      }});

      backCakeBtn.addEventListener("click", () => {{
        galleryLayer.classList.remove("show");
        mode = "ASSEMBLE";
        tick = 0;
        fistFrames = 0;
        micBtn.style.display = "inline-block";
        micBtn.textContent = "🎤 Thổi nến Micro";
        micBtn.classList.remove("gold");
        micBtn.classList.add("cyan");
      }});

      launchFirework();

      function loop() {{
        tick++;
        // Làm mượt chuyển động tay ở 60 FPS
        if (handActive && handSeen) {{
          smoothCursorX += (rawCursorX - smoothCursorX) * 0.25;
          smoothCursorY += (rawCursorY - smoothCursorY) * 0.25;
          if (activeGesture === "ROTATE" && mode === "ASSEMBLE") {{
            rotY += (targetRotY - rotY) * 0.1;
            tiltX += (targetTiltX - tiltX) * 0.1;
          }} else if (activeGesture === "DRAW") {{
            if (prevDrawX !== null) {{
              spawnSmoothLine(prevDrawX, prevDrawY, smoothCursorX, smoothCursorY);
            }}
            prevDrawX = smoothCursorX;
            prevDrawY = smoothCursorY;
          }} else {{
            prevDrawX = null;
          }}
        }} else if (!isDragging && mode === "ASSEMBLE") {{
          rotY += 0.006;
        }}

        if (handActive && handsModel && !handDetecting && tick % 2 === 0 && camVideo.readyState >= 2) {{
          handDetecting = true;
          handsModel.send({{ image: camVideo }}).finally(() => {{ handDetecting = false; }});
        }}

        if (micAnalyser && mode === "ASSEMBLE" && tick > 60) {{
          micAnalyser.getByteFrequencyData(micData);
          let sum = 0;
          for (let i = 0; i < micData.length; i++) sum += micData[i];
          micLevel = sum / micData.length;
          if (micLevel > 52) triggerBlowOut();
        }} else {{
          micLevel = 0;
        }}

        ctx.globalCompositeOperation = "source-over";
        ctx.globalAlpha = 1;
        const bg = ctx.createLinearGradient(0, 0, 0, H);
        bg.addColorStop(0, "#02030a");
        bg.addColorStop(0.55, "#090f2b");
        bg.addColorStop(0.84, "#1b0c33");
        bg.addColorStop(1, "#030714");
        ctx.fillStyle = bg;
        ctx.fillRect(0, 0, W, H);

        ctx.globalCompositeOperation = "lighter";

        for (const nb of nebulae) {{
          const nx = nb.tx * W + nb.ox;
          const ny = H * 0.56 - nb.tx * H * 0.48 + nb.oy;
          const g = ctx.createRadialGradient(nx, ny, 4, nx, ny, nb.r);
          g.addColorStop(0, nb.color);
          g.addColorStop(1, "rgba(0,0,0,0)");
          ctx.globalAlpha = nb.alpha;
          ctx.fillStyle = g;
          ctx.beginPath();
          ctx.arc(nx, ny, nb.r, 0, Math.PI * 2);
          ctx.fill();
        }}
        for (const m of milkyWay) {{
          drawGlowPx(m.t * W, H * 0.58 - m.t * H * 0.52 + m.gauss, m.color, m.r, m.alpha);
        }}
        for (const s of stars) {{
          const a = 0.25 + 0.75 * (0.5 + 0.5 * Math.sin(tick * s.speed + s.phase));
          drawGlowPx(s.rx * W, s.ry * (HORIZON_Y - 20), s.color, s.isCross ? 5.0 : 2.8, a * 0.85);
        }}

        for (const ln of lanterns) {{
          ln.y -= ln.vy;
          if (ln.y < -30) {{ ln.y = HORIZON_Y - 10; ln.x = 80 + Math.random() * (W - 160); }}
          const lx = ln.x + Math.sin(tick * 0.02 + ln.sway) * 10;
          drawGlowPx(lx, ln.y, "#fb923c", 16 * ln.scale, 0.28);
          drawGlowPx(lx, ln.y, "#fde047", 7.5 * ln.scale, 0.9);
        }}

        for (const b of balloons) {{
          b.y -= b.vy;
          if (b.y < -80) {{ b.y = H + 60; b.x = 70 + Math.random() * (W - 140); }}
          const bx = b.x + Math.sin(tick * 0.025 + b.sway) * 14;
          for (const pt of balloonTemplate) {{
            drawGlowPx(bx + pt.nx * b.r, b.y + pt.ny * b.r, pt.isSpec ? "#ffffff" : b.color, pt.isSpec ? 4.5 : 3.2, pt.isSpec ? 0.95 : 0.35 + pt.light * 0.5);
          }}
          for (let s = 1; s <= 12; s++) {{
            drawGlowPx(bx + Math.sin(tick * 0.06 + b.sway + s * 0.5) * 5, b.y + b.r * 1.24 + s * 5, "#e2e8f0", 1.8, 0.45);
          }}
        }}

        if (!drawMode && !handActive && tick % 15 === 0) launchFirework();
        for (let i = shells.length - 1; i >= 0; i--) {{
          const sh = shells[i];
          sh.trail.push({{ x: sh.x, y: sh.y }});
          if (sh.trail.length > 8) sh.trail.shift();
          sh.x += sh.vx; sh.y += sh.vy; sh.vy += 0.25;
          sh.trail.forEach((pt, idx) => drawGlowPx(pt.x, pt.y, sh.color, 5.0, (idx / 8) * 0.85));
          drawGlowPx(sh.x, sh.y, "#ffffff", 9.5, 1);
          if (sh.vy >= -1.2 || sh.y <= sh.ty) {{ explode(sh.x, sh.y, sh.color, sh.kind); shells.splice(i, 1); }}
        }}

        for (let i = textShells.length - 1; i >= 0; i--) {{
          const ts = textShells[i];
          ts.trail.push({{ x: ts.x, y: ts.y }});
          if (ts.trail.length > 10) ts.trail.shift();
          ts.x += ts.vx; ts.y += ts.vy; ts.vy += 0.25;
          ts.trail.forEach((pt, idx) => drawGlowPx(pt.x, pt.y, "#fde047", 6, (idx / 10) * 0.9));
          drawGlowPx(ts.x, ts.y, "#ffffff", 12, 1);
          if (ts.vy >= -1.2 || ts.y <= ts.ty) {{
            explodeText(ts.x, ts.y, ts.text);
            textShells.splice(i, 1);
          }}
        }}
        for (let i = textParticles.length - 1; i >= 0; i--) {{
          const tp = textParticles[i];
          tp.age++;
          if (tp.age < 36) {{
            tp.x += (tp.tx - tp.x) * 0.14;
            tp.y += (tp.ty - tp.y) * 0.14;
          }} else if (tp.age < 135) {{
            tp.x = tp.tx + Math.sin(tick * 0.1 + i) * 0.8;
            tp.y = tp.ty + Math.cos(tick * 0.1 + i) * 0.8;
          }} else {{
            tp.y += 0.55;
            tp.life -= 0.016;
          }}
          if (tp.life <= 0) {{ textParticles.splice(i, 1); continue; }}
          drawGlowPx(tp.x, tp.y, tp.color, 4.5, tp.life);
        }}

        for (let i = drawParticles.length - 1; i >= 0; i--) {{
          const dp = drawParticles[i];
          dp.x += dp.vx;
          dp.y += dp.vy;
          dp.life -= 0.012;
          if (dp.life <= 0) {{ drawParticles.splice(i, 1); continue; }}
          drawGlowPx(dp.x, dp.y, dp.color, 5.5 * dp.life + 1.5, dp.life);
        }}

        for (let i = flashes.length - 1; i >= 0; i--) {{
          const fl = flashes[i];
          drawGlowPx(fl.x, fl.y, "#ffffff", 55 * fl.life, fl.life * 0.9);
          drawGlowPx(fl.x, fl.y, fl.color, 75 * fl.life, fl.life * 0.5);
          fl.life -= 0.11;
          if (fl.life <= 0) flashes.splice(i, 1);
        }}
        for (let i = sparks.length - 1; i >= 0; i--) {{
          const sp = sparks[i];
          sp.trail.push({{ x: sp.x, y: sp.y }});
          if (sp.trail.length > 8) sp.trail.shift();
          sp.x += sp.vx; sp.y += sp.vy; sp.vy += sp.gravity; sp.vx *= 0.975; sp.life -= sp.decay;
          if (sp.life <= 0) {{ sparks.splice(i, 1); continue; }}
          sp.trail.forEach((pt, idx) => drawGlowPx(pt.x, pt.y, sp.color, 4.0, sp.life * (idx / 9) * 0.65));
          drawGlowPx(sp.x, sp.y, sp.color, 8.5 * sp.life + 2.0, sp.life);
          if (sp.y < HORIZON_Y && Math.random() < 0.3) {{
            const ry = HORIZON_Y + (HORIZON_Y - sp.y) * 0.22;
            if (ry < H) drawGlowPx(sp.x, ry, sp.color, 4.0, sp.life * 0.22);
          }}
        }}

        // Con trỏ ánh sáng đi theo tay trên bầu trời
        if (handActive && handSeen && activeGesture !== "FIST") {{
          drawGlowPx(smoothCursorX, smoothCursorY, "#ffffff", 14, 0.95);
          drawGlowPx(smoothCursorX, smoothCursorY, "#38bdf8", 24, 0.45);
        }}

        if (mode === "ASSEMBLE" && tick === 60) {{
          topTitle.style.opacity = "1";
          hintText.style.opacity = "1";
          controlsBar.style.opacity = "1";
        }}

        if (mode === "ASSEMBLE") {{
          const beatR = 195 + Math.sin(tick * 0.12) * 14;
          for (let k = 0; k < 44; k++) {{
            const a = (Math.PI * 2 * k) / 44 + tick * 0.01;
            const pr = project3D(beatR * Math.cos(a), 78, beatR * Math.sin(a));
            drawGlowPx(pr.sx, pr.sy, k % 2 === 0 ? "#38bdf8" : "#f472b6", 4.5, 0.55);
          }}

          for (const p of particles) {{
            const pr = project3D(p.target.x, p.target.y, p.target.z);
            p.x += (pr.sx - p.x) * 0.14;
            p.y += (pr.sy - p.y) * 0.14;
            const depthAlpha = Math.max(0.3, Math.min(1, 0.78 - pr.tz / 260));
            drawGlowPx(p.x, p.y, p.target.color, p.target.size * pr.persp, depthAlpha);
          }}

          if (tick > 40) {{
            const flameAlpha = Math.min(1, (tick - 40) / 25);
            const windJitter = micLevel * 0.22;
            candles.forEach((c, idx) => {{
              const pr = project3D(c.x, c.y, c.z);
              const sway = Math.sin(tick * 0.2 + idx * 1.3) * (2.5 + windJitter);
              const pulse = 11 + Math.sin(tick * 0.28 + idx) * 3;
              drawGlowPx(pr.sx + sway, pr.sy, "#fb923c", pulse * pr.persp, 0.95 * flameAlpha);
              drawGlowPx(pr.sx + sway, pr.sy - 4, "#fef08a", pulse * 0.65 * pr.persp, flameAlpha);
            }});
          }}
        }} else if (mode === "SCATTER") {{
          for (const p of particles) {{
            p.x += p.vx; p.y += p.vy;
            p.vx *= 0.96; p.vy *= 0.96;
            drawGlowPx(p.x, p.y, p.target.color, p.target.size, 0.6);
          }}
        }}

        requestAnimationFrame(loop);
      }}
      loop();
    </script>
    </body>
    </html>
    """
    components.html(html_code, height=840)