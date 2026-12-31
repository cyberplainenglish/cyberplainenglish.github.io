"""Build the written guide pages (one per video) from the text below.

Run `python3 scripts/guides.py` after editing. It writes guides/, guides.json and sitemap.xml.
To add a guide, add an entry at the top of GUIDES with the YouTube video id.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://cyberplainenglish.com/"
PUBLISHED = ("2026-12-30", "December 30, 2026")

APPLE_UNKNOWN = ("Apple: messages from unknown senders", "https://support.apple.com/en-us/125068")
APPLE_STOLEN = ("Apple: Stolen Device Protection", "https://support.apple.com/120340")
ANDROID_THEFT = ("Android: theft protection", "https://www.android.com/intl/en_in/articles/android-theft-protection/")
FBI_TOLL = ("FBI IC3 warning about toll texts", "https://ic3.gov/PSA/2024/PSA240412")
FCC_SPOOF = ("FCC: caller ID spoofing", "https://fcc.gov/spoofing")
IOS_FIX = ("Malwarebytes: Apple fixes exploited iPhone flaw", "https://www.malwarebytes.com/blog/bugs/2026/12/apple-fixes-exploited-iphone-flaw-in-latest-security-update")
AI_LOSSES = ("Malwarebytes: FBI figures on AI scam losses", "https://www.malwarebytes.com/blog/news/2026/06/americans-lost-nearly-900-million-to-ai-powered-scams-fbi-says")

# slug, video id, title, description, what is going on, steps, if it already happened, sources
GUIDES = [
 ("call-from-your-own-number", "0s1N9PDHbzo", "Your own number is calling you? Don't answer",
  "A call that shows your own phone number is faked caller ID. Here is what to do.",
  ["Caller ID can be faked, even to show your own number. Scammers use it to get you curious enough to pick up."],
  ["Don't answer.", "If you did answer, hang up.", "Don't press any buttons, even if a recording says it will stop the calls.", "Put a password on your voicemail."],
  "If you pressed a button or shared anything, don't respond to follow-up calls. Call your phone company using the number on your bill or in its app.",
  [FCC_SPOOF]),
 ("parking-meter-qr-scam", "i0GPdQTncT8", "Parking meter QR code scam: check before you scan",
  "Fake QR stickers on parking meters lead to fake payment pages. How to pay safely.",
  ["Scammers stick their own QR codes on parking meters. Scanning one opens a page that looks like a parking app, and the card details you type go to them."],
  ["Don't scan the QR code on a meter.", "Pay with your city's official parking app from the App Store or Google Play.", "Or pay at the meter itself.", "If a code looks like a sticker, treat it as fake."],
  "If you entered your card on a page from a meter code, call your bank using the number on the card, freeze it and dispute charges you don't recognize.", []),
 ("fake-captcha-clickfix", "qj5gDOQp6Bo", "Fake \"I'm not a robot\" check: the ClickFix scam",
  "A fake CAPTCHA that asks you to paste a command installs malware. How to spot it.",
  ["This trick is called ClickFix. Clicking the box secretly copies a command to your clipboard. The page then tells you to press Windows + R, paste and hit Enter, which runs the command and installs malware."],
  ["Close the tab if a \"verification\" asks you to type or paste anything.", "Remember the rule: a real CAPTCHA never asks you to open Run, Terminal, Command Prompt or PowerShell."],
  "If you ran the command, disconnect from Wi-Fi, run a full antivirus scan, and change your passwords from a different device.", []),
 ("sim-swap-protection", "_qRCEWDXJ80", "SIM swap protection: lock your phone number",
  "Stop someone moving your phone number to their SIM. Free locks at Verizon, AT&T and T-Mobile.",
  ["In a SIM swap, a criminal talks your carrier into moving your number to their SIM card. Your texts, login codes and bank alerts then go to them. A phone that suddenly shows no service can be a sign."],
  ["Verizon: turn on SIM Protection and Number Lock in the My Verizon app, for each line.", "AT&T: turn on Wireless Account Lock in the AT&T app.", "T-Mobile: turn on SIM Protection and Port Out Protection in the T-Life app or on T-Mobile.com.", "Getting a new phone? Unlock, switch, then lock again."],
  "If your service drops for no reason, call your carrier from another phone right away, then call your bank and change your important passwords.", []),
 ("google-passkey", "IL0GiHwHxi0", "Set up a Google passkey so fake login pages can't steal your password",
  "A passkey signs you in to Google with your face, fingerprint or screen lock, with nothing to type.",
  ["Phishing works because you type your password into a page that only looks real. A passkey uses your face, fingerprint or screen lock, and only works on the real site."],
  ["Go to <a href=\"https://myaccount.google.com/signinoptions/passkeys\">myaccount.google.com/signinoptions/passkeys</a>.", "Tap Create a passkey.", "Unlock your device when asked.", "Do it on your phone and your laptop."],
  "If you already typed your password into a page you don't trust, change it from Google's own site and sign out devices you don't recognize.", []),
 ("whatsapp-verification-code-scam", "ngoeT_LNhjE", "WhatsApp code scam: never forward your 6-digit code",
  "\"I sent you my code by mistake\" steals WhatsApp accounts. Turn on two-step verification.",
  ["A scammer tries to register WhatsApp with your number, so WhatsApp texts you a 6-digit code. Then a message, often from a friend's hacked account, asks you to forward it. If you do, they take over your account."],
  ["Never forward a verification code to anyone.", "In WhatsApp, open Settings, then Account, then Two-step verification, and turn it on.", "Choose a 6-digit PIN and add a backup email."],
  "If you sent the code, register your number again in WhatsApp right away, and warn your contacts not to act on messages from your account.", []),
 ("android-theft-protection", "dwrgfFE0T3I", "Android theft protection: 3 settings to turn on",
  "Turn on Theft Detection Lock, Offline Device Lock and Remote Lock on Android.",
  ["These Android settings lock your screen if the phone is snatched or taken offline, and let you lock it from a browser. The first two need Android 10 or newer."],
  ["Open Settings, then Google, then All services, then Theft protection.", "Turn on Theft Detection Lock, which locks the screen if it senses the phone being grabbed.", "Turn on Offline Device Lock, which locks the screen if a thief cuts the connection.", "Set up Remote Lock, so you can lock the phone using your phone number. It also needs a screen lock and Find My Device."],
  "If your phone is stolen, lock it remotely, call your carrier to block the SIM, and change your Google password.", [ANDROID_THEFT]),
 ("iphone-screen-unknown-senders", "vZwEIZ8gPVU", "Hide scam texts on iPhone with Screen Unknown Senders",
  "An iPhone setting that moves texts from unsaved numbers into their own list.",
  ["Most scam texts come from numbers you've never saved. Screen Unknown Senders puts those messages in a separate list instead of your main one. It is generally off unless you turn it on."],
  ["Open Settings, then Apps, then Messages.", "Scroll to Unknown Senders and turn on Screen Unknown Senders.", "Check that list now and then. If a real person is in it, open the message and tap Mark as Known."],
  "If you already tapped a link and entered card or password details, call your bank and change that password from the real site.", [APPLE_UNKNOWN]),
 ("ios-27-3-1-security-update", "FXOIdf7ZVM4", "iOS 27.3.1 security update: what to install",
  "Apple's December 2026 iPhone security fix and how to install it.",
  ["In December 2026 Apple fixed a flaw that it said may have been used in an extremely sophisticated attack against specific people. Most people weren't the target, but it is worth updating. Newer updates may have replaced this one, so install the latest version offered to you."],
  ["Open Settings, then General, then Software Update, and install what is offered.", "iPhone 11 or newer: iOS 27.3.1 or later.", "iPhone XS and XR: iOS 18.7.13 or later.", "Turn on Automatic Updates."],
  "If you think you were targeted, for example because Apple sent you a threat notification, get expert help before wiping the phone.", [IOS_FIX]),
 ("fake-bank-call", "3VDMQjswpBg", "Fake bank calls: your bank's real number can be faked",
  "A scam call can show your bank's real number. Hang up and call the number on your card.",
  ["Caller ID can be faked to show your bank's real number. The caller reports a suspicious charge, then asks you to read back a code, approve a login or move money to a \"safe account\"."],
  ["Hang up, even if the number looks right.", "Call your bank using the number on the back of your card, or through its app.", "Never read out a code or approve a sign-in you didn't start."],
  "If you shared a code or moved money, call your bank's fraud line right now.", [FCC_SPOOF]),
 ("ai-voice-clone-scam", "3Mylvcut2f8", "AI voice clone scams: set a family safe word",
  "Scammers can copy a relative's voice. How to check a panicked call asking for money.",
  ["Scammers can copy a voice from a short clip posted online, then call a relative sounding upset and asking for money now. Americans reported about $893 million in losses to AI-related scams in 2025, according to FBI figures."],
  ["Hang up and call the person back on the number you already have saved.", "Agree on a family safe word, tell it in person, and never post it.", "Treat any demand for gift cards, crypto or a wire transfer as a scam."],
  "If you paid, contact your bank or the payment company at once and report it at <a href=\"https://www.ic3.gov/\">ic3.gov</a>.", [AI_LOSSES]),
 ("iphone-stolen-device-protection", "sVagIGoT-es", "iPhone Stolen Device Protection: your passcode shouldn't be enough",
  "Turn on Stolen Device Protection so a thief with your passcode can't take over your iPhone.",
  ["A thief who watches you type your passcode and then grabs the phone can try to change your account password and lock you out. Stolen Device Protection asks for Face ID or Touch ID, and makes big changes wait an hour. It may already be on, so check."],
  ["Open Settings, then Face ID & Passcode, and enter your passcode.", "Tap Stolen Device Protection and turn it on.", "Under Require Security Delay, choose Always for the most protection."],
  "If your iPhone is stolen, mark it as lost from another device and change your Apple Account password.", [APPLE_STOLEN]),
 ("unpaid-toll-text-scam", "mVkw20li3Ow", "Unpaid toll text scam: don't tap the link",
  "That \"unpaid toll\" text is a scam. How to check what you owe and report it.",
  ["The text says you owe a few dollars and threatens a late fee. The link opens a fake payment page that takes your card number."],
  ["Don't tap the link.", "Check your account through the toll agency's own app or website, typed yourself.", "Report the text: Report Junk on iPhone, or Block and report spam on Android.", "Forward it to 7726 (SPAM) so your carrier gets it."],
  "If you entered card details, call your bank, freeze the card and dispute charges you don't recognize. Report it at <a href=\"https://www.ic3.gov/\">ic3.gov</a>.", [FBI_TOLL]),
]

e = html.escape
PROFILES = '<a href="/">Home</a><a href="/guides/">Scam guides</a><a href="/links/">Links</a><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Service</a><a class="yt" href="https://www.youtube.com/t/terms"><svg viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#FF0000"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg> Uses YouTube API Services</a>'


def page(path, title, desc, body, ld=None):
    t, d = e(title + " | Cyber Plain English"), e(desc)
    head = [f"<title>{t}</title>", f'<meta name="description" content="{d}">', f'<link rel="canonical" href="{BASE}{path}">',
            f'<meta property="og:title" content="{t}">', f'<meta property="og:description" content="{d}">',
            f'<meta property="og:url" content="{BASE}{path}">', f'<meta property="og:image" content="{BASE}logo.jpg">']
    if ld:
        head.append('<script type="application/ld+json">' + json.dumps(ld) + "</script>")
    out = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
           + "\n".join(head) + '\n<link rel="icon" href="/mark.jpg"><link rel="stylesheet" href="/style.css?v=7"></head>\n<body class="home">\n<main class="guide">\n'
           '<a class="brand" href="/"><img src="/mark.jpg" alt="">Cyber Plain English</a>\n' + body
           + f"\n<footer>{PROFILES}</footer>\n</main>\n</body></html>\n")
    f = ROOT / path / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out)


def card(g):
    return f'<a class="lk" href="/guides/{g[0]}/"><h3>{e(g[2])}</h3><p>{e(g[3])}</p></a>'


for i, (slug, vid, title, desc, about, steps, after, sources) in enumerate(GUIDES):
    body = f"<h1>{e(title)}</h1>\n<p class=\"small\">{PUBLISHED[1]}</p>\n"
    body += "".join(f"<p>{p}</p>\n" for p in about)
    body += "<h2>What to do</h2>\n<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>\n"
    body += f"<h2>If it already happened</h2>\n<p>{after}</p>\n"
    body += f'<p><a class="btn" href="https://www.youtube.com/shorts/{vid}" target="_blank" rel="noopener">Watch the short video</a></p>\n'
    if sources:
        body += '<p class="small">Sources: ' + ", ".join(f'<a href="{u}">{e(n)}</a>' for n, u in sources) + "</p>\n"
    body += "<h2>More guides</h2>\n" + "".join(card(GUIDES[(i + k) % len(GUIDES)]) for k in (1, 2, 3))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
          "datePublished": PUBLISHED[0], "mainEntityOfPage": f"{BASE}guides/{slug}/", "image": BASE + "logo.jpg",
          "author": {"@type": "Organization", "name": "Cyber Plain English", "url": BASE}}
    page(f"guides/{slug}/", title, desc, body, ld)

page("guides/", "Scam and phone security guides",
     "Plain-English guides to scam texts and calls, account security and phone privacy settings.",
     "<h1>Scam and phone security guides</h1>\n<p>The steps from each of our videos, written out.</p>\n" + "".join(card(g) for g in GUIDES))

(ROOT / "guides.json").write_text(json.dumps({g[1]: g[0] for g in GUIDES}, indent=1) + "\n")
urls = ["", "guides/", *[f"guides/{g[0]}/" for g in GUIDES], "links/", "privacy.html", "terms.html"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print(len(GUIDES), "guides")
