from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>SavaTech Kenya - We Build Websites for Small Businesses</title>
    <style>
    body{font-family:Arial;margin:0;background:#f9f9f9;color:#222;text-align:center}
    .hero{background:#111;color:#fff;padding:50px 20px}
    .hero h1{font-size:32px;margin:0}
    .hero p{color:#ccc}
    .btn{background:#22c55e;color:#fff;padding:14px 28px;border-radius:30px;text-decoration:none;display:inline-block;margin-top:15px;font-weight:bold}
    .card{background:#fff;margin:15px;padding:20px;border-radius:15px;text-align:left}
    .price{color:#e91e63;font-weight:bold;font-size:20px}
    .footer{padding:30px 15px;color:#666;font-size:13px;border-top:1px solid #eee;line-height:1.8}
    </style></head><body>

    <div class="hero">
    <h1>SavaTech Kenya</h1>
    <p>We Build Websites for Small Businesses | Proudly Built in Kenya</p>
    <a class="btn" href="https://wa.me/254103028794">Chat Us on WhatsApp</a>
    </div>

    <div class="card"><h2>What We Do</h2>
    <p>✅ Business Websites<br>✅ Salon & Shop Websites<br>✅ Booking Websites with Book Now Buttons<br>✅ Fast, Mobile-Friendly, Affordable</p></div>

    <div class="card"><h2>Our Work</h2>
    <h3>Glow Salon - Kawangware, Nairobi</h3>
    <p>Salon booking website with services, prices & Book Now.</p>
    <p class="price">Manicure + Pedicure - KES 1,200</p>
    <p>⭐ Live Project by SavaTech Kenya</p></div>

    <div class="card"><h2>Pricing</h2>
    <p><b>Starter Website - From KES 8,000</b><br>1-Page Business Website + WhatsApp Button + Google Map</p>
    <p><b>Business Website - From KES 15,000</b><br>Up to 5 Pages + Booking + Services & Prices</p></div>

    <div class="card"><h2>Contact</h2>
    <p>📍 Nairobi, Kenya<br>🕐 Open Daily 8am - 8pm<br>📱 Chat Us: 254103028794</p>
    <a class="btn" href="https://wa.me/254103028794">Start Your Website</a></div>

    <div class="footer">© 2026 SavaTech Kenya. All Rights Reserved.<br>We Build Websites for Small Businesses | Proudly Built in Kenya</div>

    </body></html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
