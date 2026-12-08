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
        <a href="https://wa.me/254103028794"><img src="/static/header.png" style="width:100%;max-width:900px;display:block;margin:0 auto;border-radius:0 0 18px 18px" alt="We Build Websites + M-Pesa for Kenyan Businesses"></a>
    <a class="btn" href="https://wa.me/254103028794">Chat Us on WhatsApp</a>
    </div>

    <div class="card"><h2>What We Do</h2>
    <p>✅ Business Websites<br>✅ Salon & Shop Websites<br>✅ Booking Websites with Book Now Buttons<br>✅ Fast, Mobile-Friendly, Affordable</p></div>

    <div class="card"><h2>Our Work</h2>
    <h3>Glow Salon - Kawangware, Nairobi</h3>
    <p>Salon booking website with services, prices & Book Now.</p>
    <p class="price">Manicure + Pedicure - KES 1,200</p>
    <p>Live Project by SavaTech Kenya</p>
<h3>Mama Fresh Groceries - Nairobi</h3>
<p>Groceries shop website with fresh produce list, prices & order on WhatsApp.</p>
<p class="price">Fresh Basket - From KES 500</p>
<p>Live Project by SavaTech Kenya</p>
<h3>Micro Savings / SavaKidogo - Live App</h3>
<p>Savings app with Deposit / Withdraw, Goals, History, and Lipa na M-Pesa STK Push. Login with phone + 4-digit PIN.</p>
<p class="price">Live Now - Try It</p>
<p>Live Project by SavaTech Kenya</p></div>

    <div class="card"><h2>Pricing</h2>
    <p><b>Starter Website - From KES 8,000</b><br>1-Page Business Website + WhatsApp Button + Google Map</p>
    <p><b>Business Website - From KES 15,000</b><br>Up to 5 Pages + Booking + Services & Prices</p></div>

    <div class="card"><h2>Contact</h2>
    <p>📍 Nairobi, Kenya<br>🕐 Open Daily 8am - 8pm<br>📱 Chat Us: 254103028794</p>
    <a class="btn" href="https://wa.me/254103028794">Start Your Website</a></div>

    <div class="footer">© 2026 SavaTech Kenya. All Rights Reserved.<br>We Build Websites for Small Businesses | Proudly Built in Kenya<br><a href="/privacy" style="color:#666">Privacy Policy</a> | <a href="/terms" style="color:#666">Terms of Service</a></div>

    </body></html>
    """


@app.route("/privacy")
def privacy():
    return """<body style="font-family:sans-serif;max-width:700px;margin:20px auto;padding:0 16px"><h1>Privacy Policy - SavaTech Kenya</h1><p>Last updated: 7 December 2026</p><p>SavaTech Kenya builds websites for small businesses in Kenya. When you contact us on WhatsApp, we only use your name, phone and message to reply about your website.</p><p>Micro Savings / SavaKidogo is a demo savings tool, not a bank or SACCO. We never share your PIN or savings. Your data stays in Kenya and follows the Kenya Data Protection Act, 2019.</p><p>Contact: WhatsApp 0103 028 794, Nairobi, Kenya.</p><p><a href="/">Back to SavaTech Kenya</a></p></body>"""

@app.route("/terms")
def terms():
    return """<body style="font-family:sans-serif;max-width:700px;margin:20px auto;padding:0 16px"><h1>Terms of Service - SavaTech Kenya</h1><p>Last updated: 7 December 2026</p><p>SavaTech Kenya builds websites for small businesses. Starter Website from KES 8,000. Business Website from KES 15,000. Live in 3 days. Payment via Lipa na M-Pesa.</p><p>Micro Savings / SavaKidogo is a demo savings tool, not a bank or SACCO. Do not use it for real large savings.</p><p>Contact: WhatsApp 0103 028 794, Nairobi, Kenya.</p><p><a href="/">Back to SavaTech Kenya</a></p></body>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
