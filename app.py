from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

WELCOME = (
    "Welcome to DS Interiors! 🏠✨\n"
    "\"Transforming Spaces with Style, Quality & Professional Finishing.\"\n\n"
    "We're a professional interior design, decoration, furniture, and finishing "
    "company for residential, commercial, and hospitality projects.\n\n"
    "Our services:\n"
    "1️⃣ Interior Finishing & Decoration\n"
    "2️⃣ Furniture Production\n"
    "3️⃣ Woodwork & Cladding\n"
    "4️⃣ Tiles & Surface Finishing\n"
    "5️⃣ About Us & Why Choose Us\n"
    "6️⃣ Get a Quotation\n"
    "7️⃣ Contact Us\n\n"
    "Please reply with the number of the service you need."
)

FOOTER = (
    "\n\n📍 AA Master Plaza, beside King Fahad Ibn Abdul Aziz, "
    "Samaru Area, Gusau, Zamfara State.\n"
    "📞 08165698828\n"
    "📧 dsinteriors247@gmail.com"
)

# Edit these replies any time — no need to touch the routing logic below.
REPLIES = {
    "1": "Interior Finishing & Decoration 🏠\n"
         "• Complete interior finishing\n"
         "• Modern interior decoration\n"
         "• Painting and wall treatment\n"
         "• Screeding and grading works\n"
         "• Wall paneling & skirting\n"
         "• POP ceiling designs\n"
         "• Decorative finishing\n"
         "• Space beautification"
         + FOOTER,
    "2": "Furniture Production 🪑\n"
         "• Custom furniture production\n"
         "• Luxury sofa production\n"
         "• TV console design and installation\n"
         "• Wardrobe production\n"
         "• Bed frame construction\n"
         "• Office furniture\n"
         "• Hotel furniture\n"
         "• Residential furniture"
         + FOOTER,
    "3": "Woodwork & Cladding 🪵\n"
         "• Wooden doors\n"
         "• Luxury wooden works\n"
         "• Wall cladding\n"
         "• Interior wood finishing\n"
         "• Custom wood installations"
         + FOOTER,
    "4": "Tiles & Surface Finishing 🧱\n"
         "• Floor tiling\n"
         "• Wall tiling\n"
         "• Luxury tile finishing\n"
         "• Interior surface finishing"
         + FOOTER,
    "5": "About DS Interiors ✨\n"
         "We deliver modern, elegant, high-quality interior solutions for "
         "residential, commercial, and hospitality projects — including hotels, "
         "executive suites, and office interiors.\n\n"
         "Why choose us:\n"
         "• Professional workmanship\n"
         "• Quality materials\n"
         "• Modern and luxury finishing\n"
         "• Creative interior concepts\n"
         "• Skilled and experienced team\n"
         "• Timely project delivery\n"
         "• Attention to detail\n"
         "• Customer satisfaction guarantee"
         + FOOTER,
    "6": "Get a Quotation 📝\nGreat! Please reply with:\n"
         "- The service(s) you need\n- Your location\n- Rough size/dimensions "
         "(if known)\n\nOur team will get back to you with a quote shortly.",
    "7": "Contact Us 📞\n08165698828\n📧 dsinteriors247@gmail.com" + FOOTER,
}

GREETINGS = {"hi", "hello", "hey", "start", "menu"}


@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming = request.values.get("Body", "").strip()
    resp = MessagingResponse()
    msg = resp.message()

    choice = incoming.lower()

    if choice in GREETINGS or incoming == "":
        msg.body(WELCOME)
    elif incoming in REPLIES:
        msg.body(REPLIES[incoming])
    else:
        msg.body(
            "Sorry, I didn't understand that 🙏\n\n" + WELCOME
        )

    return str(resp)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
