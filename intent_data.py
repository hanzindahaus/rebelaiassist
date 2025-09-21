# This file contains the training data for the chatbot's intent classification.
# By separating this data, we can easily update the chatbot's knowledge
# without modifying the core application logic.

INTENTS_DATA = {
    "intents": [
        {
            "tag": "faq_rebel_active_eligibility",
            "patterns": [
                "Who can join rebel Active?",
                "Can my business sign up for a rebel active account?",
                "Do I have to be 18 to join?",
                "Can I share an account with my family?",
                "Is there an age limit to join?",
                "Can I get a joint membership?",
                "What are the eligibility requirements?",
                "family account"
            ],
            "answers": [
                "To join rebel Active, you need to be 18 or older. Memberships are for individuals and require a unique email and mobile number."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_credit",
            "patterns": [
                "What is rebel credit?",
                "Is credit the same as points?",
                "How do I use my credit?",
                "Does my credit expire?",
                "What happens if I return something I bought with credit?",
                "How is credit different from points?",
                "Can I get cash for my credit?",
                "Can I buy a gift card with credit?",
                "What happens if I return something I bought with a mix of cash and credit?",
                "Tell me about rebel credit",
                "credit expiry",
                "using my credit"
            ],
            "answers": [
                "rebel credit is a promotional reward with an expiry date. It can't be exchanged for cash or gift cards. If you return an item bought with credit, the credit will be returned to your account."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_points_earning",
            "patterns": [
                "How do I earn points?",
                "What don't I earn points on?",
                "How long does it take for points to show up?",
                "What happens to my points if I get a refund?",
                "How are points calculated?",
                "Do I earn points on shipping costs?",
                "How do I earn points online?",
                "How do I earn points in-store?"
            ],
            "answers": [
                "To earn points, be logged in online or provide your details in-store. Points appear within **72 hours**. You won't earn points on gift cards, services, or shipping. Points are reversed on refunds."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_points_expiry",
            "patterns": [
                "Do my points expire?",
                "How long are my points valid for?",
                "Will you warn me before my points expire?",
                "What time do points expire?",
                "When do my points expire?",
                "How will I know if my points are expiring?",
                "Do points last forever?",
                "point expiration",
                "How long do I have to use my points?"
            ],
            "answers": [
                "Your points expire about **6 months** after you earn them. You can check the exact date in the 'My Rewards' section of your account, and we'll email you a reminder before they do."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_communications",
            "patterns": [
                "How can I stop marketing emails?",
                "Can I opt out of all messages?",
                "What are Transactional Messages?",
                "How do I unsubscribe from SMS?",
                "What kind of messages will I receive?",
                "How do you use my data for marketing?",
                "Stop getting texts",
                "Opt out of emails",
                "Manage communication preferences"
            ],
            "answers": [
                "You can unsubscribe from marketing messages via the link in any email or SMS. You will still receive essential messages like **order confirmations**."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_membership_cancellation",
            "patterns": [
                "How do I close my rebel Active account?",
                "Can rebel cancel my membership?",
                "What happens if I don't use my account for a long time?",
                "What happens to my points if my membership is terminated?",
                "What happens when my membership is terminated?",
                "Will you tell me before you terminate my account?",
                "cancel my membership",
                "delete my account",
                "what happens if I close my account",
                "close rebel active account"
            ],
            "answers": [
                "You can cancel your membership via our FAQs page. We may terminate accounts for fraud, rule breaches, or after **5 years** of inactivity, which forfeits any points. We'll aim to notify you if this happens."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_disputes",
            "patterns": [
                "I think my points balance is wrong, what do I do?",
                "How do I make a complaint about the loyalty program?",
                "Who do I contact for help with my account?",
                "What laws govern these terms?",
                "My points are wrong",
                "dispute my points balance",
                "complaint about loyalty program"
            ],
            "answers": [
                "If you have an issue with your points balance or another concern, please contact our customer service team for help."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_contact_us",
            "patterns": [
                "Need help?",
                "How can I contact you?",
                "How do I contact customer service?",
                "What is your phone number?",
                "Is there a contact form?",
                "I need to talk to someone",
                "Talk to a representative",
                "Is there a support email?",
                "Customer support number",
                "customer service phone",
                "live chat",
                "speak to someone"
            ],
            "answers": [
                "You can reach our Customer Care Centre via **webchat**, our **Contact Form**, email at **customercare@rebelsport.com.au**, or by calling **1300 654 502**."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_membership_suspension",
            "patterns": [
                "Why was my membership suspended?",
                "Can you suspend my account?",
                "What happens during a suspension?",
                "Will you warn me before suspending my account?",
                "Why is my account suspended?",
                "account on hold",
                "what does suspension mean?"
            ],
            "answers": [
                "We may suspend an account for security reasons, like suspicious activity. During suspension, you can't use your benefits, but they are restored once the issue is resolved. We'll try to notify you beforehand."
            ],
            "context": "membership",
            "entities": []
        },
        {
            "tag": "faq_rebel_active_terms_changes",
            "patterns": [
                "Do the terms and conditions change?",
                "How will I know if the T&Cs are updated?",
                "What if I don't agree with the new terms?",
                "Where can I find the latest terms?",
                "terms of service update",
                "changes to the policy",
                "where are the terms"
            ],
            "answers": [
                "Our T&Cs can change, and the latest version is always on our website. We'll notify you of major changes. If you don't agree with new terms, you can cancel your membership."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_order_cancellation",
            "patterns": [
                "Can I cancel my order?",
                "How do I cancel an order?",
                "Why was my order cancelled by you?",
                "What's the cancellation policy?",
                "Is it too late to cancel my purchase?",
                "cancel my purchase",
                "stop an order",
                "my order was cancelled"
            ],
            "answers": [
                "To cancel an order, please call us at **1300 654 502** as soon as you can. We may sometimes cancel orders due to stock or pricing issues, and we will notify you if that happens."
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "account_management",
            "patterns": [
                "How do I delete my account?",
                "Can I close my rebel account?",
                "What happens if someone else uses my account?",
                "How do I keep my account secure?",
                "Can I have more than one account?",
                "close account",
                "secure my account",
                "can I have two accounts"
            ],
            "answers": [
                "To close your account, please call us at **1300 654 502**. For security, use a strong, unique password. Please note we only allow **one account per person**."
            ],
            "context": "account",
            "entities": [
                "account_email"
            ]
        },
        {
            "tag": "faq_delivery_restrictions",
            "patterns": [
                "Do you ship internationally?",
                "Can you deliver to New Zealand?",
                "Why can't this item be delivered?",
                "Are there any products you don't deliver?",
                "ship to US",
                "international shipping",
                "why won't this ship to me"
            ],
            "answers": [
                "We deliver **within Australia** from our Australian website. For delivery to New Zealand, please use our NZ site. Some items may have delivery restrictions."
            ],
            "context": "support",
            "entities": [
                "location",
                "product_name"
            ]
        },
        {
            "tag": "faq_pricing_policy",
            "patterns": [
                "Is the price online the same as in-store?",
                "Why is the price different on the website?",
                "What currency are the prices in?",
                "Are there extra fees for bulky items?",
                "online vs in-store price",
                "are prices in AUD",
                "bulky item fee"
            ],
            "answers": [
                "Online and in-store prices may differ. All prices are in **Australian Dollars (AUD)** and include GST. Any extra fees for things like bulky items are shown at checkout."
            ],
            "context": "sales",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_donations",
            "patterns": [
                "How do the online donations work?",
                "Can I get a refund on a donation?",
                "Can I use a gift card to make a donation?",
                "Does my donation to Lifeline count towards free shipping?",
                "donate to lifeline",
                "refund donation",
                "use gift card for donation"
            ],
            "answers": [
                "100% of your online donation goes to our charity partner. Please note that donations are **non-refundable**, cannot be made with a gift card, and do not count towards free shipping."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_site_access_rules",
            "patterns": [
                "What if the website is down?",
                "Do I need my parent's permission to use the site?",
                "Is the website always available?",
                "Who can use the website?",
                "age to use website",
                "is the site down"
            ],
            "answers": [
                "If you're under 18, please get a parent's consent to use our site. Access may be temporarily unavailable for maintenance."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_checkout_options",
            "patterns": [
                "Do I need an account to buy something?",
                "Can I checkout as a guest?",
                "What's the difference between guest checkout and an account?",
                "guest checkout",
                "do I need to register"
            ],
            "answers": [
                "Yes, you can check out as a guest. Creating a free rebel Active account can make future checkouts faster."
            ],
            "context": "sales",
            "entities": []
        },
        {
            "tag": "faq_order_rejection",
            "patterns": [
                "Can you refuse my order?",
                "Why would you reject an order?",
                "Do you limit how much I can buy?",
                "Are there purchase limits?",
                "why was my order rejected",
                "purchase limits"
            ],
            "answers": [
                "We may reject or limit orders, often to prevent commercial resale. If your order is affected, we will notify you."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_marketing_emails",
            "patterns": [
                "How do I unsubscribe from emails?",
                "Will you send me product review emails?",
                "Can I stop marketing messages?",
                "How to opt out of SMS messages",
                "unsubscribe from marketing",
                "stop getting promotional emails"
            ],
            "answers": [
                "You can opt out of marketing emails using the 'unsubscribe' link in any email. You will still receive essential order updates."
            ],
            "context": "account",
            "entities": [
                "communication_channel"
            ]
        },
        {
            "tag": "faq_intellectual_property",
            "patterns": [
                "Can I use your logo?",
                "Is the content on your website copyrighted?",
                "Am I allowed to use pictures from your site?",
                "can I use your images",
                "copyright policy"
            ],
            "answers": [
                "All content on our site is our intellectual property. Please do not use it without our **written permission**."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_customer_feedback",
            "patterns": [
                "What are the rules for writing a review?",
                "What happens to the feedback I provide?",
                "Where can I leave a product review?",
                "leave a review",
                "feedback rules"
            ],
            "answers": [
                "We welcome your feedback! When leaving a review, please avoid profanity, competitor mentions, or personal info. By submitting, you grant us rights to use your feedback."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_fangear_import",
            "patterns": [
                "Do I have to pay import duties on Fan Gear?",
                "What is the GST on imported items?",
                "Tell me about the tax on Online Only Fangear.",
                "import tax on fangear",
                "GST for online only items"
            ],
            "answers": [
                "For 'Online Only Fangear', import duties may apply on items over **$1,000 AUD**, and GST may apply on items **$1,000 AUD or less**."
            ],
            "context": "sales",
            "entities": []
        },
        {
            "tag": "faq_website_rules",
            "patterns": [
                "What am I not allowed to do on your website?",
                "Are there rules for using the site?",
                "Can I use a bot to browse your site?",
                "website terms of use",
                "rules for using the site"
            ],
            "answers": [
                "When using our site, please provide accurate information and follow all laws. Do not commit fraud, upload viruses, or use bots."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_how_to_content_safety",
            "patterns": [
                "Are the 'how-to' videos on your site safe?",
                "What if I get hurt following a guide on your website?",
                "Do I need an expert for the DIY content?",
                "safety disclaimer",
                "are how-to guides safe"
            ],
            "answers": [
                "Our 'how-to' guides are for informational purposes. Your safety is your responsibility. We recommend seeking expert advice and following all product instructions."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_account_suspension",
            "patterns": [
                "Why was my account suspended?",
                "Can you terminate my account?",
                "Under what conditions would you close an account?",
                "account suspended",
                "why is my account blocked"
            ],
            "answers": [
                "We may suspend or terminate accounts for security reasons, such as suspected fraud or a breach of our terms."
            ],
            "context": "account",
            "entities": []
        },
        {
            "tag": "faq_policy_location",
            "patterns": [
                "Where can I find your Returns Policy?",
                "What is your privacy policy?",
                "Where are the full Terms and Conditions?",
                "where is the returns policy",
                "link to privacy policy"
            ],
            "answers": [
                "Our full **Returns Policy** and **Privacy Policy** are available on our website as part of our Terms and Conditions."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_policy_effective_date",
            "patterns": [
                "When was this policy updated?",
                "What is the effective date of the policy?",
                "Does this apply to my purchase?",
                "When did these terms start?",
                "when did this policy start",
                "policy update date"
            ],
            "answers": [
                "This policy was last updated on **21st July 2025** and applies to all purchases made on or after that date."
            ],
            "context": "legal",
            "entities": []
        },
        {
            "tag": "faq_delivery_free_shipping",
            "patterns": [
                "How does free delivery work?",
                "Is shipping free over $150?",
                "What are the conditions for free delivery?",
                "Does the free delivery offer apply to everything?",
                "Is express delivery free?",
                "free shipping over 150",
                "does express shipping cost extra"
            ],
            "answers": [
                "We offer **free Standard Delivery** on eligible orders over $150. This excludes bulky items and Express Delivery."
            ],
            "context": "support",
            "entities": [
                "price"
            ]
        },
        {
            "tag": "faq_delivery_tracking",
            "patterns": [
                "How can I track my order?",
                "Where is my order?",
                "I want to track my package.",
                "When will I get my tracking number?",
                "My tracking number isn't working.",
                "track my delivery",
                "where's my stuff",
                "My order is late",
                "What if my order doesn't arrive on time?"
            ],
            "answers": [
                "Once your order ships, we'll send you a **tracking link**. It may take 24-48 hours to become active. If your order is late, please check the tracking link first before contacting support."
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "faq_delivery_bulky_items",
            "patterns": [
                "What is considered a bulky item?",
                "How are shipping costs for bulky items calculated?",
                "Are there delivery restrictions for bulky products?",
                "Why is there an extra shipping charge?",
                "Do you deliver bulky items everywhere?",
                "shipping for heavy items",
                "bulky item delivery fee",
                "delivery for a large TV",
                "shipping a fridge"
            ],
            "answers": [
                "Bulky items (like large TVs or fridges) have an extra shipping cost calculated at checkout. Add-ons like **installation** and **removal** are available for some items. Delivery may be restricted in some remote areas."
            ],
            "context": "support",
            "entities": [
                "location",
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_standard",
            "patterns": [
                "What is standard delivery?",
                "How does standard shipping work?",
                "Who delivers standard orders?",
                "Do I need to sign for my delivery?",
                "What happens if I'm not home for a standard delivery?",
                "Tell me about standard post",
                "What is Australia Post delivery?",
                "Tell me about eParcel"
            ],
            "answers": [
                "Standard Delivery is handled by **Australia Post eParcel** and usually requires a signature. If you're not home, a card will be left for pickup at a Post Office. You can manage preferences with a MyPost account."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_delivery_express",
            "patterns": [
                "Do you offer express delivery?",
                "How fast is express shipping?",
                "Can I get next day delivery?",
                "Tell me about express post",
                "What's the cut-off for express delivery?",
                "Tell me about Express eParcel"
            ],
            "answers": [
                "Yes, we offer Express Delivery via **Australia Post Express eParcel**. Next-business-day delivery is available for most metro areas if ordered before the cut-off. A signature is required."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_courier",
            "patterns": [
                "What is courier delivery?",
                "Who are your courier partners?",
                "What happens if I miss a courier delivery?",
                "Do I need to sign for a courier delivery?",
                "Tell me about Allied Express delivery",
                "Who delivers my stuff if it's not AusPost?"
            ],
            "answers": [
                "Courier Delivery is handled by partners like **Allied Express** or **StarTrack** and requires a signature. If you're not home, a card will be left to arrange re-delivery. 'Authority to Leave' is sometimes an option, at your own risk."
            ],
            "context": "support",
            "entities": [
                "organization"
            ]
        },
        {
            "tag": "faq_delivery_same_day",
            "patterns": [
                "Can I get my order today?",
                "Do you have same day delivery?",
                "What's the cut-off for same day delivery?",
                "Is same day delivery available in my area?"
            ],
            "answers": [
                "Yes, Same Day Delivery is available in select metro areas for eligible orders placed before **12pm on weekdays**. Enter your postcode at checkout to see if you're eligible."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_scheduled",
            "patterns": [
                "Can I schedule my delivery?",
                "Can I choose a delivery time?",
                "How does scheduled delivery work?",
                "I want to pick a delivery day",
                "book a delivery time for my TV"
            ],
            "answers": [
                "Yes, for many large items you can select a specific **delivery day and time window** at checkout to make receiving your order easier."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_authority_to_leave",
            "patterns": [
                "Can my delivery be left in a safe location?",
                "Can you leave my parcel if I'm not home?",
                "What is authority to leave?",
                "safe drop",
                "leave package at door",
                "ATL delivery"
            ],
            "answers": [
                "Yes, you can authorize items to be left in a safe place. For Australia Post, use your **MyPost account**. For couriers, you can grant 'Authority to Leave'. Please note this is at your own risk."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_digital",
            "patterns": [
                "What is digital delivery?",
                "How do I get my digital download?",
                "When will I get my game code?",
                "delivery for software",
                "email delivery for my game",
                "How are digital products delivered?"
            ],
            "answers": [
                "Digital products like software or games are delivered via email. You'll receive a **download link or activation code**, usually within 3 hours of your order."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_uber",
            "patterns": [
                "How do Uber deliveries work?",
                "Can I get my order delivered by Uber?",
                "How fast is Uber delivery?",
                "Tell me about 2-hour delivery",
                "Is Uber delivery available for me?"
            ],
            "answers": [
                "Our Uber delivery option gets your order to you within a **2-hour window**. It's available for eligible items in select metro areas and requires someone to be present to receive it."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_remote",
            "patterns": [
                "Do you deliver to remote locations?",
                "Can you ship to a remote island?",
                "delivery to regional areas",
                "Why can't you deliver to my postcode?",
                "Do you deliver everywhere in Australia?"
            ],
            "answers": [
                "We deliver to most of Australia, but some remote locations may be excluded, especially for bulky items. If we can't deliver to you, we will contact you to find a solution or provide a refund."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_appliance_addons",
            "patterns": [
                "Can you remove my old fridge?",
                "Do you install new washing machines?",
                "Will you unpack my new appliance?",
                "What are the home appliance delivery add-ons?",
                "appliance installation service",
                "old appliance removal"
            ],
            "answers": [
                "Yes, for many home appliances we offer paid add-on services like unpacking, connection, and removal of your old unit. You can select these options at checkout for eligible items."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_appliance_preparation",
            "patterns": [
                "How do I prepare for my appliance delivery?",
                "What do I need to do before my fridge arrives?",
                "Is there a checklist for appliance delivery?",
                "preparing for a large delivery",
                "appliance delivery checklist"
            ],
            "answers": [
                "To prepare for an appliance delivery, please ensure a **clear path**, protect your floors, and have someone **over 18** home to sign. It's also helpful to disconnect your old appliance and check dimensions."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_po_box",
            "patterns": [
                "Can you deliver to a PO Box?",
                "Do you ship to parcel lockers?",
                "Can I use a PO Box address for my order?",
                "delivery to a locked bag or RMB",
                "Can I get a TV delivered to a PO Box?"
            ],
            "answers": [
                "Yes, we can deliver small items to PO Boxes and Parcel Lockers. However, **large and bulky items** require a physical street address for courier delivery."
            ],
            "context": "support",
            "entities": [
                "location",
                "product_name"
            ]
        },
        {
            "tag": "faq_delivery_time_estimate",
            "patterns": [
                "How are delivery times calculated?",
                "What does 'estimated delivery time' mean?",
                "Are delivery times guaranteed?",
                "Why is the delivery estimate a range?",
                "delivery time calculation"
            ],
            "answers": [
                "Our delivery times are estimated in **business days** based on your location and stock availability. These are estimates, not guarantees, as delays can occur."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_delivery_missed",
            "patterns": [
                "What happens if I'm not home for my delivery?",
                "I missed my delivery, what now?",
                "What if I'm not there to sign for the package?",
                "missed courier delivery",
                "not home for AusPost"
            ],
            "answers": [
                "If you miss a delivery, **Australia Post** will leave a card for pickup at a Post Office. **Other couriers** will leave a card to arrange re-delivery. Uber deliveries require someone to be present."
            ],
            "context": "support",
            "entities": []
        },
        {
            "tag": "faq_delivery_preorder",
            "patterns": [
                "When will I get my pre-order?",
                "How are pre-orders delivered?",
                "Will my pre-order arrive on release day?",
                "pre-order shipping",
                "pre-order tracking"
            ],
            "answers": [
                "We aim to ship pre-orders to arrive on or near the release date. You'll get a tracking number once it ships. Delivery times vary by location."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_click_and_collect",
            "patterns": [
                "How does Click & Collect work?",
                "Can I pick up my order from a store?",
                "When will my Click & Collect order be ready?",
                "What do I need to bring to collect my order?",
                "How long do I have to pick up my order?",
                "Can someone else collect my order for me?",
                "Tell me about click and collect",
                "in-store pickup"
            ],
            "answers": [
                "With Click & Collect, you can order online and pick up from your local store. We'll email you when it's ready. To collect, bring your ID and order confirmation. You have 21 days to pick it up. Someone else can collect for you if they have the confirmation email and your permission."
            ],
            "context": "support",
            "entities": [
                "order_id",
                "location"
            ]
        },
        {
            "tag": "faq_gift_cards",
            "patterns": [
                "Where can I buy a gift card?",
                "How do I use a gift card online?",
                "How do I check my gift card balance?",
                "Do rebel gift cards expire?",
                "Can I get a refund on a gift card?",
                "Can I use multiple gift cards on one order?",
                "What happens if I lose my gift card?",
                "gift card balance check",
                "gift card expiry"
            ],
            "answers": [
                "You can buy physical and eGift cards online or in-store. To use one, enter the card number and PIN at checkout. You can check your balance online. Gift cards are valid for 3 years and should be treated like cash, as they cannot be replaced if lost."
            ],
            "context": "sales",
            "entities": [
                "gift_card_number"
            ]
        },
        {
            "tag": "faq_stock_availability",
            "patterns": [
                "How can I check if an item is in stock at a store?",
                "Is this product available near me?",
                "The website says out of stock, will you get more?",
                "How to check stock availability",
                "in-stock checker",
                "What if an item is out of stock online?"
            ],
            "answers": [
                "On the product page, you can check stock levels for your local stores. If an item is out of stock online, you can use the 'Find in Store' feature. We can't always guarantee when an item will be restocked."
            ],
            "context": "sales",
            "entities": [
                "product_name",
                "location"
            ]
        },
        {
            "tag": "faq_product_recalls",
            "patterns": [
                "What happens if a product I bought is recalled?",
                "How do I find out about product recalls?",
                "Where is the list of recalled products?",
                "product recall information",
                "safety recall"
            ],
            "answers": [
                "For information on current and past product recalls, please visit the 'Product Recalls' page on our website. If you have purchased a recalled item, please follow the instructions provided there."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "return_policy_general",
            "patterns": [
                "How do I return an item?",
                "What is your return policy?",
                "I want to make a return",
                "Can I return my shoes?",
                "I need to return something I bought",
                "Tell me about returns",
                "General returns information"
            ],
            "answers": [
                "You can return items within 30 days for a change of mind, or if an item is faulty. Most items can be returned in-store, or online orders can be posted back. To give you the right information, could you tell me if your return is for a faulty item or a change of mind?"
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "faq_returns_policy_change_of_mind",
            "patterns": [
                "What is the return policy for change of mind?",
                "I bought the wrong size, can I return it?",
                "How long do I have to return an item if I change my mind?",
                "Can I return something if I just don't want it anymore?",
                "change of mind returns",
                "return policy for unwanted items",
                "30 day return policy"
            ],
            "answers": [
                "For a change of mind return, you have 30 days from the date of purchase. The product must be unworn, unwashed, and in its original condition and packaging with all tags and seals intact. You'll need to provide proof of purchase, like a receipt or bank statement. Please note that shipping fees for change of mind returns are non-refundable."
            ],
            "context": "support",
            "entities": [
                "product_name",
                "order_id"
            ]
        },
        {
            "tag": "faq_returns_policy_faulty_items",
            "patterns": [
                "My item is broken, can I return it?",
                "What do I do if I receive a faulty product?",
                "The product I bought is defective.",
                "How do I return a faulty item?",
                "warranty claim",
                "return a broken product",
                "My item is damaged",
                "I was sent the wrong thing"
            ],
            "answers": [
                "In accordance with Australian Consumer Law, if a product is faulty, damaged, or incorrect, we will offer a refund, exchange, or repair. For a major failure, you are entitled to a replacement or refund. For other failures, we will repair or replace the item. Please bring it in-store or contact our Customer Care team for an assessment. Misuse or substantial modification of a product may affect your claim."
            ],
            "context": "support",
            "entities": [
                "product_name",
                "order_id"
            ]
        },
        {
            "tag": "faq_returns_policy_exceptions",
            "patterns": [
                "What items cannot be returned?",
                "Can I return underwear or swimwear?",
                "Can I return a custom-made item?",
                "Are there any exceptions to the return policy?",
                "non-returnable items",
                "Can I return a gift card?",
                "Can I return socks or water bottles?",
                "Can I return something that was installed?"
            ],
            "answers": [
                "For a change of mind, we cannot accept returns on certain items. This includes tailor-made orders, underwear, thermals, socks, water bottles, food/health products, gift cards, and items that have been professionally installed. This does not affect your rights for faulty items."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_returns_how_to",
            "patterns": [
                "How do I actually return something?",
                "What is the process for a return?",
                "Can I return an online order in-store?",
                "How do I mail back a return?",
                "What are the ways to return an item?",
                "How to return or exchange"
            ],
            "answers": [
                "You can return or exchange most items at any rebel store, even if purchased online (some 'Online Only' products are excluded). For online orders, you can also return items by post, but exchanges are not available via post. A shipping fee may apply for returns."
            ],
            "context": "support",
            "entities": [
                "product_name",
                "order_id"
            ]
        },
        {
            "tag": "faq_returns_bulky_items",
            "patterns": [
                "How do I return a large item like a treadmill?",
                "What's the process for returning a home gym?",
                "Can I return a bulky item?",
                "I need to return an exercise bike",
                "returning bulky items"
            ],
            "answers": [
                "For bulky products like treadmills, exercise bikes, and home gyms, please contact our Customer Care Centre before attempting a return. They will help assess the item and advise on the correct process, which may include an on-site inspection."
            ],
            "context": "support",
            "entities": [
                "product_name"
            ]
        },
        {
            "tag": "faq_returns_refund_process",
            "patterns": [
                "How do I get my money back?",
                "How long does a refund take?",
                "Will I get my delivery fee back?",
                "What happens to my loyalty points if I get a refund?",
                "How are refunds processed?",
                "Receiving a refund"
            ],
            "answers": [
                "Refunds are processed to your original payment method, or a new gift card if you paid with one. It typically takes up to 7 days after we receive the returned product. For change of mind returns, delivery charges are non-refundable, and any rebel Active credits earned may be reversed."
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "faq_returns_proof_of_purchase",
            "patterns": [
                "What proof of purchase do I need?",
                "Do I need a receipt to return something?",
                "I lost my receipt, can I still make a return?",
                "What if I don't have a receipt?"
            ],
            "answers": [
                "Yes, we require proof of purchase for any return or exchange. This can be a receipt, but we can also accept an extract of a bank statement or your transaction history to find the purchase in our system."
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "goodbye",
            "patterns": [
                "Bye",
                "Goodbye",
                "See you later",
                "Thanks, bye",
                "That's all",
                "End conversation",
                "Farewell",
                "cya",
                "talk to you later"
            ],
            "answers": [
                "Goodbye! Have a great day.",
                "Thanks for chatting! Feel free to reach out anytime.",
                "Farewell! Take care."
            ],
            "context": "closing",
            "entities": []
        },
        {
            "tag": "product_inquiry",
            "patterns": [
                "Tell me about your products",
                "What do you sell?",
                "Show me running shoes",
                "I want to buy a basketball",
                "What's available in training gear?",
                "Product catalog",
                "I'm looking for a yoga mat",
                "Do you have any treadmills in stock?",
                "What kind of weights do you have?",
                "do you sell...",
                "looking for...",
                "can you tell me about..."
            ],
            "answers": [],
            "context": "business",
            "entities": [
                "product_name",
                "category",
                "price_range"
            ]
        },
        {
            "tag": "order_status",
            "patterns": [
                "Where is my order?",
                "Track my package",
                "What's the status of my delivery?",
                "Can I check on my order?",
                "When will my stuff get here?",
                "I want to track my order"
            ],
            "answers": [
                "I can certainly help with that. What is your **order ID**?",
                "To check your order status, could you please provide the **order number**?"
            ],
            "context": "support",
            "entities": [
                "order_id"
            ]
        },
        {
            "tag": "faq_shipping",
            "patterns": [
                "How much is shipping?",
                "Do you deliver to my area?",
                "When will my order arrive?",
                "What are the delivery options?",
                "Tell me about shipping costs",
                "How long does delivery take?",
                "shipping options",
                "delivery time"
            ],
            "answers": [
                "Standard shipping is $10, or **free for orders over $150**. We deliver Australia-wide in **2-5 business days**. Express options are also available."
            ],
            "context": "support",
            "entities": [
                "location"
            ]
        },
        {
            "tag": "faq_payment",
            "patterns": [
                "What payment methods do you accept?",
                "Can I use Afterpay?",
                "Do you take PayPal?",
                "How can I pay?",
                "What are the payment options?",
                "can I pay with afterpay",
                "do you accept paypal"
            ],
            "answers": [
                "We accept major **credit cards**, **PayPal**, and **Afterpay** online. In-store, we also accept cash and EFTPOS."
            ],
            "context": "sales",
            "entities": [
                "payment_method"
            ]
        },
        {
            "tag": "faq_price_match",
            "patterns": [
                "Do you price match?",
                "What is your price promise?",
                "I found a cheaper price elsewhere",
                "How does price matching work?",
                "Can you match a competitor's price?",
                "price promise",
                "match competitor price"
            ],
            "answers": [
                "Yes, we'll match a competitor's price on an identical, in-stock item. This excludes clearance items. Just show us the ad!"
            ],
            "context": "sales",
            "entities": [
                "product_name",
                "price"
            ]
        },
        {
            "tag": "faq_rebel_active",
            "patterns": [
                "Tell me about rebel active",
                "How do I join the loyalty program?",
                "What are the benefits of being a member?",
                "I have a question about my rebel active account",
                "What is the rebel membership?"
            ],
            "answers": [
                "rebel active is our free loyalty program. Members get exclusive offers and early sale access. You can sign up for free online or in-store."
            ],
            "context": "membership",
            "entities": [
                "account_id"
            ]
        },
        {
            "tag": "faq_privacy",
            "patterns": [
                "What is your privacy policy?",
                "How do you use my data?",
                "Is my information safe?",
                "Tell me about data privacy",
                "privacy statement",
                "how is my information used"
            ],
            "answers": [
                "We take your privacy seriously. Our policy, available on our website, explains how we collect, use, and protect your data."
            ],
            "context": "policy",
            "entities": [
                "data_type"
            ]
        },
        {
            "tag": "faq_about_us",
            "patterns": [
                "Who is Rebel Sport?",
                "Tell me about your company",
                "What is your story?",
                "What does Rebel do?",
                "who are you",
                "company info"
            ],
            "answers": [
                "Rebel is Australia's leading sports retailer. We provide the best products from top brands to support your love of sport and fitness."
            ],
            "context": "general",
            "entities": []
        },
        {
            "tag": "faq_store_locations",
            "patterns": [
                "Where are your stores located?",
                "Find a store near me",
                "What are your store hours?",
                "Are you open today?",
                "Store locator"
            ],
            "answers": [
                "Find store locations, hours, and contact details using the **store locator** on our website. We recommend checking online for the most current information as hours can vary."
            ],
            "context": "sales",
            "entities": [
                "location",
                "city"
            ]
        },
        {
            "tag": "complaint",
            "patterns": [
                "I'm not satisfied with my purchase",
                "The service was poor",
                "I want to make a complaint",
                "I'm very disappointed",
                "This is terrible",
                "I had a bad experience",
                "I want a refund for my order",
                "Unsatisfied with the product",
                "This is unacceptable"
            ],
            "answers": [],
            "context": "complaint",
            "entities": [
                "issue_description",
                "date",
                "order_id"
            ]
        },
        {
            "tag": "escalation",
            "patterns": [
                "I need to speak to a human",
                "Can I talk to a person?",
                "Connect me with customer service",
                "This isn't helping, I need a real person",
                "Escalate this issue",
                "I want to talk to a manager",
                "Transfer me to an agent",
                "speak to a human agent",
                "connect me to a person"
            ],
            "answers": [
                "I understand. Let me connect you to a team member who can help. Please hold on for a moment."
            ],
            "context": "escalation",
            "entities": []
        },
        {
            "tag": "ethics_transparency",
            "patterns": [
                "How do you ensure fairness?",
                "What are your ethical guidelines?",
                "Tell me about your AI's transparency",
                "How is my data used by this bot?",
                "Is this chatbot biased?",
                "Are you a real person?",
                "What are your AI's limitations?",
                "How do you handle my private information?",
                "are you an AI",
                "how do you work",
                "data privacy"
            ],
            "answers": [
                "I'm a Rebel Sport AI assistant, designed to provide information based on our official policies. For details on data handling, please see our privacy policy.",
                "As an AI, I'm built to be helpful and unbiased. If I can't answer your question, I can connect you to a human team member."
            ],
            "context": "policy",
            "entities": []
        }
    ]
}