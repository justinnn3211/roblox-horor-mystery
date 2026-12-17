import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Roblox Horror Mystery Creator",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "8000"))
)


@mcp.tool()
def horror_ideas(count: int = 10, theme: str = "misteri Roblox") -> str:
    """Buat ide cerita Roblox horor dan misteri untuk YouTube Shorts."""
    ideas = [
        "Server Roblox yang hanya muncul pukul 03.00",
        "Sekolah kosong dengan satu murid misterius",
        "Pemain yang menghilang dari daftar teman",
        "Rumah yang berubah setiap kali pintunya dibuka",
        "NPC yang mengetahui nama asli pemain",
        "Lift Roblox yang menuju lantai rahasia",
        "Hutan berkabut dengan suara langkah kaki",
        "Akun lama yang tiba-tiba kembali online",
        "Boneka yang berpindah tempat saat kamera mati",
        "Pintu rahasia di map yang sudah ditinggalkan"
    ]
    count = max(1, min(count, 10))
    result = "\n".join(
        f"{i+1}. {idea}" for i, idea in enumerate(ideas[:count])
    )
    return f"IDE KONTEN: {theme}\n{result}"


@mcp.tool()
def create_horror_script(
    topic: str,
    duration_seconds: int = 60,
    twist: bool = True
) -> str:
    """Buat kerangka naskah Roblox horor berbahasa Indonesia."""
    duration_seconds = max(30, min(duration_seconds, 90))
    twist_text = (
        "Akhiri dengan plot twist mengejutkan yang tetap masuk akal."
        if twist else "Akhiri dengan penutup yang kuat."
    )
    return f"""
BUAT NASKAH ROBLOX HOROR

Topik: {topic}
Durasi: {duration_seconds} detik
Bahasa: Indonesia
Gaya: Menegangkan, misterius, cinematic.

Struktur:
1. Hook kuat pada 3 detik pertama.
2. Perkenalkan karakter dan lokasi.
3. Bangun ketegangan secara bertahap.
4. Hadirkan kejadian misterius.
5. {twist_text}

Gunakan narasi yang natural dan cocok untuk YouTube Shorts.
Sertakan dialog karakter jika diperlukan.
Jangan membuat cerita bertele-tele.
"""


@mcp.tool()
def create_storyboard(topic: str, scenes: int = 8) -> str:
    """Buat storyboard visual Roblox horor per adegan."""
    scenes = max(3, min(scenes, 15))
    return f"""
Buat storyboard Roblox 3D untuk cerita: {topic}

Jumlah adegan: {scenes}

Untuk setiap adegan tuliskan:
- Nomor adegan
- Lokasi
- Karakter
- Aksi karakter
- Sudut kamera
- Pencahayaan dan suasana
- Gerakan kamera
- Sound effect
- Prompt gambar 3D tanpa tulisan

Pastikan desain karakter, pakaian, dan warna tetap konsisten.
Gunakan format vertikal 9:16 untuk Shorts.
"""


@mcp.tool()
def visual_prompt(
    scene: str,
    style: str = "Roblox 3D cinematic horror"
) -> str:
    """Buat prompt visual gambar atau animasi Roblox 3D."""
    return f"""
Create a high-quality {style} scene.

Scene: {scene}

Visual requirements:
- Recognizable Roblox blocky characters.
- Detailed 3D environment.
- Cinematic horror lighting.
- Volumetric fog and realistic shadows.
- Atmospheric environment.
- Expressive character poses.
- Consistent character appearance.
- Vertical 9:16 composition.
- Full HD quality.
- No text, no watermark.
"""


@mcp.tool()
def character_design(
    name: str,
    description: str
) -> str:
    """Buat panduan karakter Roblox agar konsisten di semua adegan."""
    return f"""
ROBLOX CHARACTER DESIGN

Name: {name}
Description: {description}

Buat panduan desain karakter yang mencakup:
- Bentuk kepala dan wajah
- Rambut
- Pakaian
- Warna utama
- Aksesori
- Ekspresi wajah
- Postur tubuh
- Ciri khas yang mudah dikenali

Pertahankan desain yang sama di setiap adegan.
"""


@mcp.tool()
def shorts_seo(topic: str) -> str:
    """Buat judul, deskripsi dan hashtag untuk Roblox Horror Shorts."""
    return f"""
Buat paket SEO YouTube Shorts untuk topik: {topic}

Hasil:
1. Lima judul menarik dan memancing rasa penasaran.
2. Deskripsi singkat.
3. Sepuluh hashtag relevan.
4. Teks thumbnail maksimal lima kata.

Gunakan bahasa Indonesia yang menarik.
Hindari judul yang menyesatkan.
"""

from starlette.responses import PlainTextResponse

@mcp.custom_route("/", methods=["GET"])
async def health_check(request):
    return PlainTextResponse("Roblox Horror Mystery Server is healthy!", status_code=200)
if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "3000"))
    )
