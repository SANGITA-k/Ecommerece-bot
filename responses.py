"""
responses.py
------------
All FAQ Q&A pairs and the response bank for the ShopEase e-commerce chatbot.
Each FAQ entry contains a list of keyword triggers and a response string.
"""

# ──────────────────────────────────────────────
#  FAQ DATABASE  (15+ entries)
# ──────────────────────────────────────────────
FAQ_DATABASE = [
    {
        "id": "track_order",
        "keywords": ["track", "tracking", "where is my order", "order status", "shipment status", "shipped"],
        "question": "How do I track my order?",
        "answer": (
            "📦  To track your order:\n"
            "   1. Log in to your ShopEase account.\n"
            "   2. Go to  My Orders  →  Order History .\n"
            "   3. Click  Track  next to your order.\n"
            "   You'll also receive a tracking link via email once your order ships. "
            "Tracking usually activates within 24 hours of dispatch."
        ),
    },
    {
        "id": "cancel_order",
        "keywords": ["cancel", "cancellation", "cancel order", "stop order"],
        "question": "Can I cancel my order?",
        "answer": (
            "❌  You can cancel an order within  1 hour  of placing it:\n"
            "   1. Go to  My Orders .\n"
            "   2. Select the order and click  Cancel Order .\n"
            "   After 1 hour, the order may already be processed. "
            "In that case, please wait for delivery and initiate a return."
        ),
    },
    {
        "id": "return_policy",
        "keywords": ["return", "returns", "return policy", "send back", "return item"],
        "question": "What is your return policy?",
        "answer": (
            "🔄  ShopEase Return Policy:\n"
            "   • Returns accepted within  30 days  of delivery.\n"
            "   • Items must be unused, in original packaging.\n"
            "   • Electronics: 15-day return window.\n"
            "   • Perishables & digital goods: non-returnable.\n"
            "   To start a return, visit  My Orders  →  Return Item ."
        ),
    },
    {
        "id": "refund",
        "keywords": ["refund", "money back", "refunded", "get my money", "reimbursement"],
        "question": "How long does a refund take?",
        "answer": (
            "💰  Refund timelines:\n"
            "   • Credit/Debit Card: 5–7 business days.\n"
            "   • ShopEase Wallet: within 24 hours.\n"
            "   • Bank Transfer: 7–10 business days.\n"
            "   You'll receive an email confirmation once your refund is processed."
        ),
    },
    {
        "id": "payment_methods",
        "keywords": ["payment", "pay", "credit card", "debit card", "upi", "wallet", "paypal", "how to pay"],
        "question": "What payment methods do you accept?",
        "answer": (
            "💳  We accept:\n"
            "   • Credit & Debit Cards (Visa, Mastercard, Amex, RuPay)\n"
            "   • UPI (Google Pay, PhonePe, Paytm)\n"
            "   • Net Banking\n"
            "   • ShopEase Wallet\n"
            "   • PayPal\n"
            "   • Cash on Delivery (select pin codes)"
        ),
    },
    {
        "id": "delivery_time",
        "keywords": ["delivery", "how long", "when will", "arrive", "estimated delivery", "shipping time", "dispatch"],
        "question": "How long does delivery take?",
        "answer": (
            "🚚  Estimated delivery times:\n"
            "   • Metro cities: 1–3 business days.\n"
            "   • Tier-2 cities: 3–5 business days.\n"
            "   • Remote areas: 5–8 business days.\n"
            "   Express Delivery (same-day or next-day) is available in select cities."
        ),
    },
    {
        "id": "delivery_charges",
        "keywords": ["delivery charge", "shipping charge", "shipping fee", "delivery fee", "free shipping", "free delivery"],
        "question": "What are the delivery charges?",
        "answer": (
            "🏷️  Delivery charges:\n"
            "   • Orders above ₹499: FREE delivery.\n"
            "   • Orders below ₹499: ₹49 flat fee.\n"
            "   • Express Delivery: ₹99 extra.\n"
            "   ShopEase Plus members always get free delivery!"
        ),
    },
    {
        "id": "change_address",
        "keywords": ["change address", "update address", "wrong address", "modify address", "edit address"],
        "question": "Can I change my delivery address?",
        "answer": (
            "📍  Address changes are allowed only  before the order is dispatched :\n"
            "   1. Go to  My Orders .\n"
            "   2. Select the order →  Edit Address .\n"
            "   If the order is already shipped, contact our support team immediately at "
            "support@shopease.com or call 1800-123-4567."
        ),
    },
    {
        "id": "create_account",
        "keywords": ["create account", "sign up", "register", "new account", "join", "how to register"],
        "question": "How do I create an account?",
        "answer": (
            "👤  Creating a ShopEase account is free and takes 30 seconds:\n"
            "   1. Click  Sign Up  on the homepage.\n"
            "   2. Enter your name, email, and mobile number.\n"
            "   3. Verify your mobile via OTP.\n"
            "   4. Set a password — done! 🎉"
        ),
    },
    {
        "id": "forgot_password",
        "keywords": ["forgot password", "reset password", "password reset", "can't login", "lost password"],
        "question": "I forgot my password. How do I reset it?",
        "answer": (
            "🔑  To reset your password:\n"
            "   1. Click  Login  →  Forgot Password .\n"
            "   2. Enter your registered email or mobile number.\n"
            "   3. You'll receive a reset link / OTP.\n"
            "   4. Follow the link to set a new password.\n"
            "   The reset link expires in 15 minutes."
        ),
    },
    {
        "id": "discount_coupon",
        "keywords": ["coupon", "discount", "promo code", "voucher", "offer", "deal", "apply coupon", "promocode"],
        "question": "How do I apply a discount coupon?",
        "answer": (
            "🎟️  Applying a coupon is easy:\n"
            "   1. Add items to your cart.\n"
            "   2. On the  Checkout  page, find  Apply Coupon .\n"
            "   3. Enter your code and click  Apply .\n"
            "   💡 Pro tip: Check the  Offers  section for the latest deals!"
        ),
    },
    {
        "id": "damaged_item",
        "keywords": ["damaged", "broken", "defective", "wrong item", "received wrong", "wrong product", "faulty"],
        "question": "I received a damaged or wrong item. What should I do?",
        "answer": (
            "😟  We're sorry about that! Here's what to do:\n"
            "   1. Go to  My Orders  →  Report a Problem .\n"
            "   2. Select the issue (damaged / wrong item).\n"
            "   3. Upload a photo of the item.\n"
            "   We'll arrange a free replacement or full refund within  48 hours  of your report."
        ),
    },
    {
        "id": "wishlist",
        "keywords": ["wishlist", "wish list", "save for later", "favourite", "favorites", "save item"],
        "question": "How do I add items to my wishlist?",
        "answer": (
            "❤️  To save items to your Wishlist:\n"
            "   • Click the  ♡  (heart) icon on any product page.\n"
            "   • Or on the search results, hover the card and click  Save .\n"
            "   Access your wishlist anytime from  My Account  →  Wishlist ."
        ),
    },
    {
        "id": "shopease_plus",
        "keywords": ["shopease plus", "membership", "premium", "subscription", "plus plan", "shopease membership"],
        "question": "What is ShopEase Plus?",
        "answer": (
            "⭐  ShopEase Plus is our premium membership:\n"
            "   • Free & unlimited deliveries (no minimum order).\n"
            "   • Early access to sales and new launches.\n"
            "   • Exclusive Plus-only coupons.\n"
            "   • Priority customer support.\n"
            "   Plans: ₹299/month or ₹999/year. "
            "Start a  30-day free trial  today!"
        ),
    },
    {
        "id": "contact_support",
        "keywords": ["contact", "support", "help", "customer care", "helpline", "agent", "human", "talk to someone", "phone number", "email support"],
        "question": "How do I contact customer support?",
        "answer": (
            "📞  Reach us anytime:\n"
            "   • 📧 Email : support@shopease.com (reply within 2 hrs)\n"
            "   • 📱 Phone : 1800-123-4567 (toll-free, 9 AM – 9 PM)\n"
            "   • 💬 Live Chat: Available on the website & app\n"
            "   • 🤖 This chatbot: Available 24/7!"
        ),
    },
    {
        "id": "invoice",
        "keywords": ["invoice", "bill", "receipt", "gst invoice", "tax invoice", "billing"],
        "question": "How do I get an invoice for my order?",
        "answer": (
            "🧾  To download your invoice:\n"
            "   1. Go to  My Orders .\n"
            "   2. Select the delivered order.\n"
            "   3. Click  Download Invoice  (PDF).\n"
            "   GST invoices are generated automatically for all orders."
        ),
    },
    {
        "id": "out_of_stock",
        "keywords": ["out of stock", "unavailable", "not available", "notify", "stock alert", "back in stock"],
        "question": "Can I get notified when an out-of-stock item is available?",
        "answer": (
            "🔔  Yes! Here's how:\n"
            "   1. Open the product page.\n"
            "   2. Click  Notify Me  (shown when item is out of stock).\n"
            "   3. Enter your email or allow app notifications.\n"
            "   We'll alert you the moment it's back in stock!"
        ),
    },
]

# ──────────────────────────────────────────────
#  FALLBACK & GENERIC RESPONSES
# ──────────────────────────────────────────────
FALLBACK_RESPONSE = (
    "🤔  Hmm, I'm not sure about that one.\n"
    "   Here are some things I can help with:\n"
    "   • Order tracking & cancellation\n"
    "   • Returns & refunds\n"
    "   • Payments & delivery\n"
    "   • Account & password issues\n"
    "   • Coupons & ShopEase Plus\n\n"
    "   Try rephrasing your question, or type  menu  to see all topics.\n"
    "   You can also reach a human agent — type  contact ."
)

GREETING_RESPONSE = (
    "👋  Hello! Welcome to  ShopEase Support ! 🛒\n"
    "   I'm here to help you with orders, returns, payments, and more.\n"
    "   Type  menu  to browse topics, or just ask your question!"
)

GOODBYE_RESPONSE = (
    "👋  Thanks for chatting with ShopEase Support!\n"
    "   Have a great day and happy shopping! 🛍️"
)

MENU_RESPONSE = (
    "📋  Here's what I can help you with:\n\n"
    + "\n".join(
        f"   {i+1:>2}. {faq['question']}"
        for i, faq in enumerate(FAQ_DATABASE)
    )
    + "\n\n   Just type your question or a topic keyword!"
)
