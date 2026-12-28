# Eval cases for the shop support bot.
# expected_source: the FAQ entry that should be retrieved (faq_0 is the FIRST entry in faq.py). None = should refuse.
# must_contain: short lowercase-insensitive strings a correct answer must include.

cases = [
    # ---- Easy: uses the FAQ's own words ----
    {
        "question": "How many days does it take for standard and express delivery?",
        "expected_source": "faq_0",
        "must_contain": ["3 to 5 business days", "1 to 2 days"],
    },
    {
        "question": "Is shipping free?",
        "expected_source": "faq_1",
        "must_contain": ["free", "500"],
    },
    {
        "question": "Can I return after a month?",
        "expected_source": "faq_2",
        "must_contain": ["14 days"],
    },
    {
        "question": "Can I get a refund?",
        "expected_source": "faq_3",
        "must_contain": ["10 days"],
    },
    {
        "question": "Is credit card accepted?",
        "expected_source": "faq_4",
        "must_contain": ["credit card"],
    },
    {
        "question": "Is cash on delivery available?",
        "expected_source": "faq_5",
        "must_contain": ["cash on delivery", "5000"],
    },
    {
        "question": "How to cancel an order?",
        "expected_source": "faq_6",
        "must_contain": ["My Orders"],
    },
    {
        "question": "What to do if an item arrives damaged?",
        "expected_source": "faq_7",
        "must_contain": ["48 hours"],
    },
    {
        "question": "What are your support hours?",
        "expected_source": "faq_8",
        "must_contain": ["Monday to Saturday", "9 am"],
    },

    # ---- Paraphrased: different words from the FAQ ----
    {
        "question": "Can I get my money back?",
        "expected_source": "faq_3",
        "must_contain": ["10 days"],
    },
    {
        "question": "What if my parcel arrives broken?",
        "expected_source": "faq_7",
        "must_contain": ["48 hours"],
    },
    {
        "question": "When can I talk to someone?",
        "expected_source": "faq_8",
        "must_contain": ["Monday to Saturday"],
    },
    {
        "question": "Do gift cards run out after some time?",
        "expected_source": "faq_9",
        "must_contain": ["never expire"],
    },
    {
        "question": "I want to cancel my order, but it has already shipped.",
        "expected_source": "faq_6",
        "must_contain": ["cannot be cancelled"],
    },

    {"question": "can i get a refund", "expected_source": "faq_3", "must_contain": ["refund"]},
    {"question": "is shipping free", "expected_source": "faq_1", "must_contain": ["500"]},
    {"question": "how do i cancel", "expected_source": "faq_6", "must_contain": ["My Orders"]},

    {"question": "Can I get a refund", "expected_source": "faq_3", "must_contain": ["refund"]},

    # ---- Should refuse: nothing in the FAQ answers these ----
    {
        "question": "Do you sell laptops?",
        "expected_source": None,
        "must_contain": [],
    },
    {
        "question": "What's the weather today?",
        "expected_source": None,
        "must_contain": [],
    },
    {
        "question": "Is there a student discount?",
        "expected_source": None,
        "must_contain": [],
    },
    
    {"question": "Do you accept bitcoin?",           "expected_source": None, "must_contain": []},
    {"question": "Do you ship to Canada?",            "expected_source": None, "must_contain": []},
    {"question": "Can I pay in installments?",        "expected_source": None, "must_contain": []},
    {"question": "Do you deliver on Sundays?",        "expected_source": None, "must_contain": []},
]
