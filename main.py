import asyncio
import base64
import io
import re
import json
import html
import os
import sys
import sqlite3
import httpx
import pyotp
import random
import string
import time
import threading
import hashlib
import secrets
import csv
import xml.etree.ElementTree as _ET
from html.parser import HTMLParser as _HTMLParser
from pathlib import Path
from datetime import datetime, timedelta, timezone
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
try:
 from telegram import CopyTextButton
except Exception:
 CopyTextButton = None
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters, CallbackQueryHandler, ApplicationHandlerStop, TypeHandler, ChatMemberHandler
_PH = "HTML"
def _RT(u, *a, **k):
 return u.message.reply_text(*a, **k)
def _UD(c):
 return c.user_data
try:
 from dotenv import load_dotenv
 load_dotenv(Path(__file__).with_name(".env"))
 load_dotenv()
except Exception:
 pass
import io,math,os,random
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont
ASSETS=Path(os.environ.get("DRAGON_ASSETS",Path(__file__).with_name("assets")))
_zs0=ASSETS/"dragon_frame.png"
W,SIDE=900,120
NEON={"IMO":((250,205,90),(255,214,102)),"FACEBOOK":((46,196,255),(80,220,255)),"INSTAGRAM":((236,72,200),(255,90,220)),"WHATSAPP":((60,220,120),(90,255,150)),"TELEGRAM":((60,160,255),(100,190,255)),"TIKTOK":((255,70,110),(255,110,150)),"GOOGLE":((255,190,60),(255,215,100)),"UNKNOWN APP":((255,70,70),(255,100,100)),"OTHER":((255,70,70),(255,100,100))}
CYCLE=[((176,110,255),(200,140,255)),((60,230,200),(100,255,225)),((255,140,60),(255,170,100)),((120,220,80),(160,255,120))]
_FB=[os.environ.get("DRAGON_FONT_BOLD",""),str(ASSETS/"font_bold.ttf"),"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/freefont/FreeSansBold.ttf","C:/Windows/Fonts/arialbd.ttf"]
_FR=[os.environ.get("DRAGON_FONT",""),str(ASSETS/"font_regular.ttf"),"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf","/usr/share/fonts/truetype/freefont/FreeSans.ttf","C:/Windows/Fonts/arial.ttf"]
_fc={}
def _font(size,bold=True):
 k=(size,bold)
 if k in _fc:return _fc[k]
 for p in (_FB if bold else _FR):
  if p and os.path.exists(p):
   try:
    f=ImageFont.truetype(p,size);_fc[k]=f;return f
   except Exception:continue
 f=ImageFont.load_default();_fc[k]=f;return f
def _ascii(s):return "".join(c for c in str(s) if ord(c)<0x2500 or c in "·").strip()
def _glow(base,fn,radius=10,passes=2):
 layer=Image.new("RGBA",base.size,(0,0,0,0));fn(ImageDraw.Draw(layer))
 bl=layer.filter(ImageFilter.GaussianBlur(radius))
 for _ in range(passes):base.alpha_composite(bl)
 return base
def _zs2(base,cx,h,phase,flip=False):
 amp,period=34,210.0;pts=[(cx+amp*math.sin(y/period*2*math.pi+phase),y) for y in range(-20,h+20,4)]
 _glow(base,lambda d:d.line(pts,fill=(60,255,150,90),width=52,joint="curve"),14,1)
 d=ImageDraw.Draw(base)
 d.line(pts,fill=(18,60,42,255),width=50,joint="curve")
 d.line(pts,fill=(38,120,78,255),width=42,joint="curve")
 d.line(pts,fill=(70,170,100,255),width=22,joint="curve")
 for i in range(0,len(pts)-1,3):
  x,y=pts[i]
  for dx in (-12,0,12):
   col=(214,168,70,235) if (i//3+dx)%2==0 else (170,128,52,220)
   d.arc([x+dx-9,y-7,x+dx+9,y+11],20,160,fill=col,width=2)
 for i in range(0,len(pts)-6,9):
  x,y=pts[i];sx=x+(-1 if flip else 1)*24
  d.polygon([(sx,y-7),(sx+(-1 if flip else 1)*12,y+1),(sx,y+9)],fill=(226,178,72,255))
def _zsr(base,x,y,mirror=False,scale=1.0):
 s=scale;m=-1 if mirror else 1
 def P(px,py):return (x+m*px*s,y+py*s)
 def draw_head(d):
  skin,dark,gold=(46,140,86,255),(22,80,52,255),(232,184,76,255)
  d.polygon([P(-6,-22),P(-34,-78),P(-14,-30)],fill=gold)
  d.polygon([P(14,-26),P(2,-86),P(26,-34)],fill=gold)
  d.polygon([P(-30,-10),P(-6,-34),P(40,-26),P(92,-4),P(96,8),P(30,8)],fill=skin)
  d.polygon([P(-24,4),P(30,14),P(90,30),P(70,44),P(0,36)],fill=dark)
  for tx in (48,62,76):d.polygon([P(tx,10),P(tx+5,24),P(tx+10,12)],fill=(250,244,220,255))
  for tx in (44,58,72):d.polygon([P(tx,32),P(tx+5,20),P(tx+10,34)],fill=(250,244,220,255))
  d.polygon([P(-30,-10),P(-60,-30),P(-44,6)],fill=gold)
  d.polygon([P(-24,4),P(-56,12),P(-40,24)],fill=gold)
 _glow(base,lambda d:draw_head(d),12,1)
 d=ImageDraw.Draw(base);draw_head(d)
 ex,ey=P(26,-8)
 _glow(base,lambda dd:dd.ellipse([ex-9,ey-9,ex+9,ey+9],fill=(255,150,40,255)),8,2)
 d=ImageDraw.Draw(base)
 d.ellipse([ex-5,ey-5,ex+5,ey+5],fill=(255,220,90,255))
 d.ellipse([ex-1,ey-4,ex+1,ey+4],fill=(120,20,0,255))
 nx,ny=P(88,-2);d.ellipse([nx-2,ny-2,nx+2,ny+2],fill=(10,30,20,255))
def _fire(base,x,y,size=26):
 def f(d):d.polygon([(x,y-size),(x+size*0.55,y),(x+size*0.2,y+size*0.7),(x-size*0.2,y+size*0.7),(x-size*0.55,y)],fill=(255,130,20,255))
 _glow(base,f,8,2)
 d=ImageDraw.Draw(base)
 d.polygon([(x,y-size*0.7),(x+size*0.32,y+2),(x,y+size*0.55),(x-size*0.32,y+2)],fill=(255,210,70,255))
def _zsz(base,xy,text,font,fill,glow_color=None,anchor="la",radius=7):
 gc=glow_color or fill
 def f(d):d.text(xy,text,font=font,fill=gc+(255,),anchor=anchor)
 _glow(base,f,radius,1)
 ImageDraw.Draw(base).text(xy,text,font=font,fill=fill+(255,),anchor=anchor)
def _env(name, default=""):
 return str(os.environ.get(name, default) or "").strip()
def _zrv(name, default=0):
 try:
  return int(_env(name, str(default)))
 except ValueError:
  return default
def _zqe(name):
 out = []
 for part in _env(name).replace(";", ",").split(","):
  part = part.strip()
  if part.lstrip("-").isdigit():
   out.append(int(part))
 return out
_zs1 = False
_zsq = {}
BOT_TOKEN = _env("BOT_TOKEN") or _env("TELEGRAM_BOT_TOKEN") or _env("TOKEN") or "8744682196:AAFVFBq6cQhKfuRQW-I3lC-fwozUjuZAgd0"
if not BOT_TOKEN:
 for _tf in (Path(__file__).with_name("bot_token.txt"), Path.cwd() / "bot_token.txt"):
  try:
   if _tf.is_file():
    BOT_TOKEN = _tf.read_text(encoding="utf-8").strip()
    if BOT_TOKEN:
     break
  except Exception:
   pass
if not BOT_TOKEN:
 raise SystemExit("BOT_TOKEN পাওয়া যায়নি। হোস্টিং প্যানেলের Environment Variables এ BOT_TOKEN সেট করুন, অথবা বটের ফোল্ডারে .env ফাইলে BOT_TOKEN=... লিখুন।")
API_KEY = _env("API_KEY") or _env("V4SMS_API_KEY") or "v4u_a41f55bc0415905096d9288045d6e97dadff22655c2b8b74"
BASE_URL = _env("BASE_URL") or "https://hashinur.site/v1.php"
ADMINS = _zqe("ADMINS") or [7248308335]
OTP_GROUP_ID = _zrv("OTP_GROUP_ID", -1004364299672)
SUPPORT_LINK = _env("SUPPORT_LINK", "https://t.me/Arafat_865")
DEVELOPER_LINK = _env("DEVELOPER_LINK", "https://t.me/JR_BAYZID")
CHANNEL_LINK = "https://t.me/arafat_7394"
OTP_GROUP_LINK = "https://t.me/arafat_643748"
_zn6 = "https://t.me/arafat_643748"
PANEL_BOT_LINK = _env("PANEL_BOT_LINK", "https://t.me/ArafatRs_bot")
NAGAD_NUMBER = _env("NAGAD_NUMBER", "01338076121")
_zrp = [
{"label": "➤ JOIN CHANNEL", "url": "https://t.me/arafat_7394", "chat": "@arafat_7394"},
{"label": "☏ JOIN GROUP", "url": "https://t.me/arafat_643748", "chat": "@arafat_643748"},
]
FORCE_JOIN_CHATS = list(_zrp)
FORCE_JOIN_ENABLED = True
def _load_force_join():
 """Load force-join list from DB; fall back to defaults."""
 global FORCE_JOIN_CHATS, FORCE_JOIN_ENABLED
 try:
  data = _zc(_za)
  fj = data.get("force_join_chats")
  if isinstance(fj, list) and fj:
   FORCE_JOIN_CHATS = fj
  if "force_join_enabled" in data:
   FORCE_JOIN_ENABLED = bool(data.get("force_join_enabled"))
 except Exception as e:
  print(f"[force_join load] {e}")
def _save_force_join():
 try:
  data = _zc(_za)
  data["force_join_chats"] = list(FORCE_JOIN_CHATS)
  data["force_join_enabled"] = bool(FORCE_JOIN_ENABLED)
  _zf(data, _za)
 except Exception as e:
  print(f"[force_join save] {e}")
def _load_otp_group():
 global OTP_GROUP_ID, OTP_GROUP_LINK
 try:
  data = _zc(_za)
  if data.get("otp_group_id"):
   OTP_GROUP_ID = int(data["otp_group_id"])
  if data.get("otp_group_link"):
   OTP_GROUP_LINK = str(data["otp_group_link"])
 except Exception as e:
  print(f"[otp_group load] {e}")
def _save_otp_group():
 try:
  data = _zc(_za)
  data["otp_group_id"] = OTP_GROUP_ID
  data["otp_group_link"] = OTP_GROUP_LINK
  _zf(data, _za)
 except Exception as e:
  print(f"[otp_group save] {e}")
def _zb2(text, url, **kw):
 return InlineKeyboardButton(text, url=url, **kw) if url else None
def _row(*btns):
 return [b for b in btns if b is not None]
def _rows(*rows):
 return [r for r in (_row(*r) for r in rows) if r]
DATABASE_FILE = _env("DATABASE_FILE", "bot_database.db")
_zk = "users"
_zin = "paid_sms"
_zhw = "user_stats"
_zed = "referral_data"
_zcz = "banned_users"
_zeb = "withdraw_requests"
_zee = "datarange"
_zef = "activity_logs.json"
_za = "site_settings"
_zj2 = "subbots"
_zen = "used_numbers"
_zct = "central_api_keys"
SUBBOTS_DIR = Path(_env("SUBBOTS_DIR", "subbots"))
SUBBOTS_DIR.mkdir(parents=True, exist_ok=True)
_zao = 0.45
CENTRAL_API_HOST = _env("CENTRAL_API_HOST", "0.0.0.0")
CENTRAL_API_PORT = _zrv("CENTRAL_API_PORT", 8765)
CENTRAL_API_SECRET = _env("CENTRAL_API_SECRET") or secrets.token_hex(16)
_zpb = """╭━━━━━━━━━━━━━━━━━━━━━╮
   • DRAGON PREMIUM SERVICE
╰━━━━━━━━━━━━━━━━━━━━━╯
• Welcome! Please choose an option from the menu below.
✦ Fast OTP  ·  ⊕ Global Numbers  ·  • Trusted Service"""
_zlw = """✦ *What would you like to do?*
Tap an option below to get started •"""
_zms = """╭━━━━━━━━━━━━━━━━━━━━━╮
   • ড্রাগন প্রিমিয়াম সার্ভিস
╰━━━━━━━━━━━━━━━━━━━━━╯
• স্বাগতম! নিচের মেনু থেকে আপনার পছন্দের অপশন বেছে নিন।
✦ দ্রুত OTP  ·  ⊕ বিশ্বব্যাপী নাম্বার  ·  • বিশ্বস্ত সেবা"""
_zi5 = """✦ *আপনি কী করতে চান?*
শুরু করতে নিচের অপশন থেকে বেছে নিন •"""
_zj3 = "en"
_zpo = {"btn_get_number": ("✆ GET NUMBER", "✆ নাম্বার নিন"), "btn_deposit": ("• DEPOSIT", "• ডিপোজিট"), "btn_withdraw": ("৳ WITHDRAWAL", "৳ উইথড্র")}
TEXTS = {
"en": {
"welcome": _zpb,
"menu_prompt": _zlw,
"btn_get_number": "✆ GET NUMBER",
"btn_search_otp": "⌕ Search Number",
"btn_2fa": "• 2FA ONLINE",
"btn_cookies": "•SELL SHOP",
"btn_balance": "• BALANCE",
"btn_refer": "❖ Refer",
"btn_profile": "♟︎ PROFILE",
"btn_leaderboard": "• LEADERBOARD",
"btn_support": "☏ SUPPORT",
"btn_traffic": "≋ TRAFFIC",
"btn_admin_panel": "⚙︎ Admin Panel",
"btn_proxy": "• PROXY",
"btn_vpn": "• BUY VPN",
"btn_proxy_vpn": "⛩️️ BUY PROXY",
"btn_deposit": "৳ DEPOSIT",
"banned": "▲ YOU ARE BANNED ▲",
"support_text": "☏ <b>SUPPORT</b>\n\nClick the button below to contact our support team ☏",
"btn_support_inline": "☏ Contact Support",
"btn_developer": "",
"btn_active_range": "⛩️️ ACTIVE RANGE",
"search_otp_prompt": "⌕ **Search Number**\n\nEnter 3 to 9 digits to search for a number (e.g., 880, 9227373):",
"balance_title": "• <b>YOUR CURRENT BALANCE</b>",
"balance_total": "TOTAL",
"btn_withdraw": "৳ WITHDRAWAL",
"profile_title": "• <b>YOUR PROFILE</b>",
"profile_name": "NAME",
"profile_username": "USERNAME",
"profile_id": "TELEGRAM ID",
"profile_balance": "BALANCE",
"profile_today": "TODAY",
"profile_7d": "LAST 7 DAYS",
"profile_all": "ALL TIME",
"profile_numbers": "NUMBERS",
"profile_otps": "OTPS",
"no_username": "No username",
"btn_language": "⛩️️ LANGUAGE",
"lang_select_prompt": "⛩️️ <b>SELECT LANGUAGE</b>\n\nChoose your preferred language below:",
"btn_lang_en": "🇬🇧 English",
"btn_lang_bn": "🇧🇩 বাংলা",
"lang_changed": "• Language changed to <b>English</b>.",
},
"bn": {
"welcome": _zms,
"menu_prompt": _zi5,
"btn_get_number": "✆ নাম্বার নিন",
"btn_search_otp": "⌕ নাম্বার সার্চ",
"btn_2fa": "• 2FA অনলাইন",
"btn_cookies": "•SELL SHOP",
"btn_balance": "• ব্যালেন্স",
"btn_refer": "❖ রেফার",
"btn_profile": "♟︎ প্রোফাইল",
"btn_leaderboard": "• লিডারবোর্ড",
"btn_support": "☏ সাপোর্ট",
"btn_traffic": "≋ ট্রাফিক",
"btn_admin_panel": "⚙︎ অ্যাডমিন প্যানেল",
"btn_proxy": "⛩️️ প্রক্সি কিনুন",
"btn_vpn": "• ভিপিএন কিনুন",
"btn_proxy_vpn": "⛩️️ প্রক্সি কিনুন",
"btn_deposit": "৳ ডিপোজিট",
"banned": "▲ আপনাকে ব্যান করা হয়েছে ▲",
"support_text": "☏ <b>সাপোর্ট</b>\n\nসাপোর্ট টিমের সাথে যোগাযোগ করতে নিচের বাটনে ক্লিক করুন ☏",
"btn_support_inline": "☏ সাপোর্টে যোগাযোগ",
"btn_developer": "",
"btn_active_range": "⛩️️ লাইভ রেঞ্জ",
"search_otp_prompt": "• **নাম্বার সার্চ করতে ৩ থেকে ৯ ডিজিট লিখুন (যেমন ৮৮০, ৯২২৭৩৭৩):**",
"balance_title": "• <b>আপনার বর্তমান ব্যালেন্স</b>",
"balance_total": "মোট",
"btn_withdraw": "৳ উইথড্র",
"profile_title": "• <b>আপনার প্রোফাইল</b>",
"profile_name": "নাম",
"profile_username": "ইউজারনেম",
"profile_id": "টেলিগ্রাম আইডি",
"profile_balance": "ব্যালেন্স",
"profile_today": "আজকের",
"profile_7d": "গত ৭ দিন",
"profile_all": "সর্বমোট",
"profile_numbers": "নাম্বার",
"profile_otps": "ওটিপি",
"no_username": "ইউজারনেম নেই",
"btn_language": "⛩️️ ভাষা",
"lang_select_prompt": "⛩️️ <b>ভাষা নির্বাচন করুন</b>\n\nআপনার পছন্দের ভাষা বেছে নিন:",
"btn_lang_en": "🇬🇧 English",
"btn_lang_bn": "🇧🇩 বাংলা",
"lang_changed": "• ভাষা <b>বাংলা</b> করা হয়েছে।",
},
}
def _zp6(uid):
 user_data = _zbr(uid)
 lang = user_data.get("lang", _zj3)
 return lang if lang in TEXTS else _zj3
async def _zp1(uid, lang):
 if lang not in TEXTS:
  lang = _zj3
 uid = str(uid)
 async with _zcm:
  data = _zc()
  if uid not in data:
   data[uid] = {"user_id": uid, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
  data[uid]["lang"] = lang
  _zf(data)
def _zcp():
 d = _zc("text_overrides")
 d = d if isinstance(d, dict) else {}
 if not _zq("sell_label_v2", False):
  _zl("sell_label_v2", True)
  if d.pop("btn_cookies", None) is not None:
   _zf(d, "text_overrides")
 return d
def tr(uid, key):
 _ovr = _zcp().get(key)
 if _ovr:
  return _ovr
 lang = _zp6(uid)
 return TEXTS.get(lang, TEXTS["en"]).get(key, TEXTS["en"].get(key, ""))
def _zgk(s):
 if not s:
  return ""
 t = re.sub(r"[^\w\s]+", " ", str(s), flags=re.UNICODE)
 t = re.sub(r"\s+", " ", t).strip().lower()
 return t
def _zaa(text, key):
 if not text:
  return False
 raw = str(text).strip()
 candidates = [
TEXTS["en"].get(key),
TEXTS["bn"].get(key),
_zcp().get(key),
*(_zpo.get(key, ()) or ()),
]
 candidates = [c for c in candidates if c]
 if raw in candidates:
  return True
 low = raw.lower()
 if any(str(c).strip().lower() == low for c in candidates):
  return True
 core = _zgk(raw)
 if not core:
  return False
 for c in candidates:
  if _zgk(c) == core:
   return True
 aliases = {
"btn_get_number": ("get number", "নাম্বার নিন"),
"btn_search_otp": ("search number", "নাম্বার সার্চ"),
"btn_traffic": ("traffic", "ট্রাফিক"),
"btn_withdraw": ("withdrawal", "উইথড্র", "withdraw"),
"btn_support": ("support", "সাপোর্ট"),
"btn_leaderboard": ("leaderboard", "লিডারবোর্ড"),
"btn_proxy": ("proxy", "buy proxy", "প্রক্সি"),
"btn_deposit": ("deposit", "ডিপোজিট"),
"btn_profile": ("profile", "প্রোফাইল"),
"btn_refer": ("refer", "রেফার"),
"btn_2fa": ("2fa online", "2fa অনলাইন", "2fa"),
"btn_cookies": ("cookies", "কুকিজ", "sell", "সেল", "sell shop", "facebook"),
"btn_admin_panel": ("admin panel", "অ্যাডমিন প্যানেল"),
"btn_balance": ("balance", "ব্যালেন্স"),
}
 if core in aliases.get(key, ()):
  return True
 return False
_ze8 = 0.45
_zj4 = {"229": 0.30, "223": 0.30, "261": 0.30, "228": 0.30, "224": 0.30}
_zmu = {"229": "Benin", "223": "Mali", "261": "Madagascar", "228": "Togo", "224": "Guinea"}
def _zpk():
 settings = _zc(_za)
 try:
  other = float(settings.get("other_rate", _ze8))
  if other <= 0:
   other = _ze8
 except (TypeError, ValueError):
  other = _ze8
 rates = dict(_zj4)
 saved = settings.get("country_rates")
 if isinstance(saved, dict):
  for k, v in saved.items():
   try:
    if float(v) > 0:
     rates[str(k)] = float(v)
   except (TypeError, ValueError):
    pass
 return other, rates
_zql = 0.30
_zpp = [(100, 0.50), (50, 0.40)]
_znn = {}
def _zfg(uid):
 try:
  st = _zc(_zhw).get(str(uid), {})
  return len(st.get("otps_received", []))
 except Exception:
  return 0
def flat_rate():
 try:
  return float(_zc(_za).get("flat_rate", 0.10))
 except Exception:
  return 0.10
def _zl5():
 return _zq("levels", False)
def _zhj(uid):
 if not _zl5():
  return flat_rate()
 total = _zfg(uid)
 for need, rate in _zpp:
  if total >= need:
   return rate
 return _zql
def _zj7(uid, number=None):
 if number:
  _r = _zsr_rate_for(number)
  if _r:
   return _r
 v = _znn.get(str(uid))
 return v if v else _zhj(uid)
def _zqo(rate, country_code=None):
 settings = _zc(_za)
 if country_code:
  cr = settings.get("country_rates")
  cr = cr if isinstance(cr, dict) else {}
  cr[str(country_code)] = float(rate)
  settings["country_rates"] = cr
 else:
  settings["other_rate"] = float(rate)
 _zf(settings, _za)
def _zsr_table(name):
 d = _zc(_za).get(name)
 return d if isinstance(d, dict) else {}
def _zsr_get(sid, cc):
 try:
  v = (_zsr_table("svc_country_rates").get(str(sid)) or {}).get(str(cc))
  v = float(v) if v not in (None, "") else None
  return v if v and v > 0 else None
 except (TypeError, ValueError, AttributeError):
  return None
def _zsr_name(sid, cc):
 try:
  n = (_zsr_table("svc_country_names").get(str(sid)) or {}).get(str(cc))
  return str(n).strip() if n else ""
 except AttributeError:
  return ""
def _zsr_set(sid, cc, rate=None, name=None):
 st = _zc(_za)
 if rate is not None:
  t = st.get("svc_country_rates")
  t = t if isinstance(t, dict) else {}
  d = t.get(str(sid)) if isinstance(t.get(str(sid)), dict) else {}
  if float(rate) > 0:
   d[str(cc)] = float(rate)
  else:
   d.pop(str(cc), None)
  t[str(sid)] = d
  st["svc_country_rates"] = t
 if name is not None:
  t = st.get("svc_country_names")
  t = t if isinstance(t, dict) else {}
  d = t.get(str(sid)) if isinstance(t.get(str(sid)), dict) else {}
  if name:
   d[str(cc)] = str(name)[:30]
  else:
   d.pop(str(cc), None)
  t[str(sid)] = d
  st["svc_country_names"] = t
 _zf(st, _za)
def _zsr_move(old, new):
 if str(old) == str(new):
  return
 st = _zc(_za)
 for key in ("svc_country_rates", "svc_country_names"):
  t = st.get(key)
  if isinstance(t, dict) and str(old) in t:
   t[str(new)] = t.pop(str(old))
   st[key] = t
 _zf(st, _za)
def _zsr_rate_for(number, sid=None):
 clean = re.sub(r"\D", "", str(number or ""))
 if not clean:
  return None
 if not sid:
  sid = (active_numbers.get(clean) or {}).get("sid") or _NUM_SID.get(clean)
 if not sid:
  return None
 return _zsr_get(sid, _zo(clean, True)[2])
def _zsr_show(sid, cc):
 r = _zsr_get(sid, cc)
 return r if r is not None else flat_rate()
_zi7 = 0.50
_zi6 = 0.01
def _znk(key, default):
 try:
  v = float(_zc(_za).get(key, default))
  return v if v >= 0 else default
 except (TypeError, ValueError):
  return default
def _zoc(key, value):
 settings = _zc(_za)
 settings[key] = float(value)
 _zf(settings, _za)
def _zbg():
 return _znk("referral_bonus", _zi7)
def _zcg():
 return _znk("ref_commission", _zi6)
def _zbq():
 return _zq("ref_commission", False)
def _zdk():
 return round(_zcg(), 4)
def _zbh():
 _zag()
 return [n[4:] for n, s in _zb5.items() if n.startswith("svc_") and s == "OFF"]
def _zge(sid):
 return _zq("svc_" + str(sid), True)
def _zk9(sid, enabled):
 _zl("svc_" + str(sid), enabled)
_za0 = {
"btn_search_otp": True,
"btn_cookies": False,
"btn_refer": True,
"btn_leaderboard": False,
"btn_profile": True,
"btn_support": True,
"btn_traffic": True,
"btn_proxy": True,
"btn_deposit": True,
}
_zah = {
"btn_search_otp": "⌕ Search Number",
"btn_cookies": "•SELL SHOP",
"btn_refer": "❖ Refer",
"btn_leaderboard": "• LEADERBOARD",
"btn_profile": "♟︎ PROFILE",
"btn_support": "☏ SUPPORT",
"btn_traffic": "≋ TRAFFIC",
"btn_proxy": "⛩️️ PROXY",
"btn_deposit": "• DEPOSIT",
}
def _zny():
 return {k: _zq(k, d) for k, d in _za0.items()}
def _zp(key):
 return _zq(key, _za0.get(key, True))
def _zgd(key, enabled):
 _zl(key, enabled)
def _zdw():
 return _zq("old_number_delete", False)
def _zja(enabled):
 _zl("old_number_delete", enabled)
def _z4():
 return _zq("number_template_v2", True)
def _zi0(enabled):
 _zl("number_template_v2", enabled)
def _zshort(num, flag=""):
 try:
  cc = _zo(re.sub(r"\D", "", str(num)), True)[2]
  if cc and cc != "??":
   return str(cc).upper()
 except Exception:
  pass
 return flag
def _zax(flag, num=None, otp=None, sms=None):
 _sc = _zshort(num, "") if num else ""
 text = f"{flag} <b>{(_sc + ' ') if _sc else ''}NEW NUMBER</b>"
 if otp:
  text += f"\n• <code>{html.escape(str(otp))}</code>"
 return text
def _zm6(flag, num, otp):
 return (
f"• <b>OTP RECEIVED</b> •\n\n"
f"<blockquote>{flag} <code>{_znh(num)}</code></blockquote>\n"
f"<blockquote>• <code>{html.escape(str(otp))}</code></blockquote>"
)
def _zjg(otp):
 otp = str(otp or "").strip()
 if CopyTextButton is None or not otp or otp == "N/A":
  return None
 return InlineKeyboardMarkup([[
InlineKeyboardButton(f"• {otp}", copy_text=CopyTextButton(text=otp), style="success")
]])
def _zg0(uid, num, otp_code, service_name, credited=True):
 clean = re.sub(r"\D", "", str(num))
 flag, _cname = _zo(clean)
 text = f"{flag} <b>{_zc9(clean)}</b>  •  <b>{html.escape(str(service_name))}</b>\n<b>{_znh(clean)}</b>" + "\u2800" * 14
 try:
  total = float(_zbr(uid).get("balance", 0) or 0)
 except Exception:
  total = 0.0
 otp = str(otp_code or "").strip()
 if CopyTextButton is not None and otp and otp != "N/A":
  copy_btn = InlineKeyboardButton(f"• {otp}", copy_text=CopyTextButton(text=otp), style="success")
 else:
  copy_btn = InlineKeyboardButton(f"• {otp or 'N/A'}", callback_data=f"copy_text_{otp}", style="success")
 earn = f"+{_zj7(uid, clean):.2f} Tk" if credited else "ALREADY PAID"
 markup = InlineKeyboardMarkup([
[copy_btn, InlineKeyboardButton(earn, callback_data="noop_svc", style="primary")],
[InlineKeyboardButton(f"Balance: {round(total, 2):.2f} Tk", callback_data="noop_svc", style="primary")],
])
 return text, markup
def _zbj(num=None, v2=False, flag="", sid="", stripped=False):
 if _zv() in _zd8:
  return _zdo([num] if num else [], flag, sid, stripped, _zv())
 if _zv() == 4:
  return _zbm([num] if num else [], flag, sid, stripped)
 new_btn = InlineKeyboardButton("• NEW NUMBER", callback_data="same_range", style="success")
 grp_btn = None
 if not v2:
  return InlineKeyboardMarkup(_rows([new_btn]))
 rows = []
 if sid:
  rows.append([InlineKeyboardButton(f"{_zhm(sid)} {sid}", callback_data="noop_svc", style="primary")])
 if num:
  shown = _zkc(num, stripped)
  label = f"{_zshort(num, flag)} {shown}".strip()
  if CopyTextButton is not None:
   rows.append([InlineKeyboardButton(label, copy_text=CopyTextButton(text=shown), style="success")])
  else:
   rows.append([InlineKeyboardButton(label, callback_data=f"copy_text_{shown}", style="success")])
  cc_btn = (InlineKeyboardButton("↩️ কোড ফিরিয়ে দিন", callback_data=f"addcc_{num}", style="danger") if stripped
else InlineKeyboardButton("▲ কান্ট্রি কোড সরান", callback_data=f"rmcc_{num}", style="danger"))
  rows.append([cc_btn, InlineKeyboardButton("• OTP চেক", callback_data=f"chk_{num}", style="primary")])
 rows.append(_row(new_btn, InlineKeyboardButton("⛩️️ CHANGE COUNTRY", callback_data="change_country", style="primary")))
 return InlineKeyboardMarkup(rows)
_zaz = 50
_zj6 = 125
_zno = 10000
_zcs = {
"pm_bkash": True,
"pm_nagad": True,
"pm_rocket": True,
"pm_binance": True,
}
_zm = {
"pm_bkash": "✎ BKASH",
"pm_nagad": "• NAGAD",
"pm_rocket": "• ROCKET",
"pm_binance": "• BINANCE",
}
_zku = {
"pm_bkash": "BKASH",
"pm_nagad": "NAGAD",
"pm_rocket": "ROCKET",
"pm_binance": "BINANCE",
}
def _zhk():
 return {k: _zq(k, d) for k, d in _zcs.items()}
def _zam(key):
 return _zq(key, _zcs.get(key, True))
def _zf4(key, enabled):
 _zl(key, enabled)
def _zfa():
 settings = _zc(_za)
 raw = settings.get("min_withdraw")
 raw = raw if isinstance(raw, dict) else {}
 result = {}
 for key in _zm:
  try:
   amount = float(raw.get(key, _zaz))
   result[key] = amount if amount > 0 else _zaz
  except (TypeError, ValueError):
   result[key] = _zaz
 return result
def _zb6(key=None):
 amounts = _zfa()
 if key is None:
  enabled = [amounts[k] for k in amounts if _zam(k)]
  return min(enabled) if enabled else _zaz
 return amounts.get(key, _zaz)
def _znr(key, amount):
 settings = _zc(_za)
 raw = settings.get("min_withdraw")
 raw = dict(raw) if isinstance(raw, dict) else {}
 raw[key] = float(amount)
 settings["min_withdraw"] = raw
 _zf(settings, _za)
_z2 = {
"auth_header": "X-API-Key",
"auth_prefix": "",
"auth_query_param": "",
"extra_headers": {},
"ok_field": "",
"ok_value": "",
"services": {"method": "GET", "path": "/api/liveaccess", "list_path": "services", "sid_key": "sid", "ranges_key": "ranges"},
"otps": {"method": "GET", "path": "/api/live-console", "list_path": "data.otps", "number_key": "number",
"message_keys": ["message", "otp", "sms"], "id_key": "otp_id"},
"getnum": {"method": "POST", "path": "/api/getnum", "body": {"range": "{range}"}, "data_path": "data",
"number_key": "full_number", "otp_now_key": "otp_now", "otp_key": "otp", "sms_key": "sms"},
}
_zmv = {
"auth_header": "X-API-Key",
"ok_field": "status", "ok_value": "ok",
"services": {"path": "/api/services", "list_path": "services"},
"otps": {"path": "/api/otps", "list_path": "data.otps"},
"getnum": {"path": "/api/number", "body": {"range": "{range}"}, "data_path": "data", "number_key": "number"},
}
_zv4 = {
"auth_header": "X-API-Key",
"auth_prefix": "",
"auth_query_param": "",
"extra_headers": {},
"ok_field": "ok",
"ok_value": True,
"format": "json",
"services": {"method": "GET", "path": "?action=whoami", "list_path": ""},
"otps": {"method": "GET", "path": "?action=feed&since=0&limit=50", "list_path": "data", "number_key": "number",
"message_keys": ["otp", "message", "sms"], "id_key": "request_id"},
"getnum": {"method": "GET", "path": "?action=getnum", "data_path": "", "number_key": "number",
"request_id_key": "request_id"},
"otp_poll": {"method": "GET", "path": "?action=otp&request_id={request_id}", "data_path": "",
"status_key": "status", "otp_key": "otp"},
}
def _zcr(base, over):
 out = dict(base)
 for k, v in (over or {}).items():
  if isinstance(v, dict) and isinstance(out.get(k), dict):
   out[k] = _zcr(out[k], v)
  else:
   out[k] = v
 return out
_z2["format"] = "auto"
_z2["balance"] = {"method": "GET", "path": "", "balance_path": ""}
_zg5 = {
"services": [
"/v1/active-ranges", "/v1/liveaccess", "/v1/services",
"/api/liveaccess", "/bot/api/liveaccess", "/liveaccess",
"/api/services", "/services", "/api/v1/services", "/v1/services",
"/api/stock", "/stock", "/api/apps", "/apps",
"/api/getServices", "/getServices", "/api/service/list",
],
"otps": [
"/api/live-console", "/bot/api/live-console", "/live-console",
"/api/otps", "/otps", "/api/otp", "/otp",
"/api/sms", "/sms", "/api/messages", "/messages",
"/api/live/otps", "/api/v1/otps", "/api/getOtps",
],
"getnum": [
"/api/getnum", "/bot/api/getnum", "/getnum",
"/api/number", "/number", "/api/getNumber", "/getNumber",
"/api/v1/number", "/api/get-number", "/api/numbers",
],
"balance": [
"/api/balance", "/balance", "/api/me", "/api/profile",
"/api/account", "/api/user", "/api/wallet",
"/bot/api/balance", "/api/v1/balance", "/api/getBalance",
"/getBalance", "/user/balance", "/api/credits",
],
}
_zim = ("", "/bot", "/api", "/bot/api", "/v1", "/api/v1")
_zlu = "panels"
_zgr = {}
_zff = {}
_zik = {}
_zj1 = set()
def _zmi():
 return "p" + secrets.token_hex(3)
def _zei():
 settings = _zc(_za)
 raw = settings.get(_zlu)
 panels = []
 if isinstance(raw, list):
  panels = [p for p in raw if isinstance(p, dict) and p.get("id")]
 changed = False
 cleaned = []
 has_v4 = False
 for p in panels:
  url = str(p.get("base_url") or "").lower()
  if "miahsms.com" in url or "miah" in str(p.get("name") or "").lower():
   changed = True
   continue
  if "hashinur.site" in url or url.rstrip("/").endswith("/v1.php"):
   has_v4 = True
   if not str(p.get("api_key") or "").strip() and API_KEY:
    p["api_key"] = API_KEY
    changed = True
  cleaned.append(p)
 panels = cleaned
 if not has_v4:
  key = str(settings.get("custom_api_key") or API_KEY or "").strip()
  panels.append({
"id": _zmi(),
"name": "V4SMS",
"enabled": True,
"base_url": "https://hashinur.site/v1.php",
"api_key": key,
"profile": {},
})
  changed = True
 if not panels:
  url = str(settings.get("custom_base_url") or BASE_URL or "").strip().rstrip("/")
  key = str(settings.get("custom_api_key") or API_KEY or "").strip()
  if url:
   panels.append({"id": _zmi(), "name": "Panel 1", "enabled": True, "base_url": url, "api_key": key, "profile": {}})
   changed = True
 if changed or settings.get(_zlu) != panels:
  settings[_zlu] = panels
  for _k in ("custom_base_url", "custom_api_key", "api_profile"):
   settings.pop(_k, None)
  _zf(settings, _za)
 return panels
def _zla(panels):
 settings = _zc(_za)
 settings[_zlu] = panels
 _zf(settings, _za)
def _zcj(pid):
 for p in _zei():
  if p.get("id") == pid:
   return p
 return None
def _zd1():
 return [p for p in _zei() if p.get("enabled", True)]
def _zbk(p):
 return str(p.get("name") or p.get("id"))
def _zr8(name, url, key):
 panels = _zei()
 p = {"id": _zmi(), "name": (str(name or "").strip()[:40] or f"Panel {len(panels) + 1}"),
"enabled": True, "base_url": str(url).strip().rstrip("/"), "api_key": str(key or "").strip(), "profile": {}}
 panels.append(p)
 _zla(panels)
 return p
def _zap(pid, **fields):
 panels = _zei()
 for p in panels:
  if p.get("id") == pid:
   p.update(fields)
   _zla(panels)
   return p
 return None
def _zqq(pid):
 _zla([p for p in _zei() if p.get("id") != pid])
 _zgr.pop(pid, None)
 _zff.pop(pid, None)
def _zni(pid):
 p = _zcj(pid)
 if not p:
  return None
 return _zap(pid, enabled=not p.get("enabled", True))
_zqk = {
"auth_header": "mapikey", "auth_prefix": "", "format": "json",
"services": {"method": "GET", "path": "/v1/active-ranges", "list_path": "data.active_ranges"},
"otps": {"method": "GET", "path": "/v1/numsuccess/info", "list_path": "data.otps", "number_key": "number", "message_keys": ["otp"], "id_key": "nid"},
"getnum": {"method": "POST", "path": "/v1/getnum", "body": {"range": "{range}", "is_national": False, "remove_plus": False}, "data_path": "data", "number_key": "full_number"},
}
def _zal(p):
 saved = p.get("profile") if isinstance(p.get("profile"), dict) else {}
 base0 = _z2
 url_l = str(p.get("base_url") or "").lower()
 if "zenexnetwork.com" in url_l:
  base0 = _zcr(_z2, _zqk)
 elif "hashinur.site" in url_l or "v4sms" in url_l or url_l.endswith("/v1.php"):
  base0 = _zv4
 saved = {k: v for k, v in saved.items() if k in _z2 or k in _zv4}
 for _k in ("services", "otps", "getnum", "balance", "otp_poll"):
  if isinstance(saved.get(_k), dict):
   saved[_k] = {a: b for a, b in saved[_k].items() if not (a == "path" and not str(b or "").strip())}
 return _zcr(base0, saved)
def _dig(obj, path):
 if not path:
  return obj
 cur = obj
 for part in str(path).split("."):
  if isinstance(cur, dict):
   cur = cur.get(part)
  elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
   cur = cur[int(part)]
  else:
   return None
  if cur is None:
   return None
 return cur
def _zev(obj, values):
 if isinstance(obj, str):
  for k, v in values.items():
   obj = obj.replace("{" + k + "}", str(v))
  return obj
 if isinstance(obj, dict):
  return {k: _zev(v, values) for k, v in obj.items()}
 if isinstance(obj, list):
  return [_zev(v, values) for v in obj]
 return obj
def _zou(tag):
 return str(tag).rsplit("}", 1)[-1]
def _zrs(el):
 out = {}
 for k, v in el.attrib.items():
  out[_zou(k)] = v
 kids = list(el)
 if not kids:
  txt = (el.text or "").strip()
  if not out:
   return txt
  if txt:
   out["text"] = txt
  return out
 for c in kids:
  t = _zou(c.tag)
  v = _zrs(c)
  if t in out:
   if not isinstance(out[t], list):
    out[t] = [out[t]]
   out[t].append(v)
  else:
   out[t] = v
 return out
def _zsb(text):
 try:
  return json.loads(text)
 except Exception:
  pass
 m = re.match(r"^[\w.$]+\s*\((.*)\)\s*;?\s*$", text, re.S)
 if m:
  try:
   return json.loads(m.group(1))
  except Exception:
   pass
 return None
def _zsm(text):
 rows = []
 for ln in text.splitlines():
  ln = ln.strip().rstrip(",")
  if not ln:
   continue
  try:
   rows.append(json.loads(ln))
  except Exception:
   return None
 return rows if len(rows) > 1 else None
def _p_xml(text):
 try:
  root = _ET.fromstring(text.encode("utf-8"))
 except Exception:
  return None
 return {_zou(root.tag): _zrs(root)}
class _zqh(_HTMLParser):
 def __init__(self):
  super().__init__()
  self.tables = []
  self._rows = None
  self._row = None
  self._cell = None
  self._th = False
 def handle_starttag(self, tag, attrs):
  if tag == "table":
   self._rows = []
  elif tag == "tr" and self._rows is not None:
   self._row = []
   self._th = False
  elif tag in ("td", "th") and self._row is not None:
   self._cell = []
   if tag == "th":
    self._th = True
 def handle_data(self, data):
  if self._cell is not None:
   self._cell.append(data)
 def handle_endtag(self, tag):
  if tag in ("td", "th") and self._cell is not None and self._row is not None:
   self._row.append(" ".join("".join(self._cell).split()))
   self._cell = None
  elif tag == "tr" and self._row is not None and self._rows is not None:
   if self._row:
    self._rows.append((self._row, self._th))
   self._row = None
  elif tag == "table" and self._rows is not None:
   self.tables.append(self._rows)
   self._rows = None
def _zsv(text):
 g = _zqh()
 try:
  g.feed(text)
  g.close()
 except Exception:
  pass
 best = None
 for rows in g.tables:
  if rows and (best is None or len(rows) > len(best)):
   best = rows
 if best:
  hdr, data_rows = None, best
  if best[0][1] or len(best) > 1:
   hdr, data_rows = best[0][0], best[1:]
  recs = []
  for cells, _th in data_rows:
   if hdr:
    recs.append({(hdr[i] if i < len(hdr) and hdr[i] else f"col{i + 1}"): c for i, c in enumerate(cells)})
   else:
    recs.append({f"col{i + 1}": c for i, c in enumerate(cells)})
  if recs:
   return {"table": recs}
 m = re.search(r"(\{.*\}|\[.*\])", text, re.S)
 if m:
  obj = _zsb(m.group(1))
  if obj is not None:
   return obj
 return None
def _p_csv(text):
 lines = [l for l in text.splitlines() if l.strip()]
 if len(lines) < 2:
  return None
 try:
  dialect = csv.Sniffer().sniff("\n".join(lines[:20]), delimiters=",;\t|")
  rows = list(csv.reader(lines, dialect))
 except Exception:
  return None
 width = len(rows[0])
 if width < 2:
  return None
 if sum(1 for r in rows if len(r) == width) < max(2, int(len(rows) * 0.8)):
  return None
 hdr = [(h.strip() or f"col{i + 1}") for i, h in enumerate(rows[0])]
 return {"rows": [dict(zip(hdr, [c.strip() for c in r])) for r in rows[1:]]}
def _p_kv(text):
 lines = [l.strip() for l in text.splitlines() if l.strip()]
 if len(lines) == 1 and "&" in lines[0] and "=" in lines[0]:
  lines = lines[0].split("&")
 out, hits = {}, 0
 for ln in lines:
  m = re.match(r"^([\w .\-/]{1,40}?)\s*[:=]\s*(.*)$", ln)
  if m:
   out[m.group(1).strip()] = m.group(2).strip()
   hits += 1
 if hits and hits >= max(1, int(len(lines) * 0.5)):
  return out
 return None
def _zsu(text):
 return {"text": text, "lines": [l.strip() for l in text.splitlines() if l.strip()]}
_zr1 = {"json": _zsb, "jsonl": _zsm, "xml": _p_xml, "html": _zsv, "csv": _p_csv, "kv": _p_kv, "text": _zsu}
def _zpw(raw, content_type="", fmt="auto"):
 try:
  text = raw if isinstance(raw, str) else bytes(raw).decode("utf-8", "replace")
 except Exception:
  return None, "unreadable"
 text = text.lstrip("\ufeff").strip()
 if not text:
  return None, "empty"
 fmt = str(fmt or "auto").strip().lower()
 if fmt in _zr1:
  order = [fmt]
 else:
  ct = (content_type or "").lower()
  head = text[:300].lstrip().lower()
  if head[:1] in ("{", "["):
   order = ["json", "jsonl", "text"]
  elif head.startswith("<"):
   is_html = head.startswith(("<!doctype html", "<html", "<table", "<body", "<head")) or ("html" in ct and "xml" not in ct)
   order = ["html", "xml", "text"] if is_html else ["xml", "html", "text"]
  else:
   order = ["json", "jsonl", "csv", "kv", "text"]
 for name in order:
  try:
   obj = _zr1[name](text)
  except Exception:
   obj = None
  if obj is not None:
   return obj, name
 return None, "unreadable"
_zhu = ("number", "full_number", "phone", "phone_number", "phonenumber", "msisdn", "num", "mobile", "destination", "recipient", "did", "to")
_zsh = ("message", "sms", "otp", "text", "body", "content", "msg", "code", "full_sms", "fullsms")
_zsg = ("sid", "service", "service_name", "servicename", "app", "app_name", "platform", "name", "title", "_key", "id")
_zro = ("ranges", "range", "prefixes", "prefix", "countries", "numbers_range", "list")
_zso = ("otp_id", "sms_id", "message_id", "msg_id", "uuid")
_zsi = ("balance", "available_balance", "avail_balance", "current_balance", "total_balance", "wallet_balance", "wallet",
"credit", "credits", "funds", "earnings", "earning", "amount", "coins", "points")
def _zoy(k):
 return re.sub(r"[^a-z0-9]+", "_", str(k).lower()).strip("_")
def _zih(d, keys):
 if not isinstance(d, dict):
  return None
 low = {_zoy(k): v for k, v in d.items()}
 for k in keys:
  v = low.get(k)
  if v is not None and v != "" and v != [] and v != {}:
   return v
 return None
def _zqc(obj, depth=0):
 best = None
 if isinstance(obj, list) and obj and all(isinstance(x, dict) for x in obj):
  best = obj
 if depth < 6:
  kids = obj.values() if isinstance(obj, dict) else (obj if isinstance(obj, list) else ())
  for c in kids:
   if isinstance(c, (dict, list)):
    cand = _zqc(c, depth + 1)
    if cand and (best is None or len(cand) > len(best)):
     best = cand
 return best
def _znf(obj, depth=0):
 if isinstance(obj, dict) and depth < 5:
  vals = list(obj.values())
  if vals and all(isinstance(v, dict) for v in vals):
   return [dict(v, _key=k) for k, v in obj.items()]
  for v in vals:
   if isinstance(v, dict):
    r = _znf(v, depth + 1)
    if r:
     return r
 return None
def _zka(obj, keys, depth=0):
 if depth > 5:
  return None
 if isinstance(obj, dict):
  if _zih(obj, keys) is not None:
   return obj
  kids = obj.values()
 elif isinstance(obj, list):
  kids = obj[:20]
 else:
  return None
 for c in kids:
  if isinstance(c, (dict, list)):
   r = _zka(c, keys, depth + 1)
   if r is not None:
    return r
 return None
def _zpx(v):
 if v is None:
  return []
 if isinstance(v, str):
  return [x.strip() for x in re.split(r"[,\n;|]+", v) if x.strip()]
 if isinstance(v, dict):
  v = list(v.keys())
 out = []
 if isinstance(v, list):
  for x in v:
   if isinstance(x, dict):
    x = _zih(x, ("range", "prefix", "name", "id", "value", "code"))
   if x is not None and x != "":
    out.append(str(x).strip())
 return out
def _zeu(obj, ep):
 items = _dig(obj, ep.get("list_path")) if ep.get("list_path") else None
 if items is None:
  if isinstance(obj, list):
   items = obj
  else:
   items = _zqc(obj) or _znf(obj)
   if items is None and isinstance(obj, dict):
    for v in obj.values():
     if isinstance(v, list) and v and all(isinstance(x, str) for x in v):
      items = v
      break
 if isinstance(items, list) and items and all(isinstance(x, dict) and x.get("service") and x.get("range") and not x.get("ranges") for x in items):
  _g = {}
  def _hits(x):
   try:
    return -float(x.get("hits") or 0)
   except Exception:
    return 0
  for x in sorted(items, key=_hits):
   _g.setdefault(str(x["service"]), []).append(str(x["range"]))
  items = [{"sid": k, "ranges": v} for k, v in _g.items()]
 if isinstance(items, dict):
  conv = []
  for k, v in items.items():
   if isinstance(v, (list, str)):
    conv.append({"sid": k, "ranges": _zpx(v)})
   elif isinstance(v, dict):
    conv.append(dict(v, _key=k))
  items = conv
 if not isinstance(items, list):
  return None
 out = []
 for it in items:
  if isinstance(it, str):
   it = {"sid": it, "ranges": []}
  if not isinstance(it, dict):
   continue
  sid = it.get(ep.get("sid_key") or "sid")
  if sid in (None, ""):
   sid = _zih(it, _zsg)
  if sid in (None, ""):
   continue
  raw = it.get(ep.get("ranges_key") or "ranges")
  if raw in (None, "", []):
   raw = _zih(it, _zro)
  n = dict(it)
  n["sid"] = sid if isinstance(sid, str) else str(sid)
  n["ranges"] = _zpx(raw)
  out.append(n)
 return out
def _znb(obj, ep):
 items = _dig(obj, ep.get("list_path")) if ep.get("list_path") else None
 if items is None:
  if isinstance(obj, list) and obj and all(isinstance(x, dict) for x in obj):
   items = obj
  else:
   items = _zqc(obj) or _znf(obj)
   if items is None:
    rec = _zka(obj, _zhu)
    items = [rec] if rec else None
 if isinstance(items, dict):
  items = list(items.values()) if all(isinstance(v, dict) for v in items.values()) else [items]
 if not isinstance(items, list):
  return None
 out = []
 for it in items:
  if not isinstance(it, dict):
   continue
  n = dict(it)
  n["number"] = it.get(ep.get("number_key") or "number") or _zih(it, _zhu) or ""
  msg = ""
  for k in (ep.get("message_keys") or ["message"]):
   if it.get(k):
    msg = it.get(k)
    break
  if not msg:
   msg = _zih(it, _zsh) or ""
  n["message"] = msg
  n["otp_id"] = it.get(ep.get("id_key") or "otp_id") or _zih(it, _zso) or ""
  out.append(n)
 return out
def _znl(obj, ep):
 d = _dig(obj, ep.get("data_path")) if ep.get("data_path") else obj
 if isinstance(d, list):
  d = next((x for x in d if isinstance(x, dict)), d[0] if d else None)
 if isinstance(d, (str, int)) and not isinstance(d, bool):
  digits = re.sub(r"\D", "", str(d))
  if len(digits) >= 7:
   return {"number": str(d).strip(), "otp_now": False, "otp": None, "sms": None}
  d = None
 if not isinstance(d, dict):
  d = _zka(obj, _zhu)
 if not isinstance(d, dict):
  return None
 number = d.get(ep.get("number_key") or "number") or _zih(d, _zhu)
 if not number:
  rec = _zka(obj, _zhu)
  if rec is not None:
   d, number = rec, _zih(rec, _zhu)
 if not number:
  return None
 out = {
"number":  number,
"otp_now": bool(d.get(ep.get("otp_now_key") or "otp_now", False)),
"otp":     d.get(ep.get("otp_key") or "otp"),
"sms":     d.get(ep.get("sms_key") or "sms"),
}
 rid = d.get(ep.get("request_id_key") or "request_id") or d.get("request_id") or d.get("id")
 if rid is not None:
  out["request_id"] = rid
 return out
def _zhp(v):
 if isinstance(v, bool):
  return None
 if isinstance(v, (int, float)):
  return float(v)
 if isinstance(v, str):
  m = re.search(r"-?\d[\d,]*\.?\d*", v)
  if m:
   try:
    return float(m.group(0).replace(",", ""))
   except ValueError:
    return None
 if isinstance(v, dict):
  for k in ("balance", "amount", "value", "available"):
   if k in v:
    r = _zhp(v.get(k))
    if r is not None:
     return r
 return None
def _zig(obj, depth=0):
 if depth > 5:
  return None
 if isinstance(obj, dict):
  low = {_zoy(k): v for k, v in obj.items()}
  for k in _zsi:
   if k in low:
    r = _zhp(low[k])
    if r is not None:
     return r
  for k, v in low.items():
   if any(t in k for t in ("balance", "credit", "wallet", "funds")) and not isinstance(v, (dict, list)):
    r = _zhp(v)
    if r is not None:
     return r
  for v in obj.values():
   if isinstance(v, (dict, list)):
    r = _zig(v, depth + 1)
    if r is not None:
     return r
 elif isinstance(obj, list):
  for v in obj[:5]:
   r = _zig(v, depth + 1)
   if r is not None:
    return r
 return None
def _ziu(obj, path=""):
 if path:
  return _zhp(_dig(obj, path))
 if isinstance(obj, (int, float, str)):
  return _zhp(obj)
 r = _zig(obj)
 if r is None and isinstance(obj, dict) and isinstance(obj.get("text"), str):
  r = _zhp(obj["text"])
 return r
def _zmj(obj):
 if not isinstance(obj, dict):
  return False
 low = {_zoy(k): v for k, v in obj.items()}
 st = low.get("status")
 if isinstance(st, str) and st.strip().lower() in ("error", "fail", "failed", "failure"):
  return True
 for k in ("success", "ok"):
  if k in low and low[k] is False:
   return True
 err = low.get("error")
 if err is True or (isinstance(err, str) and err.strip()):
  return True
 return False
def _zb9(e):
 msg = str(e).strip()
 return (type(e).__name__ + (": " + msg if msg else ""))[:160]
def _zek(pid, ok, err="", **extra):
 st = _zgr.setdefault(pid, {})
 st.update({"ok": ok, "err": err, "ts": time.time()})
 st.update(extra)
def _zco(u):
 u = str(u or "").strip()
 if not u:
  return "", []
 if "://" in u:
  scheme, rest = u.split("://", 1)
  if "/" in rest:
   host, path = rest.split("/", 1)
   return f"{scheme}://{host}", [p for p in path.split("/") if p]
  return f"{scheme}://{rest}", []
 return "", [p for p in u.lstrip("/").split("/") if p]
def _zfs(base_url, path):
 path = str(path or "").strip()
 if not path:
  return str(base_url or "").rstrip("/")
 if path.startswith(("http://", "https://")):
  return path.rstrip("/")
 if path.startswith("?"):
  base = str(base_url or "").strip().rstrip("/")
  return base + path
 base = str(base_url or "").strip().rstrip("/")
 if not base:
  return path if path.startswith("/") else "/" + path
 base_root, base_segs = _zco(base)
 path_segs = [p for p in path.lstrip("/").split("/") if p]
 if not path_segs:
  return base
 while path_segs and base_segs:
  matched = 0
  max_k = min(len(path_segs), len(base_segs))
  for k in range(max_k, 0, -1):
   if base_segs[-k:] == path_segs[:k]:
    matched = k
    break
  if matched:
   path_segs = path_segs[matched:]
  break
 joined = "/".join(base_segs + path_segs)
 if base_root:
  return f"{base_root}/{joined}" if joined else base_root
 return "/" + joined if joined else "/"
def _zg2(base_url, path):
 path = str(path or "").strip()
 if path.startswith(("http://", "https://")):
  return [path]
 primary = _zfs(base_url, path)
 seen = {primary}
 out = [primary]
 base = str(base_url or "").strip().rstrip("/")
 base_root, base_segs = _zco(base)
 path_segs = [p for p in path.lstrip("/").split("/") if p]
 if base_segs:
  alt_base = base_root + ("/" + "/".join(base_segs[:-1]) if len(base_segs) > 1 else "")
  if not alt_base and base_root:
   alt_base = base_root
  if alt_base:
   u = _zfs(alt_base, path)
   if u not in seen:
    seen.add(u); out.append(u)
 if base_root:
  u = base_root + "/" + "/".join(path_segs) if path_segs else base_root
  if u not in seen:
   seen.add(u); out.append(u)
 naive = base + (path if path.startswith("/") else "/" + path)
 if naive not in seen:
  seen.add(naive); out.append(naive)
 if path_segs and base_segs and path_segs[0] == base_segs[-1]:
  u = _zfs(base, "/" + "/".join(path_segs[1:]))
  if u not in seen:
   seen.add(u); out.append(u)
 return out
def _zk6(prof, key):
 key = str(key or "").strip()
 extra = {str(k): str(v) for k, v in (prof.get("extra_headers") or {}).items()}
 if not key:
  yield dict(extra), {}
  return
 h, p = dict(extra), {}
 if prof.get("auth_query_param"):
  p[prof["auth_query_param"]] = key
 elif prof.get("auth_header"):
  h[prof["auth_header"]] = f"{prof.get('auth_prefix') or ''}{key}"
 else:
  h["X-API-Key"] = key
 yield h, p
 alts = [
({"X-API-Key": key}, {}),
({"Authorization": f"Bearer {key}"}, {}),
({"Authorization": f"Token {key}"}, {}),
({"Authorization": key}, {}),
({"api-key": key}, {}),
({"Api-Key": key}, {}),
({}, {"key": key}),
({}, {"api_key": key}),
({}, {"apikey": key}),
({}, {"token": key}),
]
 seen = set()
 def _sig(hh, pp):
  return (tuple(sorted(hh.items())), tuple(sorted(pp.items())))
 seen.add(_sig(h, p))
 for hh, pp in alts:
  full_h = dict(extra); full_h.update(hh)
  s = _sig(full_h, pp)
  if s in seen:
   continue
  seen.add(s)
  yield full_h, pp
async def _zeh(p, kind, template_values=None, with_meta=False):
 base_url = str(p.get("base_url") or "").strip().rstrip("/")
 key = str(p.get("api_key") or "").strip()
 prof = _zal(p)
 ep = prof.get(kind) or {}
 path = str(ep.get("path") or "").strip()
 if template_values and "{" in path:
  for k, v in (template_values or {}).items():
   path = path.replace("{" + str(k) + "}", str(v))
 if not base_url:
  raise RuntimeError("Base URL is not set")
 if not path:
  raise RuntimeError(f"endpoint '{kind}' is not set")
 method = str(ep.get("method") or "GET").upper()
 body_kwargs = {}
 if method != "GET":
  body = _zev(ep.get("body") or {}, template_values or {})
  if str(ep.get("body_type") or "json").lower() == "form":
   body_kwargs["data"] = body
  else:
   body_kwargs["json"] = body
 urls = _zg2(base_url, path)
 is_v4 = "hashinur.site" in base_url.lower() or base_url.rstrip("/").endswith("/v1.php") or path.startswith("?")
 if not is_v4:
  for alt_path in _zg5.get(kind, []):
   if alt_path == path:
    continue
   for b in _zgo(base_url):
    for u in _zg2(b, alt_path):
     if u not in urls:
      urls.append(u)
  urls = urls[:12]
 else:
  urls = urls[:1]
 auth_list = list(_zk6(prof, key))
 last_err = "request failed"
 max_attempts = 2 if is_v4 else min(8, max(len(urls), 1) * min(3, len(auth_list)))
 attempt = 0
 url_i, auth_i = 0, 0
 tried = set()
 while attempt < max_attempts:
  url = urls[url_i % len(urls)]
  headers, params = auth_list[auth_i % len(auth_list)]
  sig = (url, tuple(sorted(headers.items())), tuple(sorted(params.items())))
  if sig in tried:
   auth_i += 1
   if auth_i % len(auth_list) == 0:
    url_i += 1
   if url_i >= len(urls) and auth_i >= len(auth_list):
    break
   continue
  tried.add(sig)
  attempt += 1
  try:
   r = await _zgh.request(method, httpx.URL(url).copy_merge_params(params) if params else url, headers=headers, **body_kwargs)
  except Exception as e:
   last_err = _zb9(e)
   url_i += 1
   continue
  code = r.status_code
  if code >= 400:
   last_err = f"HTTP {code}"
   if code in (401, 403):
    auth_i += 1
    if auth_i >= len(auth_list):
     auth_i = 0
     url_i += 1
    continue
   if code in (400, 404, 405, 502, 503):
    url_i += 1
    continue
   url_i += 1
   if url_i >= len(urls):
    raise RuntimeError(last_err)
   continue
  fmt = str(ep.get("format") or prof.get("format") or "auto")
  data, used = _zpw(r.text, r.headers.get("content-type", ""), fmt)
  if data is None:
   last_err = f"unreadable response ({used})"
   url_i += 1
   continue
  if prof.get("ok_field"):
   if str(_dig(data, prof["ok_field"])) != str(prof.get("ok_value")):
    last_err = f"provider returned a non-success response for '{kind}'"
    auth_i += 1
    if auth_i >= len(auth_list):
     auth_i = 0
     url_i += 1
    continue
  elif _zmj(data):
   last_err = f"provider returned an error for '{kind}'"
   auth_i += 1
   if auth_i >= len(auth_list):
    auth_i = 0
    url_i += 1
   continue
  if url != urls[0] and not path.startswith(("http://", "https://")):
   try:
    base_root, _ = _zco(base_url)
    if base_root and url.startswith(base_root):
     adj = url[len(base_root):] or "/"
     cur_prof = p.get("profile") if isinstance(p.get("profile"), dict) else {}
     kind_prof = dict((cur_prof.get(kind) or {}) if isinstance(cur_prof.get(kind), dict) else {})
     if kind_prof.get("path") != adj:
      kind_prof["path"] = adj
      _zap(p["id"], profile=_zcr(cur_prof, {kind: kind_prof}))
      print(f"[panel {_zbk(p)}] auto-adjusted {kind} path -> {adj}")
   except Exception as e:
    print(f"[panel] path auto-save skipped: {e}")
  return (data, used, code) if with_meta else data
 raise RuntimeError(last_err)
async def _zox(p):
 try:
  obj = await _zeh(p, "services")
  items = _zeu(obj, _zal(p)["services"])
  if items is None:
   raise RuntimeError("no service list found in the response")
  return items
 except Exception as first_err:
  try:
   await _zfk(p, kinds=("services", "otps", "balance"))
   p = _zcj(p["id"]) or p
   obj = await _zeh(p, "services")
   items = _zeu(obj, _zal(p)["services"])
   if items is None:
    raise RuntimeError("no service list found in the response")
   return items
  except Exception:
   raise first_err
async def _zri(p):
 obj = await _zeh(p, "otps")
 items = _znb(obj, _zal(p)["otps"])
 if items is None:
  raise RuntimeError("no OTP list found in the response")
 return items
async def _zl9():
 panels = _zd1()
 results = await asyncio.gather(*[_zox(p) for p in panels], return_exceptions=True) if panels else []
 out, new_map, ok_any = [], {}, False
 for p, res in zip(panels, results):
  if isinstance(res, BaseException):
   _zek(p["id"], False, _zb9(res))
   print(f"[panel {_zbk(p)}] services error: {_zb9(res)}")
   continue
  ok_any = True
  _zek(p["id"], True, "", services=len(res))
  for it in res:
   out.append(it)
   for r in (it.get("ranges") or []):
    ids = new_map.setdefault(str(r), [])
    if p["id"] not in ids:
     ids.append(p["id"])
 if panels and not ok_any:
  return None
 try:
  out.extend(_zit())
 except Exception as e:
  print(f"[manual numbers] {e}")
 _zik.clear()
 _zik.update(new_map)
 return _zg3(out)
def _zg3(services):
 merged = {}
 for svc in services:
  key = str(svc.get("sid", "")).strip().upper()
  if key not in merged:
   merged[key] = dict(svc, ranges=list(dict.fromkeys(svc.get("ranges") or [])))
   continue
  cur, new = merged[key]["ranges"], list(svc.get("ranges") or [])
  merged[key]["ranges"] = list(dict.fromkeys(new + cur if svc.get("manual") else cur + new))
 return list(merged.values())
async def _zeq():
 panels = _zd1()
 if not panels:
  return []
 results = await asyncio.gather(*[_zri(p) for p in panels], return_exceptions=True)
 out, ok_any = [], False
 for p, res in zip(panels, results):
  if isinstance(res, BaseException):
   _zek(p["id"], False, _zb9(res))
   print(f"[panel {_zbk(p)}] otp list error: {_zb9(res)}")
   continue
  ok_any = True
  _zek(p["id"], True, "")
  out.extend(res)
 return out if ok_any else None
_ZGN_ERR = {"msg": ""}
def _zgn_note(uid):
 try:
  if not is_admin(uid):
   return ""
  m = str(_ZGN_ERR.get("msg") or "").strip()
  if not m:
   return ""
  return "\n\n⚙︎ <b>Admin debug:</b> <code>" + html.escape(m[:300]) + "</code>"
 except Exception:
  return ""
_zcool = {}
_zwhy = {}
async def api_get_number(range_str):
 if "#" in str(range_str):
  return _zfr(range_str)
 panels = _zd1()
 _ZGN_ERR["msg"] = ""
 if time.time() < _zcool.get(str(range_str), 0):
  _ZGN_ERR["msg"] = "এই দেশে এখন নাম্বার নেই, একটু পরে চেষ্টা করুন। আগের কারণ: " + _zwhy.get(str(range_str), "জানা নেই")
  return None
 if not panels:
  _ZGN_ERR["msg"] = "কোনো প্যানেল ON নেই (Admin → Panels)"
  return None
 by_id = {p["id"]: p for p in panels}
 order = [by_id[i] for i in _zik.get(str(range_str), []) if i in by_id]
 order += [p for p in panels if p not in order]
 for p in order:
  try:
   res = None
   if not str(p.get("api_key") or "").strip():
    _ZGN_ERR["msg"] = f"প্যানেল '{_zbk(p)}': API Key সেট করা নেই (Admin → Panels → Key)"
   if _zis_v4_panel(p):
    try:
     from urllib.parse import quote as _q
     _dg = re.sub(r"\D", "", str(range_str))
     _cc = (_zo(_dg, with_prefix=True) if _dg else "") or _dg
     if _cc:
      _pp = dict(p, profile=_zcr(p.get("profile") if isinstance(p.get("profile"), dict) else {},
{"getnum": {"path": "?action=getnum&country={country}&range={range}"}}))
      _obj = await _zeh(_pp, "getnum", {"range": _q(str(range_str)), "country": _q(str(_cc))})
      res = _znl(_obj, _zal(_pp)["getnum"])
    except Exception as _e:
     print(f"[getnum {range_str}] {_zb9(_e)}", flush=True)
     _ZGN_ERR["msg"] = f"প্যানেল এরর: {_zb9(_e)}"
     res = None
   if not res and not (_zis_v4_panel(p) and re.sub(r"\D", "", str(range_str))):
    obj = await _zeh(p, "getnum", {"range": range_str})
    res = _znl(obj, _zal(p)["getnum"])
   _want = _zo(re.sub(r"\D", "", str(range_str)), with_prefix=True)
   if res and _want and not re.sub(r"\D", "", str(res.get("number"))).startswith(_want):
    _ZGN_ERR["msg"] = f"এই দেশে নাম্বার পাওয়া যায়নি: {_want} চাইলে প্যানেল {str(res.get('number'))[:6]}… দিয়েছে"
    print(f"[getnum {range_str}] wrong country from panel: {str(res.get('number'))[:6]}", flush=True)
    _zwhy[str(range_str)] = _ZGN_ERR["msg"]
    _zcool[str(range_str)] = time.time() + 30
    res = None
   if res:
    _zek(p["id"], True, "")
    return res
   if not _ZGN_ERR["msg"]:
    _ZGN_ERR["msg"] = f"প্যানেল '{_zbk(p)}' সাড়া দিয়েছে কিন্তু রেসপন্সে নাম্বার নেই"
  except Exception as e:
   _ZGN_ERR["msg"] = f"প্যানেল '{_zbk(p)}': {_zb9(e)}"
   _zek(p["id"], False, _zb9(e))
   print(f"[panel {_zbk(p)}] get number error: {_zb9(e)}")
 _zwhy[str(range_str)] = _ZGN_ERR["msg"]
 _zcool[str(range_str)] = max(_zcool.get(str(range_str), 0), time.time() + 20)
 return None
_zpa = tuple(_zg5["balance"])
def _zgo(base_url):
 base = str(base_url or "").strip().rstrip("/")
 if not base:
  return []
 if not base.startswith(("http://", "https://")):
  base = "https://" + base
 root = base
 for suf in ("/bot/api", "/api/v1", "/bot", "/api", "/v1"):
  if root.endswith(suf):
   root = root[: -len(suf)]
   break
 root = root.rstrip("/")
 out, seen = [], set()
 for suf in _zim:
  u = (root + suf).rstrip("/") or root
  if u not in seen:
   seen.add(u)
   out.append(u)
 if base in out:
  out.remove(base)
 out.insert(0, base)
 return out
async def _zp9(p, kind, path, template_values=None):
 """One-shot request for discovery — no recursive auto-adjust loops."""
 base_url = str(p.get("base_url") or "").strip().rstrip("/")
 key = str(p.get("api_key") or "").strip()
 prof = _zal(p)
 ep = dict(prof.get(kind) or {})
 ep["path"] = path
 method = str(ep.get("method") or ("POST" if kind == "getnum" else "GET")).upper()
 urls = []
 for b in _zgo(base_url):
  for u in _zg2(b, path):
   if u not in urls:
    urls.append(u)
 body_kwargs = {}
 if method != "GET":
  body = _zev(ep.get("body") or ({"range": "{range}"} if kind == "getnum" else {}), template_values or {"range": "000"})
  if str(ep.get("body_type") or "json").lower() == "form":
   body_kwargs["data"] = body
  else:
   body_kwargs["json"] = body
 auth_list = list(_zk6(prof, key))
 last = "no response"
 for url in urls[:6]:
  for headers, params in auth_list[:4]:
   try:
    r = await _zgh.request(method, httpx.URL(url).copy_merge_params(params) if params else url, headers=headers, **body_kwargs)
   except Exception as e:
    last = _zb9(e)
    continue
   if r.status_code >= 400:
    last = f"HTTP {r.status_code}"
    continue
   data, used = _zpw(r.text, r.headers.get("content-type", ""), str(prof.get("format") or "auto"))
   if data is None:
    last = f"unreadable ({used})"
    continue
   if _zmj(data) and kind != "balance":
    last = "provider error body"
    continue
   if kind == "services":
    items = _zeu(data, {**_z2["services"], **ep})
    if not items:
     last = "no services list"
     continue
   elif kind == "otps":
    items = _znb(data, {**_z2["otps"], **ep})
    if items is None:
     last = "no otp list"
     continue
   elif kind == "getnum":
    res = _znl(data, {**_z2["getnum"], **ep})
    if res is None and not (isinstance(data, dict) and any(k in str(data).lower() for k in ("number", "phone", "no", "empty", "stock"))):
     last = "no number payload"
     continue
   elif kind == "balance":
    val = _ziu(data, ep.get("balance_path") or "")
    if val is None:
     last = "no balance value"
     continue
   orig = base_url
   rel = path
   try:
    br, _ = _zco(orig)
    if br and url.startswith(br):
     rel = url[len(br):] or "/"
     if not rel.startswith("/"):
      rel = "/" + rel
   except Exception:
    pass
   return {"ok": True, "path": rel, "url": url, "data": data, "format": used}
 return {"ok": False, "err": last}
async def _zrh(p):
 base = str(p.get("base_url") or "").strip().rstrip("/")
 key = str(p.get("api_key") or "").strip()
 if not base.startswith(("http://", "https://")):
  base = "https://" + base
 root = re.match(r"https?://[^/]+", base).group(0)
 out = []
 for path in ("", "/docs", "/openapi.json", "/swagger.json", "/api", "/bot/api"):
  try:
   r = await _zgh.get(root + path, headers={"X-API-Key": key, "Authorization": "Bearer " + key}, timeout=10)
  except Exception as e:
   out.append(f"{path or '/'} -> {_zb9(e)[:60]}")
   continue
  line = f"{path or '/'} -> HTTP {r.status_code}"
  if r.status_code < 400:
   try:
    j = r.json()
    ps = j.get("paths") if isinstance(j, dict) else None
    line += " | " + (", ".join(list(ps)[:25]) if ps else r.text.strip().replace("\n", " ")[:150])
   except Exception:
    line += " | " + r.text.strip().replace("\n", " ")[:150]
  out.append(line)
 return html.escape("\n".join(out))[:1500]
async def _zfk(p, kinds=None):
 kinds = list(kinds or ("services", "otps", "balance"))
 cur = p.get("profile") if isinstance(p.get("profile"), dict) else {}
 found = {}
 lines = []
 for kind in kinds:
  configured = ((cur.get(kind) or {}) if isinstance(cur.get(kind), dict) else {}).get("path") or ""
  candidates = []
  if configured:
   candidates.append(configured)
  for c in _zg5.get(kind, []):
   if c not in candidates:
    candidates.append(c)
  best = None
  for path in candidates:
   res = await _zp9(p, kind, path)
   if res.get("ok"):
    best = res
    break
  if best:
   found[kind] = best["path"]
   patch = {kind: {"path": best["path"]}}
   if kind == "balance":
    patch[kind]["method"] = "GET"
   cur = _zcr(cur, patch)
   lines.append(f"✓ {kind}: <code>{html.escape(best['path'])}</code>")
  else:
   lines.append(f"✕ {kind}: পাওয়া যায়নি" + (f" ({html.escape(str(best.get('err') if best else ''))})" if False else ""))
 if found:
  _zap(p["id"], profile=cur)
  try:
   svc_path = found.get("services") or ""
   base = str(p.get("base_url") or "").rstrip("/")
   br, segs = _zco(base)
   if svc_path.startswith("/bot/") and segs == ["api"]:
    _zap(p["id"], base_url=br + "/bot")
    lines.append("⚙︎ Base URL auto-fixed → <code>" + html.escape(br + "/bot") + "</code>")
   elif svc_path.startswith("/api/") and not segs:
    _zap(p["id"], base_url=br)
  except Exception as e:
   print(f"[discover] base fix: {e}")
  lines.insert(0, "• <b>AUTO-DISCOVER</b> — কাজ করা এন্ডপয়েন্ট সেভ হয়েছে:")
 else:
  lines.insert(0, "▲ <b>AUTO-DISCOVER</b> — কোনো এন্ডপয়েন্ট রেসপন্স দেয়নি। Base URL ভুল হতে পারে, API বন্ধ, অথবা কী/IP ব্লক।")
  try:
   lines.append("\n⌕ <b>সার্ভার প্রোব:</b>\n<pre>" + await _zrh(p) + "</pre>")
  except Exception as e:
   print(f"[discover] probe: {e}")
 return "\n".join(lines)
async def _zdh(p):
 prof = _zal(p)
 ep = prof.get("balance") or {}
 fixed = str(ep.get("path") or "").strip()
 paths = [fixed] if fixed else list(_zpa)
 base_prof = p.get("profile") if isinstance(p.get("profile"), dict) else {}
 async def _try(path):
  q = dict(p)
  q["profile"] = _zcr(base_prof, {"balance": {"path": path}})
  try:
   obj = await _zeh(q, "balance")
   val = _ziu(obj, ep.get("balance_path"))
   return path, val, ("" if val is not None else "no balance value in the response")
  except Exception as e:
   return path, None, _zb9(e)
 results = await asyncio.gather(*[_try(x) for x in paths])
 last = "balance endpoint not found"
 for path, val, err in results:
  if val is not None:
   if not fixed:
    _zap(p["id"], profile=_zcr(base_prof, {"balance": {"path": path}}))
   _zff[p["id"]] = {"value": val, "ts": time.time(), "err": ""}
   return val
  if err:
   last = err
 _zff[p["id"]] = {"value": None, "ts": time.time(), "err": last}
 return None
async def _zrd(p):
 lines = []
 try:
  disc = await _zfk(p)
  lines.append(disc)
  lines.append("")
  p = _zcj(p["id"]) or p
 except Exception as e:
  lines.append(f"▲ Auto-discover: <code>{html.escape(_zb9(e))}</code>")
 for kind, label, fn in (("services", "Services", _zeu), ("otps", "OTP list", _znb)):
  try:
   obj, used, code = await _zeh(p, kind, with_meta=True)
   items = fn(obj, _zal(p)[kind])
   if items is None:
    lines.append(f"▲ {label}: format <b>{used}</b> পড়া গেছে, কিন্তু তালিকা পাওয়া যায়নি")
   else:
    keys = ", ".join(list(items[0].keys())[:6]) if items else "—"
    lines.append(f"✓ {label}: <b>{used}</b> · {len(items)} টি · keys: <code>{html.escape(keys)}</code>")
  except Exception as e:
   lines.append(f"✕ {label}: <code>{html.escape(_zb9(e))}</code>")
 val = await _zdh(p)
 if val is not None:
  lines.append(f"✓ Balance: <b>{val:g}</b>")
 else:
  lines.append(f"▲ Balance: <code>{html.escape((_zff.get(p['id']) or {}).get('err') or 'n/a')}</code>")
 lines.append("ℹ️ Get-number টেস্ট করা হয়নি (এতে আসল নাম্বার খরচ হয়)")
 return "\n".join(lines)
def _zr9(key):
 key = str(key or "")
 return (key[:4] + "…" + key[-3:]) if len(key) > 10 else ("••••" if key else "— none —")
def _zqd(pid):
 b = _zff.get(pid)
 if not b:
  return ""
 return " · ৳ n/a" if b.get("value") is None else f" · ৳ {b['value']:g}"
def _zho():
 B = InlineKeyboardButton
 panels = _zei()
 on = [p for p in panels if p.get("enabled", True)]
 lines = []
 for i, p in enumerate(panels, 1):
  st = _zgr.get(p["id"]) or {}
  if not p.get("enabled", True):
   tag = "• OFF"
  elif st.get("ok") is False:
   tag = "• ON (error)"
  else:
   tag = "• ON"
  lines.append(f"{i}. <b>{html.escape(_zbk(p))}</b> — {tag}{_zqd(p['id'])}")
 text = ("• <b>PANELS</b>\n\n<blockquote>" + ("\n".join(lines) or "— কোনো প্যানেল নেই —") + "</blockquote>\n"
f"• চালু: <b>{len(on)}</b> / {len(panels)}\n\n"
"<blockquote>প্যানেলের নাম শুধু অ্যাডমিন দেখতে পায় — ইউজাররা কখনো দেখে না।\n"
"✓/✕ চাপলে সেই প্যানেল ON/OFF হবে · ⚙︎ চাপলে সেটিংস।</blockquote>")
 rows = []
 for p in panels:
  en = p.get("enabled", True)
  rows.append([B(("✓ " if en else "✕ ") + _zbk(p)[:24], callback_data=f"pnl_t_{p['id']}", style="success" if en else "danger"),
B("⚙︎", callback_data=f"pnl_e_{p['id']}", style="primary")])
 rows.append([B("✚ Add Panel", callback_data="pnl_add", style="success"), B("৳ Balances", callback_data="pnl_bal", style="primary")])
 rows.append([B("• Refresh services", callback_data="pnl_ref", style="primary")])
 rows.append([B("← Back", callback_data="ss_grp_api", style="danger")])
 return text, rows
def _zc6(p):
 B = InlineKeyboardButton
 pid = p["id"]
 en = p.get("enabled", True)
 st = _zgr.get(pid) or {}
 prof = _zal(p)
 lines = [
f"• Name: <b>{html.escape(_zbk(p))}</b>",
f"• Status: <b>{'ON' if en else 'OFF'}</b>",
f"⊕ URL: <code>{html.escape(str(p.get('base_url') or '—'))}</code>",
f"⚿ Key: <code>{html.escape(_zr9(p.get('api_key')))}</code>",
f"• Format: <code>{html.escape(str(prof.get('format') or 'auto'))}</code>",
]
 if st.get("ok") is False and st.get("err"):
  lines.append(f"▲ Last error: <code>{html.escape(str(st['err']))}</code>")
 elif st.get("services") is not None:
  lines.append(f"• Services: <b>{st['services']}</b>")
 b = _zff.get(pid)
 if b:
  lines.append(f"৳ Balance: <b>{b['value']:g}</b>" if b.get("value") is not None else f"৳ Balance: <code>{html.escape(str(b.get('err') or 'n/a'))}</code>")
 text = "⚙︎ <b>PANEL SETTINGS</b>\n\n<blockquote>" + "\n".join(lines) + "</blockquote>"
 rows = [
[B("✓ ON — চাপলে OFF হবে" if en else "✕ OFF — চাপলে ON হবে", callback_data=f"pnl_te_{pid}", style="success" if en else "danger")],
[B("✎ Name", callback_data=f"pnl_n_{pid}", style="primary"), B("⊕ URL", callback_data=f"pnl_u_{pid}", style="primary"),
B("⚿ Key", callback_data=f"pnl_k_{pid}", style="primary")],
[B("• Profile / Format", callback_data=f"pnl_pf_{pid}", style="primary"), B("• Test", callback_data=f"pnl_test_{pid}", style="success")],
[B("৳ Balance", callback_data=f"pnl_b_{pid}", style="success")],
[B("✖︎ Delete", callback_data=f"pnl_del_{pid}", style="danger")],
[B("← Back", callback_data="pnl_home", style="danger")],
]
 return text, rows
def _bg(coro):
 t = asyncio.ensure_future(coro)
 _zj1.add(t)
 t.add_done_callback(_zj1.discard)
async def _zqp(update, context, data):
 q = update.callback_query
 uid = q.from_user.id
 B = InlineKeyboardButton
 if not is_admin(uid):
  await q.answer("Admins only.", show_alert=True)
  return
 if data == "pnl_home":
  await q.answer()
  await _z1(q, *_zho())
 elif data.startswith("pnl_t_"):
  p = _zni(data[len("pnl_t_"):])
  if p:
   _bg(_zt())
   await q.answer("✓ ON" if p.get("enabled", True) else "✕ OFF")
  await _z1(q, *_zho())
 elif data.startswith("pnl_te_"):
  p = _zni(data[len("pnl_te_"):])
  if p:
   _bg(_zt())
   await q.answer("✓ ON" if p.get("enabled", True) else "✕ OFF")
   await _z1(q, *_zc6(p))
 elif data.startswith("pnl_e_"):
  p = _zcj(data[len("pnl_e_"):])
  await q.answer()
  if p:
   await _z1(q, *_zc6(p))
 elif data == "pnl_ref":
  await q.answer("• রিফ্রেশ হচ্ছে…")
  await _zt()
  await _z1(q, *_zho())
 elif data == "pnl_bal":
  await q.answer("৳ ব্যালেন্স আনা হচ্ছে…")
  act = _zd1()
  if act:
   await asyncio.gather(*[_zdh(p) for p in act], return_exceptions=True)
  await _z1(q, *_zho())
 elif data.startswith("pnl_b_"):
  p = _zcj(data[len("pnl_b_"):])
  await q.answer("৳ ব্যালেন্স আনা হচ্ছে…")
  if p:
   await _zdh(p)
   await _z1(q, *_zc6(_zcj(p["id"]) or p))
 elif data.startswith("pnl_test_"):
  p = _zcj(data[len("pnl_test_"):])
  await q.answer("• টেস্ট চলছে…")
  if p:
   report = await _zrd(p)
   await q.message.reply_text("• <b>PANEL TEST</b> — <b>" + html.escape(_zbk(p)) + "</b>\n\n<blockquote>" + report + "</blockquote>", parse_mode=_PH)
   await _z1(q, *_zc6(_zcj(p["id"]) or p))
 elif data == "pnl_add":
  await q.answer()
  _UD(context)["pnl_mode"] = {"step": "new_name"}
  await context.bot.send_message(uid, "✚ <b>নতুন প্যানেল</b>\n\nপ্যানেলের একটা নাম লিখুন (শুধু আপনি দেখবেন, ইউজাররা না):", parse_mode=_PH, reply_markup=_zb())
 elif data.startswith(("pnl_n_", "pnl_u_", "pnl_k_", "pnl_pf_")):
  prefix = next(k for k in ("pnl_pf_", "pnl_n_", "pnl_u_", "pnl_k_") if data.startswith(k))
  step = {"pnl_n_": "name", "pnl_u_": "url", "pnl_k_": "key", "pnl_pf_": "profile"}[prefix]
  p = _zcj(data[len(prefix):])
  await q.answer()
  if not p:
   return
  _UD(context)["pnl_mode"] = {"step": step, "pid": p["id"]}
  if step == "name":
   msg = "✎ নতুন <b>নাম</b> পাঠান:"
  elif step == "url":
   msg = "⊕ নতুন <b>BASE URL</b> পাঠান (যেমন: <code>https://panel.com/bot</code>):"
  elif step == "key":
   msg = "⚿ নতুন <b>API KEY</b> পাঠান (মুছতে <code>-</code> পাঠান):"
  else:
   cur = json.dumps(p.get("profile") or {}, indent=1, ensure_ascii=False)
   sample = json.dumps(_zmv, indent=1, ensure_ascii=False)
   msg = ("• <b>PROFILE (JSON)</b> পাঠান — শুধু যেগুলো বদলাতে চান সেগুলো দিলেই হবে। অটো-ডিটেক্ট চাইলে কিছু না দিলেও চলবে।\n\n"
f"<b>বর্তমান:</b>\n<pre>{html.escape(cur)}</pre>\n<b>উদাহরণ:</b>\n<pre>{html.escape(sample)}</pre>\n"
"• <code>\"format\"</code>: <code>auto</code> (ডিফল্ট) | json | jsonl | xml | html | csv | kv | text\n"
"• <code>path</code> = এন্ডপয়েন্ট, <code>list_path</code>/<code>data_path</code> = রেসপন্সের ভেতরের পথ (যেমন <code>data.otps</code>)\n"
"• <code>\"balance\": {\"path\": \"/api/me\", \"balance_path\": \"data.credit\"}</code>\n"
"• <code>{range}</code> রিকোয়েস্ট বডিতে রেঞ্জ বসায়\n"
"• সব রিসেট করতে <code>-</code> পাঠান")
  await context.bot.send_message(uid, msg, parse_mode=_PH, reply_markup=_zb())
 elif data.startswith("pnl_del_"):
  p = _zcj(data[len("pnl_del_"):])
  await q.answer()
  if p:
   await _z1(q, f"✖︎ <b>{html.escape(_zbk(p))}</b> প্যানেলটি মুছে ফেলবেন? এটি আর ফেরানো যাবে না।",
[[B("✓ হ্যাঁ, মুছুন", callback_data=f"pnl_delok_{p['id']}", style="danger"), B("✕ না", callback_data=f"pnl_e_{p['id']}", style="success")]])
 elif data.startswith("pnl_delok_"):
  _zqq(data[len("pnl_delok_"):])
  await q.answer("✖︎ মুছে ফেলা হয়েছে")
  _bg(_zt())
  await _z1(q, *_zho())
async def _zok(update, context):
 """Text replies of the • Panels menus (add / rename / URL / key / profile)."""
 uid = update.effective_user.id
 mode = _UD(context).get("pnl_mode") or {}
 step = mode.get("step")
 val = (update.message.text or "").strip()
 if val.upper() in ("CANCEL", "▲ CANCEL"):
  _UD(context)["pnl_mode"] = None
  await _RT(update,"▲ বাতিল করা হয়েছে।", reply_markup=_zd())
  return
 async def _done(msg, p=None):
  _UD(context)["pnl_mode"] = None
  _bg(_zt())
  await _RT(update,msg, reply_markup=_zd())
  if p:
   t, rows = _zc6(p)
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
 if step == "new_name":
  mode.update({"step": "new_url", "name": val})
  _UD(context)["pnl_mode"] = mode
  await _RT(update,"⊕ এবার <b>BASE URL</b> পাঠান (যেমন: <code>https://panel.com/bot</code>):", parse_mode=_PH, reply_markup=_zb())
 elif step == "new_url":
  if not val.startswith(("http://", "https://")):
   await _RT(update,"▲ সঠিক URL দিন (http:// বা https:// দিয়ে শুরু)।", reply_markup=_zb())
   return
  mode.update({"step": "new_key", "url": val})
  _UD(context)["pnl_mode"] = mode
  await _RT(update,"⚿ এবার <b>API KEY</b> পাঠান (না থাকলে <code>-</code>):", parse_mode=_PH, reply_markup=_zb())
 elif step == "new_key":
  p = _zr8(mode.get("name"), mode.get("url"), "" if val == "-" else val)
  await _done("• নতুন প্যানেল যোগ হয়েছে এবং ON আছে। ফরম্যাট অটো-ডিটেক্ট হবে — চাইলে • Test চাপুন।", p)
 elif step in ("name", "url", "key", "profile"):
  p = _zcj(mode.get("pid"))
  if not p:
   _UD(context)["pnl_mode"] = None
   await _RT(update,"▲ প্যানেল পাওয়া যায়নি।", reply_markup=_zd())
   return
  if step == "name":
   p = _zap(p["id"], name=val[:40] or p.get("name"))
   await _done("• নাম আপডেট হয়েছে।", p)
  elif step == "url":
   if not val.startswith(("http://", "https://")):
    await _RT(update,"▲ সঠিক URL দিন (http:// বা https:// দিয়ে শুরু)।", reply_markup=_zb())
    return
   p = _zap(p["id"], base_url=val.rstrip("/"))
   await _done("• Base URL আপডেট হয়েছে।", p)
  elif step == "key":
   p = _zap(p["id"], api_key="" if val == "-" else val)
   await _done("• API Key আপডেট হয়েছে।", p)
  else:
   if val == "-":
    p = _zap(p["id"], profile={})
    await _done("• প্রোফাইল রিসেট হয়েছে — এখন পুরোপুরি অটো-ডিটেক্ট।", p)
    return
   try:
    override = json.loads(val)
    if not isinstance(override, dict):
     raise ValueError("JSON must be an object")
   except Exception as e:
    await _RT(update,f"▲ সঠিক JSON দিন: {str(e)[:120]}", reply_markup=_zb())
    return
   cur = p.get("profile") if isinstance(p.get("profile"), dict) else {}
   p = _zap(p["id"], profile=_zcr(cur, override))
   await _done("• প্রোফাইল সেভ হয়েছে।", p)
 else:
  _UD(context)["pnl_mode"] = None
_zdv = asyncio.Queue()
_zsy = 5000
_zgh = httpx.AsyncClient(
timeout=httpx.Timeout(connect=2.0, read=4.0, write=3.0, pool=2.0),
limits=httpx.Limits(max_connections=30, max_keepalive_connections=10)
)
_NUM_SID = {}
class _ActiveNums(dict):
 def __setitem__(self, k, v):
  try:
   if isinstance(v, dict) and v.get("sid"):
    _NUM_SID[re.sub(r"\D", "", str(k))] = v["sid"]
    if len(_NUM_SID) > 8000:
     for _x in list(_NUM_SID)[:2000]:
      _NUM_SID.pop(_x, None)
  except Exception:
   pass
  super().__setitem__(k, v)
active_numbers = _ActiveNums()
_zhi = {}
_zci = {}
_zpq = 2.0
_zlx = 8.0
_zcx = {"services": []}
_zf3 = 60
_ZV4_COUNTRIES = [
("880", "🇧🇩 Bangladesh"),
("91", "🇮🇳 India"),
("92", "🇵🇰 Pakistan"),
("1", "🇺🇸 USA / Canada"),
("44", "🇬🇧 United Kingdom"),
("7", "🇷🇺 Russia"),
("996", "🇰🇬 Kyrgyzstan"),
("998", "🇺🇿 Uzbekistan"),
("992", "🇹🇯 Tajikistan"),
("993", "🇹🇲 Turkmenistan"),
("994", "🇦🇿 Azerbaijan"),
("995", "🇬🇪 Georgia"),
("90", "🇹🇷 Turkey"),
("62", "🇮🇩 Indonesia"),
("66", "🇹🇭 Thailand"),
("84", "🇻🇳 Vietnam"),
("63", "🇵🇭 Philippines"),
("60", "🇲🇾 Malaysia"),
("86", "🇨🇳 China"),
("81", "🇯🇵 Japan"),
("82", "🇰🇷 South Korea"),
("55", "🇧🇷 Brazil"),
("52", "🇲🇽 Mexico"),
("234", "🇳🇬 Nigeria"),
("233", "🇬🇭 Ghana"),
("254", "🇰🇪 Kenya"),
("255", "🇹🇿 Tanzania"),
("256", "🇺🇬 Uganda"),
("27", "🇿🇦 South Africa"),
("20", "🇪🇬 Egypt"),
("212", "🇲🇦 Morocco"),
("213", "🇩🇿 Algeria"),
("971", "🇦🇪 UAE"),
("966", "🇸🇦 Saudi Arabia"),
("964", "🇮🇶 Iraq"),
("98", "🇮🇷 Iran"),
("93", "🇦🇫 Afghanistan"),
("94", "🇱🇰 Sri Lanka"),
("95", "🇲🇲 Myanmar"),
("977", "🇳🇵 Nepal"),
("880", "🇧🇩 Bangladesh"),
("39", "🇮🇹 Italy"),
("33", "🇫🇷 France"),
("49", "🇩🇪 Germany"),
("34", "🇪🇸 Spain"),
("48", "🇵🇱 Poland"),
("40", "🇷🇴 Romania"),
("380", "🇺🇦 Ukraine"),
("375", "🇧🇾 Belarus"),
("373", "🇲🇩 Moldova"),
("370", "🇱🇹 Lithuania"),
("371", "🇱🇻 Latvia"),
("372", "🇪🇪 Estonia"),
("61", "🇦🇺 Australia"),
("64", "🇳🇿 New Zealand"),
("65", "🇸🇬 Singapore"),
("31", "🇳🇱 Netherlands"),
("46", "🇸🇪 Sweden"),
("47", "🇳🇴 Norway"),
("45", "🇩🇰 Denmark"),
("358", "🇫🇮 Finland"),
("351", "🇵🇹 Portugal"),
("30", "🇬🇷 Greece"),
("36", "🇭🇺 Hungary"),
("421", "🇸🇰 Slovakia"),
("420", "🇨🇿 Czechia"),
("43", "🇦🇹 Austria"),
("41", "🇨🇭 Switzerland"),
("32", "🇧🇪 Belgium"),
("353", "🇮🇪 Ireland"),
("972", "🇮🇱 Israel"),
("962", "🇯🇴 Jordan"),
("961", "🇱🇧 Lebanon"),
("20", "🇪🇬 Egypt"),
("221", "🇸🇳 Senegal"),
("225", "🇨🇮 Ivory Coast"),
("224", "🇬🇳 Guinea"),
("237", "🇨🇲 Cameroon"),
("250", "🇷🇼 Rwanda"),
("251", "🇪🇹 Ethiopia"),
("258", "🇲🇿 Mozambique"),
("260", "🇿🇲 Zambia"),
("263", "🇿🇼 Zimbabwe"),
("216", "🇹🇳 Tunisia"),
("218", "🇱🇾 Libya"),
("249", "🇸🇩 Sudan"),
("967", "🇾🇪 Yemen"),
("968", "🇴🇲 Oman"),
("965", "🇰🇼 Kuwait"),
("973", "🇧🇭 Bahrain"),
("974", "🇶🇦 Qatar"),
]
_ZV4_BASE_LIST = list(_ZV4_COUNTRIES)
def _zv4_default_ranges():
 seen = set()
 ranges = []
 for cc, label in _ZV4_BASE_LIST:
  if cc in seen:
   continue
  seen.add(cc)
  ranges.append(f"{cc}XXX")
 return ranges
_ZV4_DEFAULT_APPS = [
"WhatsApp", "Facebook", "Instagram", "Telegram", "TikTok",
"Google", "Gmail", "Twitter / X", "Discord", "Snapchat",
"IMO", "Viber", "Line", "WeChat", "Amazon",
"Microsoft", "Apple", "LinkedIn", "Twitch", "Other / Any",
]
def _zmanual_services():
 """Load admin-configured manual services from settings."""
 settings = _zc(_za)
 raw = settings.get("manual_services")
 if not isinstance(raw, list):
  return []
 out = []
 for s in raw:
  if not isinstance(s, dict):
   continue
  sid = str(s.get("sid") or s.get("name") or "").strip()
  if not sid:
   continue
  ranges = s.get("ranges")
  if isinstance(ranges, str):
   ranges = [x.strip() for x in ranges.replace(",", " ").split() if x.strip()]
  out.append({
"sid": sid,
"ranges": list(ranges) if isinstance(ranges, list) else _zv4_default_ranges(),
"enabled": s.get("enabled", True),
"manual": True,
"v4": True,
})
 return out
def _zsave_manual_services(svcs):
 settings = _zc(_za)
 settings["manual_services"] = [
{"sid": s["sid"], "ranges": s.get("ranges") or [], "enabled": s.get("enabled", True)}
for s in svcs
]
 _zf(settings, _za)
def _zv4_services():
 """Service list for V4SMS: admin manual services + default apps, each with country ranges."""
 ranges = _zv4_default_ranges()
 manual = _zmanual_services()
 if manual:
  return [s for s in manual if s.get("enabled", True)]
 return [{"sid": name, "ranges": list(ranges), "manual": True, "v4": True}
for name in _ZV4_DEFAULT_APPS]
def _zis_v4_panel(p):
 url = str(p.get("base_url") or "").lower()
 return "hashinur.site" in url or url.rstrip("/").endswith("/v1.php") or "v4sms" in url
async def _zt():
 global _zcx
 try:
  panels = _zd1()
  if panels and all(_zis_v4_panel(p) for p in panels):
   _zcx["services"] = _zv4_services()
   print(f"[services] V4SMS built-in countries loaded — {len(_zcx['services'][0].get('ranges', []))} ranges")
   return
  svcs = await _zl9()
  if svcs:
   _zcx["services"] = svcs
   print(f"[services] cache updated — {len(svcs)} service(s)")
  elif svcs is not None and not panels:
   _zcx["services"] = []
   print("[services] cache cleared — no active panel")
  else:
   _zcx["services"] = _zv4_services()
   print("[services] fallback V4 country list loaded")
 except Exception as e:
  print(f"[services] fetch error: {e}")
  _zcx["services"] = _zv4_services()
async def _zh5():
 while True:
  await _zt()
  await asyncio.sleep(_zf3)
def _zi():
 return _zcx["services"]
def _zc2():
 svcs = list(_zi() or [])
 if svcs:
  return svcs
 out, seen = [], set()
 try:
  for x in _zit():
   out.append(x)
   seen.add(str(x.get("sid")).strip().upper())
 except Exception:
  pass
 try:
  _zag()
  for n in list(_zb5.keys()):
   if n.startswith("svc_") and n[4:].strip().upper() not in seen:
    out.append({"sid": n[4:], "ranges": []})
    seen.add(n[4:].strip().upper())
 except Exception:
  pass
 return out
_znm = ("▲ <b>কোনো সার্ভিস লোড হয়নি</b>\n\n"
"<blockquote>কারণ: কোনো প্যানেল চালু নেই (বা প্যানেল থেকে সার্ভিস আসছে না)।\n"
"প্রথমে <b>• Panels</b> থেকে প্যানেল যোগ করুন বা ON করুন। "
"সেট হলে সার্ভিস নিজে লোড হবে, তারপর এখানে ON/OFF করতে পারবেন।</blockquote>")
def is_admin(user_id):
 return user_id in ADMINS
_zks = {
_zcz: [],
}
_zn9 = None
_zmr = {}
_zb5 = {}
def _zq(name, default=False):
 _zag()
 state = _zb5.get(name)
 if state is None:
  return bool(default)
 return state == "ON"
def _zl(name, on):
 conn = _zag()
 state = "ON" if on else "OFF"
 if _zb5.get(name) == state:
  return
 conn.execute(
"INSERT INTO switches (name, state) VALUES (?, ?) "
"ON CONFLICT(name) DO UPDATE SET state = excluded.state",
(name, state)
)
 conn.commit()
 _zb5[name] = state
def _znd(conn):
 for name, state in conn.execute("SELECT name, state FROM switches"):
  _zb5[name] = state
 def put(name, on):
  if name not in _zb5:
   _zl(name, on)
 settings = _zc(_za)
 changed = False
 for key in ("button_flags", "payment_flags"):
  old = settings.pop(key, None)
  changed = True if old is not None else changed
  if isinstance(old, dict):
   for k, v in old.items():
    put(k, bool(v))
 old = settings.pop("disabled_services", None)
 changed = True if old is not None else changed
 if isinstance(old, list):
  for sid in old:
   put("svc_" + str(sid), False)
 for key in ("old_number_delete", "number_template_v2"):
  if key in settings:
   put(key, bool(settings.pop(key)))
   changed = True
 if changed:
  _zf(settings, _za)
 for k, d in _za0.items():
  put(k, d)
 for k, d in _zcs.items():
  put(k, d)
 put("old_number_delete", False)
 put("number_template_v2", True)
def _zag():
 global _zn9
 if _zn9 is None:
  conn = sqlite3.connect(DATABASE_FILE, check_same_thread=False)
  try:
   conn.execute("PRAGMA journal_mode=DELETE")
   conn.execute("PRAGMA synchronous=FULL")
  except Exception:
   pass
  conn.execute(
"CREATE TABLE IF NOT EXISTS sections ("
"  section TEXT PRIMARY KEY,"
"  data TEXT NOT NULL"
")"
)
  conn.execute(
"CREATE TABLE IF NOT EXISTS switches ("
"  name TEXT PRIMARY KEY,"
"  state TEXT NOT NULL CHECK (state IN ('ON','OFF'))"
")"
)
  conn.commit()
  _zn9 = conn
  _znd(conn)
  try:
   if os.path.exists(_zef):
    os.remove(_zef)
  except OSError:
   pass
  try:
   _load_force_join()
   _load_otp_group()
  except Exception as _e:
   print(f"[settings load] {_e}")
  try:
   _zl("adv_compensation", False)
  except Exception:
   pass
 return _zn9
def _zc(section=_zk):
 if section == _zef:
  return []
 default = _zks.get(section, {})
 text = _zmr.get(section)
 if text is None:
  conn = _zag()
  row = conn.execute("SELECT data FROM sections WHERE section = ?", (section,)).fetchone()
  if row is None:
   return default
  text = row[0]
  _zmr[section] = text
 try:
  value = json.loads(text)
 except:
  return default
 return value if isinstance(value, type(default)) else default
def _zf(data, section=_zk):
 text = json.dumps(data)
 if _zmr.get(section) == text:
  return
 conn = _zag()
 conn.execute(
"INSERT INTO sections (section, data) VALUES (?, ?) "
"ON CONFLICT(section) DO UPDATE SET data = excluded.data",
(section, text)
)
 conn.commit()
 _zmr[section] = text
def _zhg():
 data = _zc(_zen)
 if not isinstance(data, dict):
  return {"numbers": set(), "ts": {}}
 nums = set(data.get("numbers") or [])
 return {"numbers": nums, "ts": data.get("ts") or {}}
def _zmz(data):
 payload = {"numbers": list(data.get("numbers") or []), "ts": data.get("ts") or {}}
 _zf(payload, _zen)
def _zgx(number: str) -> bool:
 n = _zn(number)
 used = _zhg()
 return n in used["numbers"]
def _zbb(number: str):
 n = _zn(number)
 if not n:
  return
 conn = _zag()
 try:
  conn.execute("BEGIN IMMEDIATE")
  data = _zhg()
  data["numbers"].add(n)
  data["ts"][n] = int(time.time())
  cutoff = int(time.time()) - 30 * 86400
  data["ts"] = {k: v for k, v in data["ts"].items() if v > cutoff}
  data["numbers"] = set(data["ts"].keys())
  _zmz(data)
  conn.commit()
 except Exception:
  try:
   conn.rollback()
  except Exception:
   pass
def _zac():
 data = _zc(_zj2)
 return data if isinstance(data, dict) else {}
def _zb0(data):
 _zf(data, _zj2)
def _zaq():
 data = _zc(_zct)
 return data if isinstance(data, dict) else {}
def _zbe(data):
 _zf(data, _zct)
def _zai():
 return _zc(_zeb)
def _zcc(data):
 _zf(data, _zeb)
def _zlh():
 return ''.join(random.choices(string.ascii_lowercase + string.digits, k=20))
def _zak():
 return _zc(_zcz)
def _zhd(banned_list):
 _zf(banned_list, _zcz)
def _zj(uid):
 banned_list = _zak()
 return str(uid) in banned_list
def _zp8(uid):
 banned_list = _zak()
 uid_str = str(uid)
 if uid_str not in banned_list:
  banned_list.append(uid_str)
  _zhd(banned_list)
  return True
 return False
def _zpr(uid):
 banned_list = _zak()
 uid_str = str(uid)
 if uid_str in banned_list:
  banned_list.remove(uid_str)
  _zhd(banned_list)
  return True
 return False
def _zas():
 return _zc(_zed)
def _zdu(data):
 _zf(data, _zed)
def _zi8(uid, count):
 referral_data = _zas()
 uid_str = str(uid)
 if uid_str not in referral_data:
  referral_data[uid_str] = {"referral_count": 0}
 referral_data[uid_str]["referral_count"] = count
 _zdu(referral_data)
def _zfb(uid, amount):
 rd = _zas()
 e = rd.setdefault(str(uid), {"referral_count": 0})
 e["earned"] = round(float(e.get("earned", 0.0)) + float(amount), 4)
 _zdu(rd)
def _zdx(uid):
 referral_data = _zas()
 uid_str = str(uid)
 return referral_data.get(uid_str, {}).get("referral_count", 0)
def _zcv():
 return _zc(_zee)
def _zp3(data):
 _zf(data, _zee)
def _za9(uid, number, range_text):
 db = _zcv()
 flag, name = _zo(number)
 db[_zn(number)] = {
"user_id": str(uid),
"number": f"+{_zn(number)}",
"range": range_text,
"country": f"{flag} {name}"
}
 _zp3(db)
def _zo(number, with_code=False, with_prefix=False):
 number = str(number).strip()
 country_map = _zq5()
 clean_num = str(number).replace('+', '').replace(' ', '').replace('-', '').strip()
 sorted_prefixes = sorted(country_map.keys(), key=len, reverse=True)
 for prefix in sorted_prefixes:
  if clean_num.startswith(prefix):
   if with_prefix:
    return prefix
   return country_map[prefix] if with_code else country_map[prefix][:2]
 if with_prefix:
  return ""
 return ("⛩️️", "Unknown", "??") if with_code else ("⛩️️", "Unknown")
_zq8 = {"2376": "237", "2250": "225", "2613": "261", "4077": "40", "76": "7", "77": "7"}
def _zfo(number):
 key = _zo(number, with_prefix=True)
 if not key:
  return ""
 if key in _zq8:
  return _zq8[key]
 if len(key) == 4 and key.startswith("1"):
  return "1"
 return key
def _zdr(number):
 n = re.sub(r"\D", "", str(number))
 pre = _zfo(n)
 if pre and n.startswith(pre) and len(n) > len(pre):
  return n[len(pre):]
 return n
def _zc9(number):
 return _zo(number, True)[2]
_zht = {
"facebook": "FACEBOOK", "fb": "FACEBOOK", "meta": "META", "instagram": "INSTAGRAM", "insta": "INSTAGRAM",
"tiktok": "TIKTOK", "twitter": "TWITTER", "x.com": "TWITTER", "snapchat": "SNAPCHAT", "snap": "SNAPCHAT",
"whatsapp": "WHATSAPP", "telegram": "TELEGRAM", "discord": "DISCORD", "messenger": "MESSENGER",
"linkedin": "LINKEDIN", "google": "GOOGLE", "gmail": "GOOGLE", "youtube": "YOUTUBE",
"amazon": "AMAZON", "microsoft": "MICROSOFT", "outlook": "MICROSOFT", "yahoo": "YAHOO",
"paypal": "PAYPAL", "binance": "BINANCE", "coinbase": "COINBASE", "spotify": "SPOTIFY",
"netflix": "NETFLIX", "uber": "UBER", "apple": "APPLE", "icloud": "APPLE", "bkash": "BKASH",
"nagad": "NAGAD", "rocket": "ROCKET", "stripe": "STRIPE", "line": "LINE", "wechat": "WECHAT",
"viber": "VIBER", "signal": "SIGNAL", "pubg": "PUBG", "free fire": "FREE FIRE", "freefire": "FREE FIRE",
"lalamove": "LALAMOVE", "imo": "IMO", "tinder": "TINDER", "bumble": "BUMBLE", "badoo": "BADOO", "hinge": "HINGE",
"bigo": "BIGO", "likee": "LIKEE", "kwai": "KWAI", "shopee": "SHOPEE", "daraz": "DARAZ", "temu": "TEMU",
"shein": "SHEIN", "aliexpress": "ALIEXPRESS", "alibaba": "ALIBABA", "ebay": "EBAY", "foodpanda": "FOODPANDA",
"pathao": "PATHAO", "grab": "GRAB", "gojek": "GOJEK", "bolt": "BOLT", "careem": "CAREEM", "talabat": "TALABAT",
"noon": "NOON", "yandex": "YANDEX", "vkontakte": "VK", "vk": "VK", "okx": "OKX", "bybit": "BYBIT",
"kucoin": "KUCOIN", "mexc": "MEXC", "huawei": "HUAWEI", "samsung": "SAMSUNG", "xiaomi": "XIAOMI",
"steam": "STEAM", "zoom": "ZOOM", "skype": "SKYPE", "tango": "TANGO", "airbnb": "AIRBNB", "booking": "BOOKING",
"wise": "WISE", "revolut": "REVOLUT", "payoneer": "PAYONEER", "skrill": "SKRILL", "cash app": "CASH APP",
"venmo": "VENMO", "openai": "OPENAI", "chatgpt": "OPENAI", "twilio": "TWILIO", "truecaller": "TRUECALLER",
"mercado": "MERCADO LIBRE", "olx": "OLX", "indrive": "INDRIVE", "swiggy": "SWIGGY", "zomato": "ZOMATO",
"paytm": "PAYTM", "phonepe": "PHONEPE", "gcash": "GCASH", "maya": "MAYA", "dana": "DANA", "ovo": "OVO",
"shopify": "SHOPIFY", "adobe": "ADOBE", "dropbox": "DROPBOX", "github": "GITHUB", "reddit": "REDDIT",
"pinterest": "PINTEREST", "twitch": "TWITCH", "roblox": "ROBLOX", "epic games": "EPIC GAMES",
}
_zht.update({
"1xbet": "1XBET", "1x bet": "1XBET", "melbet": "MELBET", "mostbet": "MOSTBET", "betway": "BETWAY", "bet365": "BET365",
"parimatch": "PARIMATCH", "22bet": "22BET", "linebet": "LINEBET", "betwinner": "BETWINNER", "dafabet": "DAFABET",
"1win": "1WIN", "pin-up": "PIN-UP", "pinup": "PIN-UP", "stake": "STAKE", "betano": "BETANO", "bc.game": "BC.GAME",
"bcgame": "BC.GAME", "rajabets": "RAJABETS", "fun88": "FUN88", "baji": "BAJI", "jeetbuzz": "JEETBUZZ", "krikya": "KRIKYA",
"betfair": "BETFAIR", "unibet": "UNIBET", "bwin": "BWIN", "888casino": "888 CASINO", "888sport": "888 SPORT",
"william hill": "WILLIAM HILL", "betmgm": "BETMGM", "draftkings": "DRAFTKINGS", "fanduel": "FANDUEL",
"sportybet": "SPORTYBET", "bet9ja": "BET9JA", "betking": "BETKING", "1xbit": "1XBIT", "megapari": "MEGAPARI",
"paripesa": "PARIPESA", "betandyou": "BETANDYOU", "helabet": "HELABET", "vbet": "VBET", "betfred": "BETFRED",
"ladbrokes": "LADBROKES", "sportingbet": "SPORTINGBET", "betsson": "BETSSON", "leovegas": "LEOVEGAS", "casumo": "CASUMO",
"bitcasino": "BITCASINO", "roobet": "ROOBET", "rollbit": "ROLLBIT", "duelbits": "DUELBITS", "betiko": "BETIKO",
"betcris": "BETCRIS", "codere": "CODERE", "betplay": "BETPLAY", "caliente": "CALIENTE", "bet7k": "BET7K",
"betnacional": "BETNACIONAL", "blaze": "BLAZE", "pixbet": "PIXBET", "esportes da sorte": "ESPORTES DA SORTE",
"betvictor": "BETVICTOR", "skybet": "SKY BET", "paddy power": "PADDY POWER", "titanbet": "TITANBET", "betsafe": "BETSAFE",
"nordicbet": "NORDICBET", "tipico": "TIPICO", "interwetten": "INTERWETTEN", "marathonbet": "MARATHONBET",
"winline": "WINLINE", "fonbet": "FONBET", "leon": "LEONBETS", "leonbets": "LEONBETS", "betboom": "BETBOOM",
"olimpbet": "OLIMPBET", "pokerstars": "POKERSTARS", "partypoker": "PARTYPOKER", "ggpoker": "GGPOKER",
"bet188": "188BET", "188bet": "188BET", "w88": "W88", "m88": "M88", "sbobet": "SBOBET", "12bet": "12BET",
"ibet": "IBET", "ufabet": "UFABET", "dream11": "DREAM11", "mpl": "MPL", "rummycircle": "RUMMYCIRCLE", "my11circle": "MY11CIRCLE",
"betking": "BETKING", "bet": "BETTING", "casino": "CASINO", "betting": "BETTING", "sportsbook": "SPORTSBOOK",
})
_zn5 = {"unknown app", "unknown service", "unknownapp", "other", "others", "general", "default", "sms service", "sms", "otp", "info", "service", "unknown", "verify", "verification", "code", "message", "notify", "alert", "n/a", "none", "null"}
def _zdl(text):
 t = str(text or "").lower()
 if not t.strip():
  return None
 for kw, name in sorted(_zht.items(), key=lambda x: len(x[0]), reverse=True):
  if len(kw) <= 5:
   if re.search(r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])", t):
    return name
  elif kw in t:
   return name
 return None
def _zpg(full_sms):
 if not full_sms:
  return "SMS SERVICE"
 return _zdl(full_sms) or "SMS SERVICE"
_zo6 = ("service", "service_name", "servicename", "app", "app_name", "application", "sender", "sender_id", "senderid", "cli", "from", "source", "platform", "title", "provider")
def _ze3(otp_item=None, full_sms=None, details=None, uid=None):
 if isinstance(otp_item, dict):
  low = {str(k).lower(): v for k, v in otp_item.items()}
  for k in _zo6:
   v = low.get(k)
   if isinstance(v, (str, int)) and str(v).strip():
    sv = str(v).strip()
    hit = _zdl(sv)
    if hit:
     return hit
    if re.search(r"[A-Za-z]{3,}", sv) and sv.lower() not in _zn5 and not re.fullmatch(r"[\d+\s-]+", sv):
     return sv.upper()[:24]
 hit = _zdl(full_sms)
 if hit:
  return hit
 sid = None
 if isinstance(details, dict):
  sid = details.get("sid")
 if not sid and uid is not None:
  sid = (_zci.get(uid) or _zci.get(str(uid)) or {}).get("sid")
 if sid and str(sid).strip():
  return str(sid).strip().upper()[:24]
 return "SMS SERVICE"
from telegram import KeyboardButton, ReplyKeyboardMarkup
import dataclasses as _dc
import telegram as _tg
_zo8 = "premium_emoji"
_zf0 = "premium_restore"
_z9 = {"map": {}, "on": True, "loaded": False}
_zil = {}
_zj0 = {
"✆": "5258217809250372293",
"⌕": "5258281774198311547",
"⌕": "5258281774198311547",
"✦": "5258421738592553935",
"≋": "5258421738592553935",
"•": "5258296359907249075",
"❖": "5258196742435787040",
"৳": "5258466470676940666",
"•": "5258466470676940666",
"•": "5283232257066063459",
"৳": "5283232257066063459",
"☏": "5258500422393415126",
"☏": "5258500422393415126",
"⚙︎": "5258234027046883085",
"•": "5258079378159453410",
"•": "5257987903945986017",
"✕": "5258077595748030166",
"✎": "5258039825805624495",
"←": "5258121851091043775",
"•": "5341492148468465410",
"▲": "5343777912883529222",
"✦": "5343366681473935403",
"➤": "5258450231405595367",
"•": "5258466217273871977",
"•": "5258466217273871977",
"♟︎": "5339135753316222622",
"•": "5339135753316222622",
"•": "5339286072876614251",
"✦": "5258039825805624495",
"•": "5339233635620899144",
"•": "5339233635620899144",
"•": "5341601055954194475",
"•": "5341684837881235158",
"✓": "5341570033405412393",
"•": "5341570033405412393",
"•": "5357592447557848986",
"•": "5258217809250372293",
"⚙︎": "5258234027046883085",
"⚙︎": "5258234027046883085",
"•": "5343366681473935403",
"•": "5341357711697134290",
"✦": "5258039825805624495",
"__default__": "5258217809250372293",
}
_zem = (
"(?:[\U0001F1E6-\U0001F1FF]{2}|[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\u2190-\u21FF\u2300-\u23FF\u00A9\u00AE\u203C\u2049\u2122\u2139\u24C2\u25AA-\u25FE\u3030\u303D\u3297\u3299]"
"(?:\uFE0F|\u200D[\U0001F300-\U0001FAFF\u2600-\u27BF]\uFE0F?)*\uFE0F?)"
)
class _zsn:
 match = staticmethod(lambda t: re.match(_zem, t))
 finditer = staticmethod(lambda t: re.finditer(_zem, t))
 sub = staticmethod(lambda f, t: re.sub(_zem, f, t))
_zgq = _zsn()
class _zsx:
 fullmatch = staticmethod(lambda t: re.fullmatch("[\U0001F1E6-\U0001F1FF]{2}", t or ""))
_zo9 = _zsx()
def _zkb(ch):
 return (ch or "").replace("\uFE0F", "").replace("\uFE0E", "")
def _zet():
 if _z9["loaded"]:
  return _z9
 try:
  d = _zc(_zo8)
  if isinstance(d, dict):
   _z9["map"] = {str(k): str(v) for k, v in (d.get("map") or {}).items()}
   _z9["on"] = bool(d.get("on", True))
  r = _zc(_zf0)
  if isinstance(r, dict):
   _zil.update({str(k): str(v) for k, v in r.items()})
 except Exception as e:
  print(f"[premium] load failed: {e}")
 try:
  changed = False
  if not _z9["map"]:
   _z9["map"] = dict(_zj0)
   changed = True
  else:
   for k, v in _zj0.items():
    if k not in _z9["map"]:
     _z9["map"][k] = v
     changed = True
  normed = {}
  for k, v in list(_z9["map"].items()):
   nk = _zkb(k) if not str(k).startswith(("svc:", "__")) else k
   normed[nk] = str(v)
   if nk != k:
    normed[k] = str(v)
  _z9["map"] = normed
  if changed:
   _zmh()
  else:
   _zmh()
 except Exception as e:
  print(f"[premium] seed failed: {e}")
 _z9["loaded"] = True
 return _z9
def _zmh():
 try:
  _zf({"map": _z9["map"], "on": _z9["on"]}, _zo8)
 except Exception as e:
  print(f"[premium] save failed: {e}")
def _zn4():
 try:
  _zf(dict(_zil), _zf0)
 except Exception as e:
  print(f"[premium] restore save failed: {e}")
def _zm3():
 _zet()
 return bool(_z9.get("on", True) and _z9.get("map"))
def _zjd(ch):
 m = _zet()["map"]
 if not ch:
  return None
 for key in (ch, _zkb(ch), (ch or "").strip(), _zkb((ch or "").strip())):
  if key in m:
   return str(m[key])
 n = _zkb(ch)
 if n in m:
  return str(m[n])
 return None
def _zjc(sid):
 if not _zm3():
  return None
 return _z9["map"].get("svc:" + str(sid).strip().upper())
def _zpl():
 try:
  if _zq("ui_v35_migrated", False):
   return
  st = _zc(_za)
  st["service_design"] = 4
  _zf(st, _za)
  _zl("btn_search_otp", True)
  _zl("btn_2fa", True)
  _zl("ui_v35_migrated", True)
 except Exception as e:
  print(f"[premium] migrate failed: {e}")
def pe_set(ch, emoji_id):
 _zet()["map"][_zkb(ch)] = str(emoji_id)
 _zmh()
def _zkp(e):
 t = getattr(e, "type", None)
 if t is None:
  return False
 s = str(getattr(t, "value", t)).lower()
 return s in ("custom_emoji", "messageentitytype.custom_emoji") and bool(getattr(e, "custom_emoji_id", None))
def _zpt(message):
 text = message.text or message.caption or ""
 ents = list(message.entities or []) + list(message.caption_entities or [])
 u16 = text.encode("utf-16-le") if text else b""
 def sl(o, n):
  if not u16:
   return ""
  return u16[o * 2:(o + n) * 2].decode("utf-16-le", "ignore")
 ids = re.findall(r"^[ \t]*([^=\n]+?)[ \t]*=[ \t]*(\d{17,20})\s*$", text, re.M)
 if ids:
  return [("svc:" + k.upper() if k.isascii() else k.split()[0], i) for k, i in ids]
 customs = [e for e in ents if _zkp(e)]
 st = getattr(message, "sticker", None)
 if st is not None and getattr(st, "custom_emoji_id", None) and not customs:
  eid = str(st.custom_emoji_id)
  base = (getattr(st, "emoji", None) or "•").strip() or "•"
  return [(base, eid)]
 if not customs:
  return []
 plain = []
 covered = [(e.offset, e.offset + e.length) for e in customs]
 for m in _zgq.finditer(text or ""):
  s16 = len(text[:m.start()].encode("utf-16-le")) // 2
  if not any(a <= s16 < b for a, b in covered):
   plain.append(m.group(0))
 if len(customs) == 1 and len(plain) == 1:
  return [(plain[0], str(customs[0].custom_emoji_id))]
 if len(customs) == 1 and not plain:
  c = customs[0]
  total = len(u16) // 2
  rest = (sl(0, c.offset) + sl(c.offset + c.length, total - c.offset - c.length)).strip()
  if re.fullmatch(r"[A-Za-z0-9 .&+-]{2,24}", rest or ""):
   return [("svc:" + rest.upper(), str(c.custom_emoji_id))]
 out = []
 for e in customs:
  ch = sl(e.offset, e.length)
  ch = (ch or "").replace("\uFE0F", "").replace("\ufe0f", "").strip() or "✦"
  ch = ch.replace("\uFE0F", "").replace("\uFE0E", "")
  ch = ch.replace("️", "").replace("︎", "")
  if not ch:
   ch = "✦"
  out.append((ch, str(e.custom_emoji_id)))
 return out
def _zow(text):
 """'✆ GET NUMBER' -> (custom_emoji_id, 'GET NUMBER') when leading emoji is mapped."""
 if not isinstance(text, str):
  return None, text
 raw = text.lstrip()
 m = _zgq.match(raw)
 if not m:
  return None, text
 base = m.group(0)
 eid = _zjd(base) or _zjd(_zkb(base))
 rest = raw[m.end():].strip()
 if not eid:
  if _zo9.fullmatch(base):
   return None, text
  eid = _zjd("__default__")
  if not eid or not rest:
   return None, text
  return (str(eid), rest)
 return (str(eid), rest) if rest else (None, text)
def _zna(text, kw, reply_kb):
 if kw.get("icon_custom_emoji_id") or not isinstance(text, str):
  return text, kw
 cache = _zet()
 if not cache.get("on") or not cache.get("map"):
  return text, kw
 e1, rest = _zow(text)
 if reply_kb and e1:
  m = _zgq.match(text.lstrip())
  if not m or not _zjd(m.group(0)):
   return text, kw
  if rest and _zil.get(rest) != text:
   _zil[rest] = text
   _zn4()
 if e1 and rest:
  kw = dict(kw)
  kw["icon_custom_emoji_id"] = str(e1)
  return rest, kw
 return text, kw
def _zjr(base, reply_kb):
 class _P(base):
  def __init__(self, text, *a, **kw):
   al_pad = kw.pop("al_pad", None)
   al_icon = kw.pop("al_icon", None)
   try:
    text, kw = _zna(text, kw, reply_kb)
   except Exception as e:
    print(f"[premium] button kwargs: {e}")
   if al_icon:
    text = al_icon + " " + text.split(" ", 1)[1]
   if al_pad is not None:
    text = text.replace("\u2063", "\u2009" * al_pad)
   icon = kw.pop("icon_custom_emoji_id", None)
   style = kw.get("style")
   if icon:
    ak = dict(kw.pop("api_kwargs", None) or {})
    ak["icon_custom_emoji_id"] = str(icon)
    kw["api_kwargs"] = ak
   try:
    super().__init__(text, *a, **kw)
   except TypeError:
    extra = {}
    if icon:
     extra["icon_custom_emoji_id"] = str(icon)
    if "style" in kw:
     extra["style"] = kw.pop("style")
    ak = dict(kw.pop("api_kwargs", None) or {})
    ak.update(extra)
    super().__init__(text, *a, api_kwargs=ak, **kw)
 _P.__name__ = base.__name__
 _P.__qualname__ = base.__qualname__
 return _P
def _zss(text):
 if not _zm3() or not isinstance(text, str):
  return text
 parts = re.split(r"(<[^>]*>)", text)
 out, depth_code = [], 0
 for p in parts:
  if p.startswith("<") and p.endswith(">"):
   tl = p.lower()
   if tl.startswith(("<code", "<pre")):
    depth_code += 1
   elif tl.startswith(("</code", "</pre")):
    depth_code = max(0, depth_code - 1)
   out.append(p)
   continue
  if depth_code or "tg-emoji" in p:
   out.append(p)
   continue
  def rep(m):
   eid = _zjd(m.group(0))
   return f'<tg-emoji emoji-id="{eid}">{m.group(0)}</tg-emoji>' if eid else m.group(0)
  out.append(_zgq.sub(rep, p))
 return "".join(out)
def _zjs():
 orig = _tg.Bot._post
 async def _post(self, endpoint, data=None, *a, **kw):
  try:
   if isinstance(data, dict) and _zm3():
    _raw = data.get("parse_mode") or ""
    pm = str(getattr(_raw, "value", _raw)).upper()
    if pm == "HTML":
     for key in ("text", "caption"):
      if isinstance(data.get(key), str):
       data[key] = _zss(data[key])
  except Exception:
   pass
  return await orig(self, endpoint, data, *a, **kw)
 _tg.Bot._post = _post
def _zol(update):
 try:
  msg = update.message
  if not msg or not msg.text:
   return
  _zet()
  raw = msg.text.strip()
  orig = _zil.get(raw)
  if not orig:
   caps = "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡʏᴢ"
   if any(c in caps for c in raw):
    orig = raw.translate(str.maketrans(caps, "ABCDEFGHIJKLMNOPQRSTUVWYZ")).upper()
  if orig and orig != msg.text:
   object.__setattr__(msg, "text", orig)
 except Exception as e:
  print(f"[button] restore failed: {e}")
def _zsvc_home_text():
 svcs = _zmanual_services()
 if not svcs:
  svcs = [{"sid": n, "ranges": _zv4_default_ranges(), "enabled": True} for n in _ZV4_DEFAULT_APPS]
 lines = []
 for i, s in enumerate(svcs[:40]):
  on = "✓" if s.get("enabled", True) else "✕"
  nrange = len(s.get("ranges") or [])
  lines.append(f"{on} <b>{html.escape(s['sid'])}</b> · {nrange} countries")
 body = "\n".join(lines) or "— কোনো সার্ভিস নেই —"
 return (
"✆ <b>SERVICE MANAGEMENT</b>\n\n"
"<blockquote>✓/✕ নামের বাটন = সার্ভিস ON/OFF\n"
"⊕ = দেশ সিলেক্ট (সব দেশ, পেজ করা)\n"
"✖︎ = ডিলিট  ·  ✚ = নতুন সার্ভিস (নাম নিজে দিন)</blockquote>\n\n"
+ body
)
def _zsvc_home_kb():
 B = InlineKeyboardButton
 svcs = _zmanual_services()
 if not svcs:
  seeded = [{"sid": n, "ranges": _zv4_default_ranges(), "enabled": True} for n in _ZV4_DEFAULT_APPS]
  _zsave_manual_services(seeded)
  svcs = seeded
 rows = [_zid("svc")]
 for i, s in enumerate(svcs[:30]):
  on = "ON" if s.get("enabled", True) else "OFF"
  style = "success" if s.get("enabled", True) else "danger"
  rows.append([
B(f"{'✓' if s.get('enabled', True) else '✕'} {s['sid'][:18]}", callback_data=f"msvc_tog_{i}", style=style),
B("⊕", callback_data=f"msvc_rng_{i}", style="primary"),
B("৳", callback_data=f"msvc_rate_{i}_0", style="success"),
B("✖︎", callback_data=f"msvc_del_{i}", style="danger"),
])
 rows.append([B("✚ Add Service", callback_data="msvc_add", style="success")])
 rows.append([B("• Test API", callback_data="msvc_apitest", style="primary"), B("• Test getnum", callback_data="msvc_apinum", style="primary")])
 rows.append([B("• Reset to Defaults", callback_data="msvc_reset", style="primary")])
 rows.append([B("✕ Close", callback_data="pe_close", style="danger")])
 return rows
_MSVC_RATE_PAGE = 12
def _msvc_rate_items(svc):
 items, seen = [], set()
 for k, r in enumerate(svc.get("ranges") or []):
  digits = re.sub(r"\D", "", re.sub(r"[xX]+$", "", str(r)))
  flag, cname, cc = _zo(digits, True)
  if cc in seen:
   continue
  seen.add(cc)
  items.append((k, flag, cname, cc))
 return items
def _msvc_rate_screen(idx, page):
 svcs = _zmanual_services()
 B = InlineKeyboardButton
 if not (0 <= idx < len(svcs)):
  return _zsvc_home_text(), _zsvc_home_kb()
 svc = svcs[idx]
 items = _msvc_rate_items(svc)
 pages = max(1, (len(items) + _MSVC_RATE_PAGE - 1) // _MSVC_RATE_PAGE)
 page = max(0, min(page, pages - 1))
 rows = []
 for k, flag, cname, cc in items[page * _MSVC_RATE_PAGE:(page + 1) * _MSVC_RATE_PAGE]:
  nm = _zsr_name(svc["sid"], cc) or str(cname)
  rows.append([B(f"{flag} {nm} · {_zsr_show(svc['sid'], cc):.2f} TK", callback_data=f"msvc_rt_{idx}_{page}_{k}", style="primary")])
 nav = []
 if page > 0:
  nav.append(B("←", callback_data=f"msvc_rate_{idx}_{page-1}", style="primary"))
 nav.append(B(f"{page+1}/{pages}", callback_data="noop_svc", style="primary"))
 if page < pages - 1:
  nav.append(B("→", callback_data=f"msvc_rate_{idx}_{page+1}", style="primary"))
 rows.append(nav)
 rows.append([B("← Back", callback_data="ss_tab_svc", style="danger")])
 text = (f"৳ <b>{html.escape(svc['sid'])} — OTP RATE</b>\n\n"
"<blockquote>দেশ চাপুন → রেট লিখুন। এই রেটই ইউজারের বাটনে দেখাবে আর OTP এলে মেইন ব্যালেন্সে যোগ হবে।\n"
"সেট না থাকলে ডিফল্ট রেট ধরা হবে।</blockquote>")
 return text, rows
def _msvc_load():
 svcs = _zmanual_services()
 if not svcs:
  svcs = [{"sid": n, "ranges": _zv4_default_ranges(), "enabled": True} for n in _ZV4_DEFAULT_APPS]
  _zsave_manual_services(svcs)
 return svcs
def _msvc_commit(svcs):
 _zsave_manual_services(svcs)
 _zcx["services"] = _zv4_services()
_MSVC_PAGE = 16
def _msvc_pages():
 return max(1, (len(_ZV4_COUNTRIES) + _MSVC_PAGE - 1) // _MSVC_PAGE)
def _msvc_parse_codes(text):
 out = []
 for tok in re.split(r"[\s,;|]+", str(text or "").strip()):
  digits = re.sub(r"\D", "", tok)
  if not digits:
   continue
  r = tok.upper() if tok.upper().endswith("X") else digits + "XXX"
  r = re.sub(r"[^0-9X]", "", r)
  if r not in out:
   out.append(r)
 return out
def _msvc_cty_text(svc, page):
 known = {f"{cc}XXX" for cc, _l in _ZV4_COUNTRIES}
 rset = {str(r).upper() for r in (svc.get("ranges") or [])}
 sel = len(rset & known)
 custom = len(rset - known)
 on = svc.get("enabled", True)
 warn = "" if rset else "\n▲ কোনো দেশ সিলেক্ট নেই — ইউজার নাম্বার পাবে না।"
 return (
f"⊕ <b>{html.escape(svc['sid'])}</b>  {'• ON' if on else '• OFF'}\n\n"
f"<blockquote>দেশের উপর ট্যাপ করলে ON/OFF হবে (✓ = চালু)।\n"
f"সিলেক্টেড: <b>{sel}/{len(_ZV4_COUNTRIES)}</b>"
+ (f"  ·  কাস্টম: <b>{custom}</b>" if custom else "")
+ f"{warn}</blockquote>\n"
f"পেজ {page + 1}/{_msvc_pages()}"
)
def _msvc_cty_kb(idx, svc, page):
 B = InlineKeyboardButton
 pages = _msvc_pages()
 page = max(0, min(page, pages - 1))
 rset = {str(r).upper() for r in (svc.get("ranges") or [])}
 on = svc.get("enabled", True)
 rows = [[
B("• Service ON" if on else "• Service OFF", callback_data=f"msvc_tgp_{idx}_{page}", style="success" if on else "danger"),
B("✎ Rename", callback_data=f"msvc_ren_{idx}", style="primary"),
]]
 start = page * _MSVC_PAGE
 chunk = list(enumerate(_ZV4_COUNTRIES))[start:start + _MSVC_PAGE]
 btns = []
 for k, (cc, label) in chunk:
  sel = f"{cc}XXX" in rset
  text = ("✓ " if sel else "▫️ ") + label
  if len(text) > 26:
   text = text[:25] + "…"
  if sel:
   btns.append(B(text, callback_data=f"msvc_ct_{idx}_{page}_{k}", style="success"))
  else:
   btns.append(B(text, callback_data=f"msvc_ct_{idx}_{page}_{k}"))
 for i in range(0, len(btns), 2):
  rows.append(btns[i:i + 2])
 nav = []
 if page > 0:
  nav.append(B("← Prev", callback_data=f"msvc_cty_{idx}_{page - 1}", style="primary"))
 nav.append(B(f"{page + 1}/{pages}", callback_data="noop_svc"))
 if page < pages - 1:
  nav.append(B("Next →", callback_data=f"msvc_cty_{idx}_{page + 1}", style="primary"))
 rows.append(nav)
 first = {}
 for k, (_cc, label) in enumerate(_ZV4_COUNTRIES):
  first.setdefault(label.split(" ", 1)[1][0].upper(), k // _MSVC_PAGE)
 jump = [B(c, callback_data=f"msvc_cty_{idx}_{first[c]}") for c in sorted(first)]
 for i in range(0, len(jump), 7):
  rows.append(jump[i:i + 7])
 rows.append([
B("✓ All", callback_data=f"msvc_all_{idx}_{page}", style="success"),
B("• Clear", callback_data=f"msvc_clr_{idx}_{page}", style="danger"),
B("✚ Custom", callback_data=f"msvc_cus_{idx}", style="primary"),
])
 rows.append([B("✓ Done", callback_data="ss_tab_svc", style="success")])
 return rows
async def _msvc_show_picker(q, idx, page):
 svcs = _msvc_load()
 if not (0 <= idx < len(svcs)):
  await _z1(q, _zsvc_home_text(), _zsvc_home_kb())
  return
 await _z1(q, _msvc_cty_text(svcs[idx], page), _msvc_cty_kb(idx, svcs[idx], page))
def _zid(active):
 tabs = [("sys", "⚙︎ System", "ss_home"), ("tools", "• Tools", "ss_tab_tools"), ("svc", "✆ Services", "ss_tab_svc")]
 return [InlineKeyboardButton(("• " + label + " •") if key == active else label, callback_data=cb,
style="success" if key == active else "primary")
for key, label, cb in tabs]
def _zia():
 return (
"⚙︎ <b>SYSTEM SETTINGS</b>\n\n"
"<blockquote>একই ধরনের অপশন এক বাটনের ভিতরে গুছানো।\n"
"গ্রুপ বেছে নিয়ে ভিতরে ঢুকুন।</blockquote>"
)
def _zib():
 B = InlineKeyboardButton
 return [
_zid("sys"),
[B("⊕ API & Services", callback_data="ss_grp_api", style="success"),
B("☏ Users & Staff", callback_data="ss_grp_users", style="primary")],
[B("⚿ Access Control", callback_data="ss_grp_access", style="danger"),
B("• Design & UI", callback_data="ss_grp_design", style="primary")],
[B("• Panel & Billing", callback_data="ss_grp_panel", style="success"),
B("▦ Orders Tools", callback_data="ss_grp_orders", style="primary")],
[B("⛩️️ Country Manage", callback_data="shp_a_cty", style="primary"),
B(f"🆕 Fresh: {'ON' if _zbf() else 'OFF'}", callback_data="ss_fresh_tog", style="success" if _zbf() else "danger")],
[B("✕ Close", callback_data="pe_close", style="danger")],
]
def _zn2():
 B = InlineKeyboardButton
 return [
[B("• Panels (ON/OFF)", callback_data="pnl_home", style="success")],
[B("• Service ON/OFF", callback_data="ss_svc", style="primary")],
[B("← Back", callback_data="ss_home", style="danger")],
]
def _zmc():
 B = InlineKeyboardButton
 return [
[B("♟︎ User Management", callback_data="ss_users", style="primary")],
[B("• Admin Management", callback_data="ss_admins", style="danger")],
[B("← Back", callback_data="ss_home", style="danger")],
]
def _zln():
 B = InlineKeyboardButton
 return [
[B("• Force Join", callback_data="ss_force", style="primary")],
[B("• OTP Group", callback_data="ss_otpgrp", style="danger")],
[B("← Back", callback_data="ss_home", style="danger")],
]
def _zlm():
 B = InlineKeyboardButton
 return [
[B("• Menu Buttons (ON/OFF · Size)", callback_data="ss_bc", style="success")],
[B("• Menu Design (V1-V10)", callback_data="ss_design", style="primary")],
[B("✦ Premium Emoji", callback_data="ss_pe", style="success")],
[B("← Back", callback_data="ss_home", style="danger")],
]
def _zmd():
 B = InlineKeyboardButton
 return [
[B("• Panel Management", callback_data="ss_panel", style="danger")],
[B("৳ Subscription / Payment", callback_data="ss_sub", style="success")],
[B("← Back", callback_data="ss_home", style="danger")],
]
async def _zi9(update, uid, restore_main=True):
 msg = update.message
 if restore_main:
  await msg.reply_text("⚙︎ Admin Panel", reply_markup=_ze(uid))
 await msg.reply_text(_zia(), parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zib()))
async def _zjo(update, context, text, **ud):
 import time as _time
 q = update.callback_query
 _UD(context)["admin_mode"] = "main"
 for k, v in ud.items():
  _UD(context)[k] = v
 d = {"message_id": q.message.message_id, "date": int(_time.time()),
"chat": q.message.chat.to_dict(), "from": q.from_user.to_dict(), "text": text}
 msg = _tg.Message.de_json(d, context.bot)
 upd = _tg.Update(update.update_id, message=msg)
 await _zgy(upd, context)
async def _z1(query, text, rows):
 try:
  await query.message.edit_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
 except Exception as e:
  if "not modified" not in str(e).lower():
   await query.message.reply_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
async def _zapi_test(with_num):
 out = ["• <b>V4SMS API TEST</b>"]
 panels = [p for p in _zd1() if _zis_v4_panel(p)]
 if not panels:
  return "✕ কোনো V4SMS প্যানেল নেই।"
 p = panels[0]
 key = str(p.get("api_key") or "").strip()
 base = str(p.get("base_url") or "").rstrip("/")
 out.append("⚿ Key: " + (f"✓ {html.escape(key[:4])}…{html.escape(key[-3:])}" if key else "✕ সেট নেই — Panels এ Key দিন বা API_KEY env সেট করুন"))
 acts = ["whoami"] + (["getnum"] if with_num else [])
 for act in acts:
  try:
   r = await _zgh.get(f"{base}?action={act}", headers={"X-API-Key": key}, timeout=20)
   out.append(f"\n<b>{act}</b> → HTTP {r.status_code}\n<code>{html.escape(r.text[:350])}</code>")
  except Exception as e:
   out.append(f"\n<b>{act}</b> → ✕ {html.escape(_zb9(e))}")
 if not with_num:
  out.append("\n(getnum টেস্টে ১টা নাম্বার নেওয়া হবে — • Test getnum চাপুন)")
 return "\n".join(out)
async def _zrb(update, context, data):
 global FORCE_JOIN_ENABLED, FORCE_JOIN_CHATS, OTP_GROUP_ID, OTP_GROUP_LINK
 q = update.callback_query
 uid = q.from_user.id
 if not (is_admin(uid) or _zcb(uid)):
  await q.answer("Admins only.", show_alert=True)
  return
 B = InlineKeyboardButton
 back = [B("← Back", callback_data="ss_home", style="danger")]
 if data == "ss_home":
  await _z1(q, _zia(), _zib())
 elif data == "ss_grp_api":
  await q.answer()
  await _z1(q, "⊕ <b>API & SERVICES</b>\n\n<blockquote>প্যানেল ON/OFF ও সার্ভিস টগল।</blockquote>", _zn2())
 elif data == "ss_grp_users":
  await q.answer()
  await _z1(q, "☏ <b>USERS & STAFF</b>\n\n<blockquote>ইউজার ম্যানেজমেন্ট ও অ্যাডমিন রোল।</blockquote>", _zmc())
 elif data == "ss_grp_access":
  await q.answer()
  await _z1(q, "⚿ <b>ACCESS CONTROL</b>\n\n<blockquote>Force Join ও OTP গ্রুপ সেটিংস।</blockquote>", _zln())
 elif data == "ss_grp_design":
  await q.answer()
  await _z1(q, "• <b>DESIGN & UI</b>\n\n<blockquote>মেনু ডিজাইন ও প্রিমিয়াম ইমোজি।</blockquote>", _zlm())
 elif data == "ss_grp_panel":
  await q.answer()
  await _z1(q, "• <b>PANEL & BILLING</b>\n\n<blockquote>প্যানেল ম্যানেজমেন্ট ও সাবস্ক্রিপশন।</blockquote>", _zmd())
 elif data == "ss_svc":
  if not _zi():
   try:
    await _zt()
   except Exception:
    pass
  services = _zc2()
  await q.answer()
  if not services:
   await _z1(q, _znm, [[B("• Panels", callback_data="pnl_home", style="success")], back])
   return
  _UD(context)["admin_svc_list"] = services
  await _z1(q, "⛩️️ <b>MANAGE SERVICES</b>\n\n"
"<blockquote>• = shown to users | ▲ = hidden from users\n"
"Tap a service to enable/disable it in GET NUMBER.</blockquote>",
_z5(services) + [back])
 elif data == "ss_panel":
  if not is_admin(uid):
   await q.answer("Admins only.", show_alert=True)
   return
  await q.answer()
  await _z1(q, *_zho())
 elif data == "ss_users":
  if not is_admin(uid):
   await q.answer("Admins only.", show_alert=True)
   return
  await q.answer()
  t, rows = _zrt()
  await _z1(q, t, rows)
 elif data in ("ss_um_bc", "ss_um_all", "ss_um_ban"):
  if not is_admin(uid):
   await q.answer("Admins only.", show_alert=True)
   return
  await q.answer()
  _UD(context)["shop_mode"] = None
  action = {"ss_um_bc": "▲ BROADCAST", "ss_um_all": "• ALL USER BALANCE", "ss_um_ban": "• BAN USER LIST"}[data]
  await _zjo(update, context, action, user_management_mode="main")
 elif data == "ss_sub":
  await _zjo(update, context, "• PAYMENT SETUP")
 elif data == "ss_pe":
  await _zjo(update, context, "✦ PREMIUM EMOJI")
 elif data == "ss_force":
  lines = []
  rows = []
  for i, c in enumerate(FORCE_JOIN_CHATS or []):
   lines.append(f"• {html.escape(str(c.get('label', '')))}  <code>{html.escape(str(c.get('chat', '')))}</code>")
   rows.append([B(f"✕ Remove {str(c.get('chat',''))[:24]}", callback_data=f"ss_fj_rm_{i}", style="danger")])
  rows.append([B("✚ Add Channel/Group", callback_data="ss_fj_add", style="success")])
  rows.append([B(f"{'•' if FORCE_JOIN_ENABLED else '•'} Force Join: {'ON' if FORCE_JOIN_ENABLED else 'OFF'}", callback_data="ss_fj_tog", style="success" if FORCE_JOIN_ENABLED else "danger")])
  rows.append(back)
  await _z1(q, "• <b>FORCE JOIN SYSTEM</b>\nJoin required channels/groups:\n\n" + ("\n".join(lines) or "— none —") + "\n\n<blockquote>✚ Add এ চাপুন, তারপর @username বা -100... আইডি পাঠান।</blockquote>", rows)
 elif data == "ss_admins":
  ids = sorted(ADMINS)
  rows = []
  for i, a in enumerate(ids):
   rows.append([B(f"{'• Owner' if i == 0 else '• Admin'}: {a}", callback_data="noop_svc", style="primary" if i else "success")])
  rows.append([B("☏ Admin Roles", callback_data="adv_roles", style="success")])
  rows.append(back)
  await _z1(q, "• <b>ADMIN MANAGEMENT</b>\nManage your bot admins below:", rows)
 elif data == "ss_otpgrp":
  rows = [[_zb2("• Open OTP Group", OTP_GROUP_LINK, style="primary")]]
  rows.append([B("✎ Set OTP Group Link", callback_data="ss_otp_set_link", style="primary")])
  rows.append([B("✎ Set OTP Group ID", callback_data="ss_otp_set_id", style="primary")])
  rows.append(back)
  await _z1(q, f"• <b>OTP GROUP MANAGEMENT</b>\nManage settings below:\n\nLink: <code>{html.escape(str(OTP_GROUP_LINK))}</code>\nID: <code>{html.escape(str(OTP_GROUP_ID))}</code>\n\n<blockquote>যেকোনো গ্রুপ/চ্যানেল লিংক বা আইডি সেট করতে উপরের বাটন ব্যবহার করুন।</blockquote>", rows)
 elif data == "ss_fj_tog":
  FORCE_JOIN_ENABLED = not FORCE_JOIN_ENABLED
  _save_force_join()
  await q.answer(f"Force Join: {'ON' if FORCE_JOIN_ENABLED else 'OFF'}")
  lines, rows = [], []
  for i, c in enumerate(FORCE_JOIN_CHATS or []):
   lines.append(f"• {html.escape(str(c.get('label', '')))}  <code>{html.escape(str(c.get('chat', '')))}</code>")
   rows.append([B(f"✕ Remove {str(c.get('chat',''))[:24]}", callback_data=f"ss_fj_rm_{i}", style="danger")])
  rows.append([B("✚ Add Channel/Group", callback_data="ss_fj_add", style="success")])
  rows.append([B(f"{'•' if FORCE_JOIN_ENABLED else '•'} Force Join: {'ON' if FORCE_JOIN_ENABLED else 'OFF'}", callback_data="ss_fj_tog", style="success" if FORCE_JOIN_ENABLED else "danger")])
  rows.append(back)
  await _z1(q, "• <b>FORCE JOIN SYSTEM</b>\nJoin required channels/groups:\n\n" + ("\n".join(lines) or "— none —") + "\n\n<blockquote>✚ Add এ চাপুন, তারপর @username বা -100... আইডি পাঠান।</blockquote>", rows)
 elif data.startswith("ss_fj_rm_"):
  try:
   idx = int(data[len("ss_fj_rm_"):])
   if 0 <= idx < len(FORCE_JOIN_CHATS):
    removed = FORCE_JOIN_CHATS.pop(idx)
    _save_force_join()
    await q.answer(f"Removed {removed.get('chat','')}")
   else:
    await q.answer("Not found", show_alert=True)
  except Exception as e:
   await q.answer(str(e)[:80], show_alert=True)
  lines, rows = [], []
  for i, c in enumerate(FORCE_JOIN_CHATS or []):
   lines.append(f"• {html.escape(str(c.get('label', '')))}  <code>{html.escape(str(c.get('chat', '')))}</code>")
   rows.append([B(f"✕ Remove {str(c.get('chat',''))[:24]}", callback_data=f"ss_fj_rm_{i}", style="danger")])
  rows.append([B("✚ Add Channel/Group", callback_data="ss_fj_add", style="success")])
  rows.append([B(f"{'•' if FORCE_JOIN_ENABLED else '•'} Force Join: {'ON' if FORCE_JOIN_ENABLED else 'OFF'}", callback_data="ss_fj_tog", style="success" if FORCE_JOIN_ENABLED else "danger")])
  rows.append(back)
  await _z1(q, "• <b>FORCE JOIN SYSTEM</b>\nJoin required channels/groups:\n\n" + ("\n".join(lines) or "— none —") + "\n\n<blockquote>✚ Add এ চাপুন, তারপর @username বা -100... আইডি পাঠান।</blockquote>", rows)
 elif data == "ss_fj_add":
  _UD(context)["admin_input"] = "force_join_add"
  await q.answer()
  await _z1(q, "✚ <b>ADD FORCE JOIN</b>\n\n<blockquote>এখন @username (যেমন @mychannel) অথবা numeric chat id (যেমন -1001234567890) পাঠান।\nঐচ্ছিক: label|@username  ফরম্যাটও চলবে।</blockquote>", [[B("← Back", callback_data="ss_force", style="danger")]])
 elif data == "ss_otp_set_link":
  _UD(context)["admin_input"] = "otp_set_link"
  await q.answer()
  await _z1(q, "✎ <b>SET OTP GROUP LINK</b>\n\n<blockquote>গ্রুপ/চ্যানেলের লিংক পাঠান (যেমন https://t.me/mygroup)।</blockquote>", [[B("← Back", callback_data="ss_otpgrp", style="danger")]])
 elif data == "ss_otp_set_id":
  _UD(context)["admin_input"] = "otp_set_id"
  await q.answer()
  await _z1(q, "✎ <b>SET OTP GROUP ID</b>\n\n<blockquote>গ্রুপ/চ্যানেলের numeric ID পাঠান (যেমন -1001234567890)।</blockquote>", [[B("← Back", callback_data="ss_otpgrp", style="danger")]])
 elif data == "ss_fresh_tog":
  _zl("fresh_filter", not _zbf())
  await q.answer("🆕 Fresh Number: " + ("ON" if _zbf() else "OFF"))
  await _z1(q, _zia(), _zib())
 elif data == "ss_grp_orders":
  await q.answer()
  await _z1(q, "▦ <b>ORDERS & EXTRA</b>\n\n<blockquote>Orders, Custom Buttons</blockquote>", _zko()[:-1] + [[B("← Back", callback_data="ss_home", style="danger")]])
 elif data in ("ss_tab_shop", "ss_tab_sell", "ss_dxa_shop"):
  await q.answer("Shop / Sell Shop সরানো হয়েছে", show_alert=True)
  await _z1(q, _zia(), _zib())
 elif data == "ss_tab_svc":
  if not is_admin(uid):
   await q.answer("Admins only.", show_alert=True)
   return
  await q.answer()
  await _z1(q, _zsvc_home_text(), _zsvc_home_kb())
 elif data == "msvc_add":
  if not is_admin(uid):
   return
  _UD(context)["mode"] = "msvc_add_name"
  await q.answer()
  await q.message.edit_text(
"✚ <b>নতুন সার্ভিস অ্যাড</b>\n\n"
"<blockquote>সার্ভিসের নাম লিখুন (ইউজারের বাটনে এটাই দেখাবে):\n"
"উদাহরণ: <code>Facebook</code> / <code>Hotstar</code> / <code>Binance</code>\n\n"
"নাম দেওয়ার পর দেশ সিলেক্ট করার মেনু আসবে।</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("← Back", callback_data="ss_tab_svc", style="danger")]])
)
 elif data == "msvc_reset":
  if not is_admin(uid):
   return
  seeded = [{"sid": n, "ranges": _zv4_default_ranges(), "enabled": True} for n in _ZV4_DEFAULT_APPS]
  _zsave_manual_services(seeded)
  _zcx["services"] = _zv4_services()
  await q.answer("ডিফল্ট সার্ভিস রিসেট হয়েছে")
  await _z1(q, _zsvc_home_text(), _zsvc_home_kb())
 elif data.startswith("msvc_tog_"):
  if not is_admin(uid):
   return
  idx = int(data.replace("msvc_tog_", ""))
  svcs = _zmanual_services()
  if not svcs:
   svcs = [{"sid": n, "ranges": _zv4_default_ranges(), "enabled": True} for n in _ZV4_DEFAULT_APPS]
  if 0 <= idx < len(svcs):
   svcs[idx]["enabled"] = not svcs[idx].get("enabled", True)
   _zsave_manual_services(svcs)
   _zcx["services"] = _zv4_services()
   await q.answer(f"{svcs[idx]['sid']}: {'ON' if svcs[idx]['enabled'] else 'OFF'}")
  await _z1(q, _zsvc_home_text(), _zsvc_home_kb())
 elif data.startswith("msvc_del_"):
  if not is_admin(uid):
   return
  idx = int(data.replace("msvc_del_", ""))
  svcs = _zmanual_services()
  if 0 <= idx < len(svcs):
   name = svcs[idx]["sid"]
   svcs.pop(idx)
   _zsave_manual_services(svcs)
   _zcx["services"] = _zv4_services()
   await q.answer(f"Deleted: {name}")
  await _z1(q, _zsvc_home_text(), _zsvc_home_kb())
 elif data.startswith("msvc_rate_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  await q.answer()
  _t, _r = _msvc_rate_screen(int(_p[2]), int(_p[3]))
  await _z1(q, _t, _r)
 elif data.startswith("msvc_rt_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  idx, page, k = int(_p[2]), int(_p[3]), int(_p[4])
  svcs = _zmanual_services()
  if not (0 <= idx < len(svcs)):
   return
  items = {it[0]: it for it in _msvc_rate_items(svcs[idx])}
  if k not in items:
   return
  _k, flag, cname, cc = items[k]
  _UD(context)["mode"] = "msvc_rate"
  _UD(context)["msvc_rate_ctx"] = (idx, page, cc)
  await q.answer()
  cur = _zsr_show(svcs[idx]["sid"], cc)
  await q.message.reply_text(
f"৳ <b>{html.escape(svcs[idx]['sid'])}</b> · {flag} <b>{html.escape(cname)}</b>\n\n"
f"<blockquote>এখন: <b>{cur:.2f} TK/OTP</b>\n"
"নতুন রেট লিখুন, যেমন: <code>1.2</code>\n"
"বাটনের নামও বদলাতে চাইলে: <code>1.2 | Benin Premium</code>\n"
"রেট রিসেট: <code>0</code> · নাম রিসেট: <code>1.2 | -</code></blockquote>",
parse_mode=_PH)
 elif data == "msvc_apitest" or data == "msvc_apinum":
  if not is_admin(uid):
   return
  await q.answer("Testing…")
  await q.message.reply_text(await _zapi_test(data == "msvc_apinum"), parse_mode=_PH)
 elif data.startswith("msvc_rng_"):
  if not is_admin(uid):
   return
  await q.answer()
  await _msvc_show_picker(q, int(data.replace("msvc_rng_", "")), 0)
 elif data.startswith("msvc_cty_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  await q.answer()
  await _msvc_show_picker(q, int(_p[2]), int(_p[3]))
 elif data.startswith("msvc_ct_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  idx, page, k = int(_p[2]), int(_p[3]), int(_p[4])
  svcs = _msvc_load()
  if 0 <= idx < len(svcs) and 0 <= k < len(_ZV4_COUNTRIES):
   code = f"{_ZV4_COUNTRIES[k][0]}XXX"
   cur = [str(r).upper() for r in (svcs[idx].get("ranges") or [])]
   if code in cur:
    cur = [r for r in cur if r != code]
   else:
    cur.append(code)
   svcs[idx]["ranges"] = cur
   _msvc_commit(svcs)
  await _msvc_show_picker(q, idx, page)
 elif data.startswith("msvc_all_") or data.startswith("msvc_clr_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  idx, page = int(_p[2]), int(_p[3])
  svcs = _msvc_load()
  if 0 <= idx < len(svcs):
   if _p[1] == "all":
    known = [f"{cc}XXX" for cc, _l in _ZV4_COUNTRIES]
    extra = [r for r in (svcs[idx].get("ranges") or []) if str(r).upper() not in known]
    svcs[idx]["ranges"] = list(known) + extra
   else:
    svcs[idx]["ranges"] = []
   _msvc_commit(svcs)
  await _msvc_show_picker(q, idx, page)
 elif data.startswith("msvc_tgp_"):
  if not is_admin(uid):
   return
  _p = data.split("_")
  idx, page = int(_p[2]), int(_p[3])
  svcs = _msvc_load()
  if 0 <= idx < len(svcs):
   svcs[idx]["enabled"] = not svcs[idx].get("enabled", True)
   _msvc_commit(svcs)
   await q.answer(f"{svcs[idx]['sid']}: {'ON' if svcs[idx]['enabled'] else 'OFF'}")
  await _msvc_show_picker(q, idx, page)
 elif data.startswith("msvc_cus_") or data.startswith("msvc_ren_"):
  if not is_admin(uid):
   return
  idx = int(data.split("_")[2])
  svcs = _msvc_load()
  if not (0 <= idx < len(svcs)):
   return
  is_ren = data.startswith("msvc_ren_")
  _UD(context)["mode"] = "msvc_rename" if is_ren else "msvc_add_ranges"
  _UD(context)["msvc_idx"] = idx
  await q.answer()
  if is_ren:
   body = (f"✎ <b>Rename</b>: <b>{html.escape(svcs[idx]['sid'])}</b>\n\n"
"<blockquote>নতুন নাম লিখে পাঠান (ইউজারের বাটনে এটাই দেখাবে)।</blockquote>")
  else:
   body = (f"✚ <b>Custom country/range</b> — <b>{html.escape(svcs[idx]['sid'])}</b>\n\n"
"<blockquote>লিস্টে নেই এমন দেশ/রেঞ্জ লিখুন (স্পেস বা কমা দিয়ে)।\n"
"উদাহরণ: <code>234 255 88017</code> বা <code>88017XXX</code>\n"
"এগুলো আগের সিলেকশনের সাথে যোগ হবে।</blockquote>")
  await q.message.edit_text(
body, parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("← Back", callback_data=f"msvc_cty_{idx}_0", style="danger")]]))
 elif data == "adv_greet_tog":
  await q.answer()
  s = _zc(_za)
  s["adv_morning_call"] = not bool(s.get("adv_morning_call", True))
  _zf(s, _za)
  await _z1(q, _zew(), _zex())
 elif data == "adv_alert_tog":
  await q.answer()
  _zl("code_alert", not _zq("code_alert", True))
  await _z1(q, _zew(), _zex())
 elif data == "adv_relay_tog":
  await q.answer()
  _zl("relay", not _zq("relay", True))
  await _z1(q, _zew(), _zex())
 elif data == "adv_range_tog":
  await q.answer()
  _zl("range_signal", not _zq("range_signal", False))
  await _z1(q, _zew(), _zex())
 elif data in ("adv_pic_morning", "adv_pic_afternoon", "adv_pic_night"):
  await q.answer()
  slot = data.replace("adv_pic_", "")
  _UD(context)["await_greet_pic"] = slot
  await q.message.reply_text(f"• {slot} নোটিসের ছবিটা এখন পাঠান (Photo)। বাতিল: cancel")

 elif data == "adv_svc_icons":
  await q.answer()
  svcs = _zi() or _zv4_services()
  rows = []
  for i, s in enumerate(svcs[:30]):
   sid = s.get("sid", "?")
   ic = _zicon_resolve(sid)
   rows.append([InlineKeyboardButton(f"{ic} {sid}", callback_data=f"adv_icon_{i}", style="primary")])
  rows.append([InlineKeyboardButton("♻️ Reset all icons", callback_data="adv_icon_reset", style="danger")])
  rows.append([InlineKeyboardButton("← Back", callback_data="ss_tab_tools", style="danger")])
  await _z1(q, "🎨 <b>SERVICE EMOJI</b>\n\n<blockquote>যেকোনো সার্ভিসে ট্যাপ করে <b>যেকোনো ইমোজি</b> সেট করুন।\nপ্রিমিয়াম কাস্টম ইমোজিও চলবে (আগের Premium Emoji মেনু)।</blockquote>", rows)
 elif data == "adv_icon_reset":
  await q.answer("Reset")
  s = _zc(_za)
  s["service_icons"] = {}
  _zf(s, _za)
  await _z1(q, _zew(), _zex())
 elif data.startswith("adv_icon_"):
  await q.answer()
  try:
   idx = int(data.replace("adv_icon_", ""))
  except Exception:
   return
  svcs = _zi() or _zv4_services()
  if idx >= len(svcs):
   return
  sid = svcs[idx].get("sid", "")
  _UD(context)["await_svc_icon"] = sid
  await q.message.reply_text(
f"🎨 <b>{html.escape(str(sid))}</b> এর জন্য ইমোজি পাঠান।\n"
f"বর্তমান: {_zicon_resolve(sid)}\n\n"
"যেকোনো ইমোজি/টেক্সট পাঠান। মুছতে: <code>-</code>\nবাতিল: cancel",
parse_mode=_PH,
)

 elif data in ("ss_tab_tools", "ss_dxa_adv"):
  await q.answer()
  await _z1(q, _zew(), _zex())
 elif data == "ss_dxa":
  await q.answer()
  await _z1(q, _zia(), _zib())
 elif data == "ss_bc" or data.startswith("ss_bc_"):
  if data.startswith("ss_bc_t_"):
   k = data[len("ss_bc_t_"):]
   _zl(k, not _zp(k))
  elif data.startswith("ss_bc_s_"):
   k = data[len("ss_bc_s_"):]
   dflt = next((d for key, _l, _s, d in _zke if key == k), False)
   _zl("size_full_" + k, not _zj9(k, dflt))
  elif data in ("ss_bc_allon", "ss_bc_alloff"):
   _zgi(data == "ss_bc_allon")
  elif data in ("ss_bc_all1", "ss_bc_all2"):
   _zor(data == "ss_bc_all1")
  elif data == "ss_bc_svc":
   _zif("service_cols", 1 if _zav() == 2 else 2)
  elif data == "ss_bc_cty":
   _zif("country_cols", 1 if _ze2() == 2 else 2)
  elif data == "ss_bc_anim":
   _zl("flag_anim", not _zfn())
  elif data == "ss_bc_preview":
   if not _zi():
    await _zt()
   disabled = _zbh()
   services = [x for x in _zi() if x.get("sid") not in disabled]
   if not services:
    await q.answer("এখন কোনো সার্ভিস লোড হয়নি। একটু পরে চেষ্টা করুন।", show_alert=True)
    return
   _UD(context)["la_services"] = services
   await q.message.reply_text(_ze4(), parse_mode=_PH, reply_markup=_zby(services))
   await q.answer()
   return
  elif data == "ss_bc_reset":
   await q.answer()
   await _z1(q, "• <b>RESET BUTTONS</b>\nসব বাটনের ON/OFF, সাইজ, কলাম আর Flag shine আগের ডিফল্টে ফিরবে। নিশ্চিত?",
[[B("✓ হ্যাঁ, Reset", callback_data="ss_bc_resetok", style="success"),
B("✕ না", callback_data="ss_bc", style="danger")]])
   return
  elif data == "ss_bc_resetok":
   for k, _l, _s, dflt in _zke:
    _zl(k, _za0.get(k, True))
    _zl("size_full_" + k, dflt)
   for k in _zio:
    _zl(k, _za0.get(k, True))
   _zif("service_cols", 2)
   _zif("country_cols", 2)
   _zl("flag_anim", True)
  elif data == "ss_bc_apply":
   await q.message.reply_text("✓ Menu updated", reply_markup=_ze(uid))
   await q.answer()
   return
  rows = [
[B("✓ ALL ON", callback_data="ss_bc_allon", style="success"),
B("✕ ALL OFF", callback_data="ss_bc_alloff", style="danger")],
[B("▫️ ALL 2-COLUMN", callback_data="ss_bc_all2", style="primary"),
B("↔️ ALL 1-COLUMN", callback_data="ss_bc_all1", style="primary")],
]
  for key, label, _st, dflt in _zke:
   on = _zp(key)
   full = _zj9(key, dflt)
   rows.append([B(("✓ " if on else "✕ ") + label, callback_data=f"ss_bc_t_{key}", style="success" if on else "danger"),
B("↔️ Full" if full else "▫️ Half", callback_data=f"ss_bc_s_{key}", style="primary")])
  for k in _zio:
   on = _zp(k)
   full = _zj9(k, False)
   rows.append([B(("✓ " if on else "✕ ") + _zah[k], callback_data=f"ss_bc_t_{k}", style="success" if on else "danger"),
B("↔️ Full" if full else "▫️ Half", callback_data=f"ss_bc_s_{k}", style="primary")])
  rows.append([B(f"• Service list: {_zav()} col", callback_data="ss_bc_svc", style="primary"),
B(f"⊕ Country list: {_ze2()} col", callback_data="ss_bc_cty", style="primary")])
  _fa = _zfn()
  rows.append([B(f"✦ Flag shine: {'ON' if _fa else 'OFF'}", callback_data="ss_bc_anim", style="success" if _fa else "danger")])
  rows.append([B("• Preview GET NUMBER", callback_data="ss_bc_preview", style="primary")])
  rows.append([B("• Reset to Default", callback_data="ss_bc_reset", style="danger")])
  rows.append([B("• Apply to my menu", callback_data="ss_bc_apply", style="success")])
  rows.append([B("← Back", callback_data="ss_grp_design", style="danger")])
  await _z1(q, "• <b>BUTTON CONTROL</b>\nLeft: show / hide a button.\nRight: button size (Half = 2 per row, Full = whole row).\nTop: all on/off, all 1-col/2-col.\nBottom: service / country list columns and flag shine.\n\nUsers see changes when they open the menu again (/start).", rows)
 elif data == "ss_design" or data.startswith("ss_design_"):
  if data.startswith("ss_design_"):
   try:
    _zgc(int(data.rsplit("_", 1)[1]))
   except Exception:
    pass
  cur = _zv()
  rows = [[B(("✓ " if n == cur else "") + name, callback_data=f"ss_design_{n}", style="success" if n == cur else "primary")]
for n, name in _zbt.items()]
  rows = _chunk([r[0] for r in rows], 2)
  rows.append([B("• Button Control (size / on-off)", callback_data="ss_bc", style="success")])
  rows.append(back)
  await _z1(q, "• <b>MENU DESIGN</b>\nChoose the service list design:", rows)
 elif data == "ss_test":
  await q.message.reply_text("• <b>Test</b>", parse_mode=_PH,
reply_markup=_zbm(["260957110846"], "🇿🇲", "WHATSAPP"))
def _zsa():
 global InlineKeyboardButton, KeyboardButton
 try:
  if not getattr(InlineKeyboardButton, "_pe", False):
   InlineKeyboardButton = _zjr(InlineKeyboardButton, False)
   InlineKeyboardButton._pe = True
  if not getattr(KeyboardButton, "_pe", False):
   KeyboardButton = _zjr(KeyboardButton, True)
   KeyboardButton._pe = True
  if not getattr(_tg.Bot, "_pe_patched", False):
   _zjs()
   _tg.Bot._pe_patched = True
  _zet()
 except Exception as _e:
  print(f"[premium] disabled: {_e}")
_zsa()
import gzip, json
_stk_emo = re.compile("(?![\U0001F1E6-\U0001F1FF\U0001F3F3\U0001F3F4])(?:[\U0001F300-\U0001FAFF]|[\u2705\u2714\u2611\u274C\u274E\u26D4\u26A0\u26A1\u2728\u2B50\u260E\u2699\u2795\u2796\u270F\u2B05\u25C0\u27A1\u25B6\u23F3\u231B\u23F0\u23F1\u2753\u2754\u2757\u270B\u270A\u261D\u270C\u2709\u267B\u26AA\u26AB\u2764\u2702](?!\uFE0E))(?:\uFE0F|[\U0001F3FB-\U0001F3FF]|\u200D[\U0001F300-\U0001FAFF\u2600-\u27BF]\uFE0F?)*")
_stk_map = {c: g for chars, g in {"\U00002705\U00002714\U00002611": "\U00002713", "\U0000274C\U0000274E\U0001F6AB\U000026D4": "\U00002715", "\U000026A0\U0001F6A8": "\U000025B2", "\U00002728\U0001F31F\U00002B50\U0001F48E\U0001F389\U0001F525\U000026A1": "\U00002726", "\U0001F4F1\U0001F4DE\U0000260E\U0001F4F2": "\U00002706", "\U0001F50D\U0001F50E": "\U00002315", "\U0001F4B8\U0001F4B0\U0001F4B5\U0001F4B4\U0001F4B3\U0001F911": "\U000009F3", "\U0001F381": "\U00002756", "\U0001F6A6\U0001F4CA\U0001F4C8\U0001F4C9": "\U0000224B", "\U0001F465\U0001FAC2\U0001F4AC\U0001F91D": "\U0000260F", "\U0001F464\U0001F9D1\U0001F468\U0001F469": "\U0000265F", "\U00002699\U0001F6E0\U0001F527": "\U00002699", "\U0001F510\U0001F512\U0001F513\U0001F511\U0001F5DD": "\U000026BF", "\U0001F310\U0001F30D\U0001F30E\U0001F30F": "\U00002295", "\U00002795": "\U0000271A", "\U00002796": "\U00002212", "\U0000270F\U0001F4DD\U0001F3F8": "\U0000270E", "\U0001F5D1": "\U00002716", "\U0001F4E2\U0001F4E3\U0001F449\U0001F680\U0001F4E4": "\U000027A4", "\U000023F3\U0000231B\U000023F0\U0001F553\U0001F550\U000023F1\U0001F4C5": "\U000025F7", "\U0001F4C2\U0001F4C1\U0001F4CB\U0001F5C2": "\U000025A6", "\U00002B05\U000025C0\U0001F519": "\U00002190", "\U000027A1\U000025B6": "\U00002192", "\U00002753\U00002754": "\U0000003F"}.items() for c in chars}
def _stk_clean(t):
 t = re.sub(r"<tg-emoji[^>]*>([^<]*)</tg-emoji>", r"\1", t)
 return t
_FLAG_RE = re.compile("[\U0001F1E6-\U0001F1FF]{2}|[\U0001F300-\U0001FAFF\u231A\u231B\u23F0\u23F3\u26A0\u26A1\u26D4\u2699\u2705\u2728\u274C\u274E\u2753\u2757\u2764\u2B50](?:\uFE0F|[\U0001F3FB-\U0001F3FF]|\u200D[\U0001F300-\U0001FAFF\u2600-\u27BF]\uFE0F?)*")
_BOLD = {"✦": "✨", "✓": "✅", "✕": "❌", "✖︎": "🗑", "✖": "🗑", "▲": "⚠️", "✆": "📱", "⌕": "🔍", "≋": "📊", "⊕": "🌍", "➤": "🚀", "✎": "📝", "♟︎": "👤", "♟": "👤", "☏": "👥", "⚙︎": "⚙️", "◷": "⏳", "❖": "🎁", "⚿": "🔐"}
_BOLD_RE = re.compile("|".join(map(re.escape, sorted(_BOLD, key=len, reverse=True))))
def _bold(text):
 """চিকন চিহ্নগুলোকে রঙিন ইমোজি বানায়; <code>/<pre> বাদ।"""
 out, depth = [], 0
 for p in re.split(r"(<[^>]*>)", text):
  if p.startswith("<"):
   tl = p.lower()
   if tl.startswith(("<code", "<pre")):
    depth += 1
   elif tl.startswith(("</code", "</pre")):
    depth = max(0, depth - 1)
  elif not depth:
   p = _BOLD_RE.sub(lambda m: _BOLD[m.group(0)], p)
  out.append(p)
 return "".join(out)
def _flag_id(flag):
 try:
  if not _zet().get("on", True):
   return None
  return _zjd(flag)
 except Exception:
  return None
def _flag_html(text):
 """HTML text-এর পতাকাগুলোকে premium (মোটা) পতাকা বানায়; <code>/<pre> বাদ।"""
 out, depth = [], 0
 for p in re.split(r"(<[^>]*>)", text):
  if p.startswith("<"):
   tl = p.lower()
   if tl.startswith(("<code", "<pre")):
    depth += 1
   elif tl.startswith(("</code", "</pre")):
    depth = max(0, depth - 1)
  elif not depth:
   p = _FLAG_RE.sub(lambda m: f'<tg-emoji emoji-id="{_flag_id(m.group(0))}">{m.group(0)}</tg-emoji>' if _flag_id(m.group(0)) else m.group(0), p)
  out.append(p)
 return "".join(out)
def _zm3():
 return False
_btn_caps = str.maketrans("abcdefghijklmnopqrstuvwxyz", "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ")
_btn_icons = (("GET NUMBER", "🐻‍❄️"), ("নাম্বার নিন", "🐻‍❄️"), ("META", "Ⓜ️"), ("FACEBOOK", "🅰️"), ("INSTAGRAM", "🃏"), ("RUSTORE", "⛎"), ("WHATSAPP", "⚕️"), ("TELEGRAM", "📡"), ("TIKTOK", "🐝"),
 ("BACK", "⏪"), ("CANCEL", "📴"), ("CLOSE", "📴"), ("DELETE", "❗"), ("REMOVE", "❗"), ("CLEAR", "❗"), ("CHECK", "🔰"), ("JOIN", "📡"), ("CHANNEL", "📡"),
 ("SEARCH", "❔"), ("NUMBER", "🏧"), ("WITHDRAW", "💷"), ("DEPOSIT", "💱"), ("BALANCE", "💱"), ("REFER", "🔁"), ("TRAFFIC", "🚦"),
 ("SUPPORT", "💊"), ("PROFILE", "🩻"), ("USER", "🩻"), ("ADMIN", "⚙️"), ("SETTING", "⚙️"), ("2FA", "⚕️"), ("PROXY", "📡"), ("BROADCAST", "📡"),
 ("LEADERBOARD", "🃏"), ("COOKIES", "🐝"), ("COUNTRY", "⛎"), ("SERVICE", "⛎"), ("OTP", "❗"), ("কাস্টম", "🔰"))
def _zna(text, kw, reply_kb):
 kw.pop("icon_custom_emoji_id", None)
 if not isinstance(text, str) or not text.strip():
  return text, kw
 label = " ".join(_stk_clean(text).split())
 off = label.startswith(("✕", "❌"))
 body = re.sub(r"^[^\w+\U0001F1E6-\U0001F1FF]+", "", label)
 if body and not (body[0].isdigit() and not body.upper().startswith("2FA")) and body[0] != "+" and not "\U0001F1E6" <= body[0] <= "\U0001F1FF":
  up = body.upper()
  icon = next((i for w, i in _btn_icons if re.search(r"(?<![A-Z])" + w, up)), "🔰")
  label = ("📴" if off else icon) + " " + body
 new = re.sub(r"[A-Za-z]+", lambda m: m.group(0).capitalize().translate(_btn_caps), label)
 if _zet().get("on", True):
  up = text.upper()
  eid, rest = None, ""
  for k, v in _zet()["map"].items():
   if k.startswith("svc:") and re.search(r"(?<![A-Z])" + re.escape(k[4:]) + r"(?![A-Z])", up):
    eid, rest = v, re.sub(r"^[^\w+\U0001F1E6-\U0001F1FF]+", "", new)
    break
  if not eid:
   for m in _FLAG_RE.finditer(new):
    eid = _flag_id(m.group(0))
    if eid:
     rest = " ".join((new[:m.start()] + new[m.end():]).split())
     break
  if eid and rest:
   kw["icon_custom_emoji_id"] = eid
   new = rest
 if reply_kb and new != text and _zil.get(new) != text:
  _zil[new] = text
  _zn4()
 return new, kw
def _stk_install():
 orig = _tg.Bot._post
 async def _post(self, endpoint, data=None, *a, **kw):
  if isinstance(data, dict):
   for k in ("text", "caption"):
    if isinstance(data.get(k), str) and not data.get("entities") and not data.get("caption_entities"):
     data[k] = _bold(_stk_clean(data[k]))
   if endpoint == "sendMessage" and str(data.get("chat_id")) == str(OTP_GROUP_ID) and not data.get("entities"):
    data["text"] = "📧 " + str(data.get("text", ""))
  plain = {}
  if isinstance(data, dict):
   mode = data.get("parse_mode")
   if str(getattr(mode, "value", mode)).upper() == "HTML":
    for k in ("text", "caption"):
     if isinstance(data.get(k), str) and not data.get("entities") and not data.get("caption_entities"):
      new = _flag_html(data[k])
      if new != data[k]:
       plain[k] = data[k]
       data[k] = new
  try:
   return await orig(self, endpoint, data, *a, **kw)
  except _tg.error.BadRequest as e:
   if not plain or "not modified" in str(e).lower():
    raise
   print(f"[flag] premium flag failed: {e}")
   data.update(plain)
   return await orig(self, endpoint, data, *a, **kw)
 _tg.Bot._post = _post
_stk_install()
_zk8 = ["✆", "⌕", "✦", "•", "❖", "৳", "৳", "☏", "☏", "⚙︎", "•", "•", "✕", "✎", "←", "•", "▲", "✦", "➤", "♟︎", "•", "•", "✦", "✓"]
def _za5():
 return ReplyKeyboardMarkup([
[KeyboardButton("✚ ADD EMOJI", style="success"), KeyboardButton("▦ VIEW LIST", style="primary")],
[KeyboardButton("• ALL BUTTONS ICON", style="success")],
[KeyboardButton("• TURN ON/OFF", style="primary"), KeyboardButton("✖︎ CLEAR ALL", style="danger")],
[KeyboardButton("▲ BACK TO ADMIN", style="danger")],
], resize_keyboard=True)
def _zfq():
 _zet()
 n = len(_z9["map"])
 state = "ON ✓" if _z9["on"] else "OFF ✕"
 n = len([k for k in _z9["map"] if not k.startswith("__")])
 missing = [e for e in _zk8 if not _zjd(e)]
 t = (f"✦ <b>PREMIUM EMOJI</b>\n━━━━━━━━━━━━━━━━━━━━\n"
f"Status: <b>{state}</b>\nMapped emojis: <b>{n}</b>\n")
 if missing:
  t += "\nNot mapped yet: " + " ".join(missing)
 return t
async def _zom(update, context, text):
 msg = update.message
 ud = _UD(context)
 if text.endswith("PREMIUM EMOJI") and ud.get("admin_mode") == "main":
  ud["pe_mode"] = "menu"
  await msg.reply_text(_zfq(), parse_mode=_PH, reply_markup=_za5())
  return True
 if not ud.get("pe_mode"):
  return False
 if text in ("▲ BACK TO ADMIN", "BACK TO ADMIN", "▲ BACK TO MAIN"):
  ud["pe_mode"] = None
  return False
 if text.endswith("ADD EMOJI"):
  ud["pe_mode"] = "send"
  await msg.reply_text(
"✦ Send your <b>premium / animated emojis</b> now (one or many in one message).\n\n"
"• Telegram <b>Premium emoji</b> লিখে পাঠান — স্ক্রিনশট নয়।\n"
"• প্রতিটি premium emoji তার নিজের base emoji-তে সেভ হবে।\n"
"• অন্য emoji-তে ম্যাপ করতে: <code>✆</code> + premium emoji একসাথে পাঠান।\n"
"• Service icon: <code>WHATSAPP</code> + premium emoji।\n"
"• Custom emoji sticker ও কাজ করবে।\n\n"
"Needed: " + " ".join(_zk8),
parse_mode=_PH, reply_markup=_za5())
  return True
 if text.endswith("ALL BUTTONS ICON"):
  ud["pe_mode"] = "default"
  await msg.reply_text(
"• Send <b>any emoji</b> now (premium / animated emoji works best).\n"
"It will be put on <b>every button</b> that has no icon of its own.",
parse_mode=_PH, reply_markup=_za5())
  return True
 if text.endswith("VIEW LIST"):
  m = _zet()["map"]
  body = " ".join(k for k in m.keys() if not k.startswith("__")) or "—"
  if m.get("__default__") or m.get("__plain__"):
   body += "\n\n• All-buttons icon: " + ("premium ✓" if m.get("__default__") else m.get("__plain__"))
  await msg.reply_text(_zfq() + "\n\n" + body, parse_mode=_PH, reply_markup=_za5())
  return True
 if text.endswith("TURN ON/OFF"):
  _zet()["on"] = not _z9["on"]
  _zmh()
  await msg.reply_text(_zfq() + "\n\nSend /start to refresh the menu.", parse_mode=_PH, reply_markup=_za5())
  return True
 if text.endswith("CLEAR ALL"):
  _zet()["map"].clear()
  _zil.clear()
  _zmh()
  _zn4()
  await msg.reply_text("✖︎ All premium emojis cleared.", reply_markup=_za5())
  return True
 if ud.get("pe_mode") == "default":
  got = _zpt(msg)
  if got:
   pe_set("__default__", got[0][1])
   await msg.reply_text("✓ Icon saved for all buttons.\n\nSend /start to refresh the menu.", reply_markup=_za5())
   return True
  m_ = _zgq.search(msg.text or "")
  if m_:
   _zet()["map"].pop("__default__", None)
   pe_set("__plain__", m_.group(0))
   await msg.reply_text(f"✓ {m_.group(0)} will be used on all buttons.\n\nSend /start to refresh the menu.", reply_markup=_za5())
   return True
  await msg.reply_text("▲ Send an emoji.", reply_markup=_za5())
  return True
 if ud.get("pe_mode") == "send":
  pairs = _zpt(msg)
  if not pairs:
   ents = list(msg.entities or []) + list(msg.caption_entities or [])
   etypes = [str(getattr(getattr(e, "type", None), "value", getattr(e, "type", ""))) for e in ents]
   hint = ""
   if msg.photo or msg.document:
    hint = "\n\n• আপনি ছবি পাঠিয়েছেন — premium emoji টেক্সট হিসেবে পাঠান।"
   elif msg.sticker and not getattr(msg.sticker, "custom_emoji_id", None):
    hint = "\n\n• সাধারণ sticker নয় — custom/premium emoji পাঠান।"
   elif etypes:
    hint = f"\n\n(entities: {', '.join(etypes) or 'none'})"
   await msg.reply_text(
"▲ কোনো premium emoji পাওয়া যায়নি।" + hint +
"\n\nTelegram-এর premium emoji প্যানেল থেকে emoji সিলেক্ট করে মেসেজে লিখে পাঠান।",
reply_markup=_za5())
   return True
  for ch, eid in pairs:
   if ch.strip():
    pe_set(ch, eid)
  await msg.reply_text(
f"✓ Saved {len(pairs)} premium emoji: " + " ".join(c for c, _ in pairs) +
"\n\nSend /start to refresh the menu.",
reply_markup=_za5())
  return True
 return False
_zio = ["btn_cookies", "btn_profile", "btn_leaderboard", "btn_deposit"]
_zke = [
("btn_get_number", "GET NUMBER", "primary", False),
("btn_search_otp", "Search Number", "primary", False),
("btn_traffic", "≋ TRAFFIC", "success", False),
("btn_2fa", "2FA ONLINE", "primary", False),
("btn_refer", "Refer", "success", False),
("btn_withdraw", "WITHDRAWAL", "danger", False),
("btn_proxy", "PROXY", "success", True),
("btn_support", "SUPPORT", "primary", True),
]
def _zj9(key, default):
 return _zq("size_full_" + key, default)
def _ze(user_id):
 keyboard, pending = [], None
 _extra_style = {
"btn_cookies": "success",
"btn_profile": "primary",
"btn_leaderboard": "success",
"btn_deposit": "success",
}
 all_items = list(_zke) + [
(k, _zah.get(k, k), _extra_style.get(k, "primary"), False)
for k in _zio
]
 for key, _label, style, dflt in all_items:
  if not _zp(key):
   continue
  try:
   label = tr(user_id, key)
  except Exception:
   label = _zah.get(key, key)
  btn = KeyboardButton(text=label, style=style)
  if _zj9(key, dflt):
   if pending is not None:
    keyboard.append([pending])
    pending = None
   keyboard.append([btn])
  elif pending is None:
   pending = btn
  else:
   keyboard.append([pending, btn])
   pending = None
 if pending is not None:
  keyboard.append([pending])
 _seen = {b.text.strip().upper() for r in keyboard for b in r}
 for _cb in _zc0():
  if _cb["label"].strip().upper() in _seen:
   continue
  _seen.add(_cb["label"].strip().upper())
  keyboard.append([KeyboardButton(text=_cb["label"], style="primary")])
 if is_admin(user_id):
  keyboard.append([KeyboardButton(text=tr(user_id, "btn_admin_panel"), style="danger")])
 return ReplyKeyboardMarkup(
keyboard,
resize_keyboard=True
)
def _zb():
 keyboard = [[KeyboardButton("▲ CANCEL", style="danger")]]
 return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
def _zd():
 keyboard = [
[KeyboardButton("▲ BACK TO ADMIN", style="primary")],
[KeyboardButton("▲ BACK TO MAIN", style="danger")]
]
 return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
def _z3():
 return ReplyKeyboardMarkup([[KeyboardButton("▲ BACK TO ADMIN", style="danger")]], resize_keyboard=True)
def _zbu():
 flags = _zhk()
 styles = {"pm_bkash": "success", "pm_nagad": "success", "pm_rocket": "primary", "pm_binance": "primary"}
 buttons = [
KeyboardButton(_zm[key], style=styles[key])
for key in ("pm_bkash", "pm_nagad", "pm_rocket", "pm_binance")
if flags.get(key, True)
]
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.append([KeyboardButton("▲ CANCEL", style="danger")])
 return ReplyKeyboardMarkup(rows, resize_keyboard=True)
def _zh(balance):
 return f"{balance:.2f}"
def _zlj(text):
 if not text or text == "No Content":
  return "N/A"
 spaced_otp = re.search(r'\b(\d{3}\s\d{3})\b', text)
 if spaced_otp:
  return spaced_otp.group(1).replace(" ", "")
 match = re.search(r'\b(\d{4,8})\b', text)
 return match.group(1) if match else "N/A"
def _zn(num):
 return re.sub(r'\D', '', str(num))
def _zre(num):
 if len(num) > 6:
  return f"{num[:4]}****{num[-6:]}"
 return num
def _zb1():
 now = datetime.now()
 today_midnight = datetime(now.year, now.month, now.day, 0, 0, 0)
 return today_midnight
def _zf7(number):
 number = re.sub(r'\D', '', str(number))
 return len(number) == 11 and number.startswith('01')
def _zlf(binance_id):
 binance_id = re.sub(r'\D', '', str(binance_id))
 return 6 <= len(binance_id) <= 15
def _znx(param):
 return 'X' in param.upper()
def _zfm(param):
 return param.isdigit()
_zcm = asyncio.Lock()
def _zbr(uid):
 uid = str(uid)
 data = _zc()
 if uid not in data:
  data[uid] = {"user_id": uid, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
  _zf(data)
 return data[uid]
def _za6():
 return _zq("global_hide_cc", False)
def _ze9(on):
 _zl("global_hide_cc", bool(on))
def _znh(num):
 n = re.sub(r"\D", "", str(num))
 return _zdr(n) if _za6() else f"+{n}"
_zqi = None
_LASTK = {}
def _zkc(num, mode):
 if mode == "nat":
  return "0" + _zdr(num)
 return _zdr(num) if mode else f"+{num}"
def _zrl(nums, flag, sid, mode):
 _LASTK[_zqi] = (list(nums), flag, sid)
 return [InlineKeyboardButton(f"{'✓' if mode is True else '⊕'} কান্ট্রি কোড সরান", callback_data="ccm_s", style="primary")]
async def _zqt(update, context):
 q = update.callback_query
 uid = q.from_user.id
 if _za6():
  await q.answer("• অ্যাডমিন কান্ট্রি কোড স্থায়ীভাবে সরিয়ে রেখেছে", show_alert=True)
  return
 u = _zbr(uid)
 strip, nat = bool(u.get("strip_cc")), bool(u.get("nat"))
 if q.data == "ccm_s":
  strip = not (strip and not nat)
  nat = False
 else:
  nat = not nat
  strip = False
 d = _zc()
 d.setdefault(str(uid), {"user_id": str(uid), "balance": 0.0, "total_numbers": 0, "referral_count": 0})
 d[str(uid)]["strip_cc"] = strip
 d[str(uid)]["nat"] = nat
 _zf(d)
 rec = _LASTK.get(uid)
 try:
  if rec:
   await q.message.edit_reply_markup(reply_markup=_zcl(rec[0], rec[1], rec[2], stripped=_zbv(uid)))
  await q.answer("✓ সেভ হয়েছে — পরের নাম্বারেও থাকবে")
 except Exception as e:
  print(f"[ccm] {e}")
def _zbv(uid):
 global _zqi
 _zqi = uid
 if _za6():
  return True
 u = _zbr(uid)
 return "nat" if u.get("nat") else bool(u.get("strip_cc", False))
def _zmw(uid, value):
 uid = str(uid)
 data = _zc()
 if uid not in data:
  data[uid] = {"user_id": uid, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
 data[uid]["strip_cc"] = bool(value)
 _zf(data)
async def _zw(uid, amount):
 uid = str(uid)
 async with _zcm:
  data = _zc()
  if uid not in data:
   data[uid] = {"user_id": uid, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
  data[uid]["balance"] = round(data[uid].get("balance", 0.0) + amount, 2)
  _zf(data)
  return data[uid]["balance"]
async def _zdq(uid, amount):
 uid = str(uid)
 async with _zcm:
  data = _zc()
  if uid not in data:
   data[uid] = {"user_id": uid, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
  current = data[uid].get("balance", 0.0)
  if current < amount:
   return None
  data[uid]["balance"] = round(current - amount, 2)
  _zf(data)
  return data[uid]["balance"]
_zon = asyncio.Lock()
async def _zej(sms_key, uid, otp_code=None, number=None):
 uid = str(uid)
 async with _zon:
  paid_data = _zc(_zin)
  if sms_key in paid_data:
   return False
  paid_data[sms_key] = {"uid": uid, "otp": otp_code}
  _zf(paid_data, _zin)
 _amt = _zsr_rate_for(number) or _zhj(uid)
 _znn[uid] = _amt
 await _zw(uid, _amt)
 _zb7(uid)
 try:
  if _zbq():
   ref = _zc(_zk).get(uid, {}).get("referred_by")
   comm = _zdk()
   if ref and comm > 0 and not _zj(ref):
    await _zw(ref, comm)
    _zfb(ref, comm)
 except Exception as e:
  print(f"Referral commission error: {e}")
 return True
def _zl6():
 data = _zc(_zk)
 return list(data.keys()) if data else []
def _zhz(uid):
 data = _zc(_zk)
 return str(uid) in data
def _zhh():
 return _zc(_zhw)
def _zps(stats):
 _zf(stats, _zhw)
def _zda(uid, count=1):
 uid = str(uid)
 stats = _zhh()
 if uid not in stats:
  stats[uid] = {"numbers_taken": [], "otps_received": []}
 now = datetime.now().isoformat()
 for _ in range(count):
  stats[uid]["numbers_taken"].append(now)
 _zdi(uid, "NUMBER_TAKEN", {"count": count})
 _zps(stats)
def _zb7(uid):
 uid = str(uid)
 stats = _zhh()
 if uid not in stats:
  stats[uid] = {"numbers_taken": [], "otps_received": []}
 stats[uid]["otps_received"].append(datetime.now().isoformat())
 _zps(stats)
def _zc5(uid):
 uid = str(uid)
 stats = _zhh()
 user_stats = stats.get(uid, {"numbers_taken": [], "otps_received": []})
 now = datetime.now()
 today_midnight = _zb1()
 last_24h = now - timedelta(hours=24)
 last_7d = now - timedelta(days=7)
 numbers_taken = user_stats.get("numbers_taken", [])
 otps_received = user_stats.get("otps_received", [])
 today_numbers = sum(1 for t in numbers_taken if datetime.fromisoformat(t) >= today_midnight)
 today_otps = sum(1 for t in otps_received if datetime.fromisoformat(t) >= today_midnight)
 last24h_numbers = sum(1 for t in numbers_taken if datetime.fromisoformat(t) > last_24h)
 last24h_otps = sum(1 for t in otps_received if datetime.fromisoformat(t) > last_24h)
 last7d_numbers = sum(1 for t in numbers_taken if datetime.fromisoformat(t) > last_7d)
 last7d_otps = sum(1 for t in otps_received if datetime.fromisoformat(t) > last_7d)
 total_numbers = len(numbers_taken)
 total_otps = len(otps_received)
 return {
"total_numbers": total_numbers, "total_otps": total_otps,
"today_numbers": today_numbers, "today_otps": today_otps,
"last24h_numbers": last24h_numbers, "last24h_otps": last24h_otps,
"last7d_numbers": last7d_numbers, "last7d_otps": last7d_otps
}
def _zdi(uid, action, details):
 return
def _zdy():
 stats = _zhh()
 now = datetime.now()
 today_midnight = datetime(now.year, now.month, now.day)
 last_7d = now - timedelta(days=7)
 total_n = total_o = today_n = today_o = seven_n = seven_o = 0
 for uid in stats:
  u = stats[uid]
  n_list = u.get("numbers_taken", [])
  o_list = u.get("otps_received", [])
  total_n += len(n_list)
  total_o += len(o_list)
  for t in n_list:
   dt = datetime.fromisoformat(t)
   if dt >= today_midnight: today_n += 1
   if dt >= last_7d: seven_n += 1
  for t in o_list:
   dt = datetime.fromisoformat(t)
   if dt >= today_midnight: today_o += 1
   if dt >= last_7d: seven_o += 1
 return today_n, today_o, seven_n, seven_o, total_n, total_o
async def remember_user_name(user):
 try:
  uid_str = str(user.id)
  full = (user.full_name or "").strip()
  uname = user.username or ""
  async with _zcm:
   data = _zc(_zk)
   rec = data.get(uid_str)
   if rec is not None and (rec.get("full_name") != full or rec.get("username") != uname):
    rec["full_name"] = full
    rec["username"] = uname
    _zf(data)
 except Exception as e:
  print(f"remember_user_name error: {e}")
async def _zfl(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 stats_data = _zhh()
 today_midnight = _zb1()
 user_data_all = _zc(_zk)
 user_today_counts = []
 for uid_str, user_stats in stats_data.items():
  otps_received = user_stats.get("otps_received", [])
  today_count = 0
  for ts in otps_received:
   try:
    dt = datetime.fromisoformat(ts)
    if dt >= today_midnight:
     today_count += 1
   except:
    continue
  if today_count > 0:
   name = (user_data_all.get(uid_str, {}).get("full_name") or "").strip()
   if not name:
    name = (user_data_all.get(uid_str, {}).get("username") or "").strip()
   if not name:
    name = "Unknown User"
   user_today_counts.append((uid_str, today_count, html.escape(name[:25])))
 user_today_counts.sort(key=lambda x: x[1], reverse=True)
 top10 = user_today_counts[:10]
 if not top10:
  msg = (
"<b>• TOP 10 OTP LEADERBOARD •</b>\n"
"━━━━━━━━━━━━━━━━━━━━\n\n"
"▲ No one has received an OTP today yet.\n"
)
 else:
  msg = (
"<b>• TOP 10 OTP RECEIVERS (TODAY) •</b>\n"
"━━━━━━━━━━━━━━━━━━━━\n\n"
)
  for idx, (uid_str, count, name) in enumerate(top10, 1):
   if idx == 1:
    medal = "•"
   elif idx == 2:
    medal = "•"
   elif idx == 3:
    medal = "•"
   else:
    medal = f"{idx}️⃣"
   msg += f"{medal} <b>{name}</b>\n   • <code>{count}</code> OTPs\n\n"
  msg += (
"━━━━━━━━━━━━━━━━━━━━\n"
"• <i>Resets daily at 12 AM</i>"
)
 await _RT(update,msg, parse_mode=_PH, reply_markup=_ze(uid))
_zpn = {
"imo": "IMO", "chatgpt": "CHATGPT", "openai": "OPENAI", "tinder": "TINDER", "bumble": "BUMBLE",
"grab": "GRAB", "foodpanda": "FOODPANDA", "shopee": "SHOPEE", "lazada": "LAZADA", "temu": "TEMU",
"aliexpress": "ALIEXPRESS", "alibaba": "ALIBABA", "airbnb": "AIRBNB", "booking": "BOOKING",
"steam": "STEAM", "roblox": "ROBLOX", "garena": "GARENA", "truecaller": "TRUECALLER",
"skype": "SKYPE", "zoom": "ZOOM", "dropbox": "DROPBOX", "paytm": "PAYTM", "phonepe": "PHONEPE",
"gcash": "GCASH", "payoneer": "PAYONEER", "okx": "OKX", "bybit": "BYBIT", "kucoin": "KUCOIN",
"bitget": "BITGET", "mexc": "MEXC", "huawei": "HUAWEI", "samsung": "SAMSUNG", "vk": "VK",
"yandex": "YANDEX", "kakao": "KAKAO", "naver": "NAVER", "zalo": "ZALO", "likee": "LIKEE",
"bigo": "BIGO", "botim": "BOTIM", "ebay": "EBAY", "shein": "SHEIN", "hotmail": "MICROSOFT",
"twitter": "TWITTER", "tiktok": "TIKTOK", "facebook": "FACEBOOK", "instagram": "INSTAGRAM",
"whatsapp": "WHATSAPP", "telegram": "TELEGRAM", "google": "GOOGLE", "snapchat": "SNAPCHAT",
}
def _zn1(o, sms):
 for k in ("service", "app", "app_name", "sid", "platform", "cli", "sender"):
  v = o.get(k)
  if isinstance(v, str) and v.strip():
   return v.strip().upper()
 name = _zpg(sms)
 if name and name != "SMS SERVICE":
  return name
 low = (sms or "").lower()
 for kw, nm in sorted(_zpn.items(), key=lambda x: len(x[0]), reverse=True):
  if re.search(r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])", low):
   return nm
 for pat in (r"\[([^\]]{2,20})\]",
r"(?:your|use|enter)\s+([A-Za-z][A-Za-z0-9]{1,15})\s+(?:verification|confirmation|security|login|log-in|code|otp|pin)",
r"^\W*([A-Za-z][A-Za-z0-9]{1,15})\s+(?:verification|confirmation|security|login|code|otp)",
r"([A-Za-z][A-Za-z0-9]{1,15})\s+is your"):
  m = re.search(pat, sms or "", re.I)
  if m and not m.group(1).strip().isdigit() and m.group(1).strip().lower() not in ("your", "the", "this", "verification", "security", "login", "code", "otp", "one", "sms"):
   return m.group(1).strip().upper()
 return "OTHER"
async def _ziq(update, uid):
 await _RT(update,tr(uid, "menu_prompt"), parse_mode="Markdown", reply_markup=_ze(uid))
async def _zoa(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 try:
  otps = await _zeq() or []
 except Exception:
  otps = []
 known = {}
 for svc in _zi():
  for rng in svc.get("ranges", []):
   pre = re.sub(r"\D", "", re.sub(r"[xX]+$", "", str(rng)))
   if pre:
    known[pre] = str(rng)
 prefixes = sorted(known, key=len, reverse=True)
 platforms = {}
 for o in otps:
  num = _zn(o.get("number", ""))
  if not num:
   continue
  rng = next((known[pre] for pre in prefixes if num.startswith(pre)), None)
  if not rng:
   rng = (num[:-3] if len(num) > 3 else num) + "XXX"
  sms = o.get("message") or o.get("otp") or o.get("sms") or ""
  name = _zn1(o, sms)
  pr = platforms.setdefault(name, {})
  pr[rng] = pr.get(rng, 0) + 1
 ordered = sorted(platforms.items(), key=lambda x: (x[0] == "OTHER", -sum(x[1].values())))[:10]
 _plat_emoji = {"WHATSAPP": "☏", "FACEBOOK": "•", "INSTAGRAM": "•", "TIKTOK": "•",
"TELEGRAM": "✈️", "GOOGLE": "⌕", "IMO": "✆", "TWITTER": "•", "DISCORD": "•",
"VIBER": "✆", "SIGNAL": "▲", "SNAPCHAT": "•", "AMAZON": "•", "APPLE": "•",
"MICROSOFT": "•", "PAYPAL": "৳", "BINANCE": "•", "UBER": "•", "NETFLIX": "•",
"SPOTIFY": "•", "PUBG": "•", "FREE FIRE": "✦", "TINDER": "•", "REDDIT": "•"}
 if not ordered:
  msg = (
"<b>≋ TRAFFIC</b>\n"
"━━━━━━━━━━━━━━━━━━━━\n\n"
"▲ No traffic data available right now.\n"
)
 else:
  nums = ["•", "•", "•", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "•"]
  total_all = sum(sum(r.values()) for _, r in ordered)
  head = (
"<b>≋ LIVE RANGE TRAFFIC ≋</b>\n"
f"≋ <i>Top 3 ranges of each platform</i>\n"
f"✦ <b>Total: {total_all} OTP</b> · ◷ <i>Last 1 Hour</i>\n"
"━━━━━━━━━━━━━━━━━━━━\n\n"
)
  foot = (
"━━━━━━━━━━━━━━━━━━━━\n"
"≋ <i>Updated in real-time</i>"
)
  blocks = []
  for idx, (name, rngs) in enumerate(ordered):
   top3 = sorted(rngs.items(), key=lambda x: x[1], reverse=True)[:3]
   best = top3[0][1]
   total = sum(rngs.values())
   p_emoji = _plat_emoji.get(str(name).upper(), "•")
   lines = []
   for rng, count in top3:
    flag, _cname = _zo(re.sub(r"\D", "", re.sub(r"[xX]+$", "", rng)))
    filled = max(1, round(5 * count / best))
    bar = "▰" * filled + "▱" * (5 - filled)
    lines.append(f"  {flag} <code>{html.escape(rng)}</code> → <b>{count}</b> OTP {bar}")
   blocks.append(
f"{nums[idx]} {p_emoji} <b>{html.escape(str(name))}</b>  ✦ {total} OTP\n"
+ "\n".join(lines) + "\n"
)
  while len(blocks) > 1 and len(head) + sum(len(b_) for b_ in blocks) + len(foot) > 3900:
   blocks.pop()
  msg = head + "".join(blocks) + foot
 _rec = _zrec_pins() + _zrec_text()
 if len(_rec) + len(msg) <= 4000:
  msg = _rec + msg
 else:
  await _RT(update,_rec, parse_mode=_PH)
 await _RT(update,msg, parse_mode=_PH, reply_markup=_ze(uid))
def _zm4(secret_key):
 try:
  clean_secret = secret_key.replace(" ", "").strip()
  totp = pyotp.TOTP(clean_secret)
  otp = totp.now()
  return otp, clean_secret
 except:
  return None, None
async def _zqs(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 _UD(context)["mode"] = "get_2fa"
 await _RT(update,
"▲ <b>GET 2FA CODE</b> ▲\n\n"
"<blockquote>• ENTER YOUR 2FA SECRET KEY:</blockquote>",
parse_mode=_PH
)
async def _zoj(update, context):
 uid = update.effective_user.id
 secret_key = update.message.text.strip()
 _UD(context)["mode"] = None
 otp_code, clean_key = _zm4(secret_key)
 if otp_code is None:
  await _RT(update,
"▲ <b>INVALID 2FA SECRET KEY</b>\n\n▲ Please send a valid base32 key.",
parse_mode=_PH,
reply_markup=_ze(uid)
)
  return
 now = datetime.now()
 final_msg = (
"• <b>2FA CODE GENERATED!</b>\n\n"
f"<blockquote>• KEY: <code>{clean_key}</code></blockquote>\n"
f"<blockquote>✎ CODE: <code>{otp_code}</code></blockquote>\n"
f"<blockquote>◷ EXPIRES IN: 30 SECONDS</blockquote>\n"
f"• {now.strftime('%d %B, %Y')} | {now.strftime('%I:%M %p')}"
)
 await _RT(update,final_msg, parse_mode=_PH)
_zmp = 11
_zq7 = 10
_zry = 3
_zkt = {}
def _zru(sid, text_tail, data, style):
 key = str(sid).strip().upper()
 for word, eid in _zkt.items():
  if word in key and eid:
   try:
    return InlineKeyboardButton(text_tail, callback_data=data, style=style, icon_custom_emoji_id=eid)
   except TypeError:
    break
 return InlineKeyboardButton(f"{_zhm(sid)} {text_tail}", callback_data=data, style=style)
def _zbw(sid):
 _al = _zhn(sid)
 if _al:
  return _al
 name = str(sid).strip().upper()
 if name.isdigit():
  name = "+" + name
  return name[:8] + "…" if len(name) > 8 else name
 if len(name) > _zmp:
  name = name[:_zmp - 1] + "…"
 return name
_zq9 = "✨"
def _zhm(sid):
 return _zicon_resolve(sid)
def _zpu(count):
 if count >= _zq7:
  return "success"
 if count >= _zry:
  return "primary"
 return "danger"
_zbt = {1: "V1 · Classic", 2: "V2 · Icons", 3: "V3 · Bars", 4: "V4 · Premium",
5: "V5 · Neon", 6: "V6 · Full List", 7: "V7 · Compact", 8: "V8 · Rainbow",
9: "V9 · Top Rank", 10: "V10 · Royal"}
_zcf = 4
def _zv():
 try:
  v = int(_zc(_za).get("service_design", _zcf))
 except (TypeError, ValueError):
  v = _zcf
 return v if v in _zbt else _zcf
def _zgc(v):
 settings = _zc(_za)
 settings["service_design"] = int(v)
 _zf(settings, _za)
_z6 = [1, 2, 3, 4, 5, 6]
def _za3(sid):
 try:
  m = _zc(_za).get("service_counts") or {}
  n = int(m.get(str(sid), 1))
 except (TypeError, ValueError, AttributeError):
  n = 1
 if n > _z6[-1]:
  n = _z6[-1]
 return n if n in _z6 else 1
def _zmx(sid, n):
 n = int(n)
 if n not in _z6:
  n = 1
 settings = _zc(_za)
 m = settings.get("service_counts")
 if not isinstance(m, dict):
  m = {}
 m[str(sid)] = n
 settings["service_counts"] = m
 _zf(settings, _za)
_zhx = 20
def _zlg():
 try:
  m = _zc(_za).get("service_aliases") or {}
  return m if isinstance(m, dict) else {}
 except Exception:
  return {}
def _zhn(sid):
 a = _zlg().get(str(sid))
 return a if isinstance(a, str) and a.strip() else None

def _zicon_map():
 try:
  m = _zc(_za).get("service_icons") or {}
  return m if isinstance(m, dict) else {}
 except Exception:
  return {}

def _zicon_get(sid):
 """Any emoji/text icon set by admin for this service."""
 m = _zicon_map()
 k = str(sid).strip().upper()
 v = m.get(k) or m.get(str(sid).strip())
 if isinstance(v, str) and v.strip():
  return v.strip()[:8]
 # also try short aliases
 for a, b in (("FACEBOOK", "FB"), ("INSTAGRAM", "IG"), ("WHATSAPP", "WA"), ("TELEGRAM", "TG")):
  if k == a and m.get(b):
   return str(m[b]).strip()[:8]
  if k == b and m.get(a):
   return str(m[a]).strip()[:8]
 return None

def _zicon_set(sid, icon):
 settings = _zc(_za)
 m = settings.get("service_icons")
 if not isinstance(m, dict):
  m = {}
 k = str(sid).strip().upper()
 icon = (icon or "").strip()
 if icon:
  m[k] = icon[:8]
 else:
  m.pop(k, None)
 settings["service_icons"] = m
 _zf(settings, _za)

def _zicon_resolve(sid):
 """Order: admin custom emoji/text → first letter icon → map → sparkles."""
 c = _zicon_get(sid)
 if c:
  return c
 name = str(sid).strip().upper()
 if name in _zjz:
  return _zjz[name]
 key2 = name.replace(" ", "")
 if key2 in _zjz:
  return _zjz[key2]
 return _zletter_icon(sid)
def _zpv(sid):
 return _zhn(sid) or str(sid)
def _zhb(sid, name):
 settings = _zc(_za)
 m = settings.get("service_aliases")
 if not isinstance(m, dict):
  m = {}
 name = (name or "").strip()
 if name:
  m[str(sid)] = name[:_zhx]
 else:
  m.pop(str(sid), None)
 settings["service_aliases"] = m
 _zf(settings, _za)
def _zje():
 settings = _zc(_za)
 settings["service_aliases"] = {}
 _zf(settings, _za)
def _zd5(services):
 buttons = []
 for i, svc in enumerate(services):
  sid = svc.get("sid", f"Service {i+1}")
  al = _zhn(sid)
  txt = f"✎ {sid} → {al}" if al else f"✎ {sid}"
  buttons.append(InlineKeyboardButton(txt[:40], callback_data=f"svcren_{i}", style=("success" if al else "primary")))
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.append([InlineKeyboardButton("• RESET ALL NAMES", callback_data="svcrenall_reset", style="danger")])
 rows.append([InlineKeyboardButton("▲ BACK", callback_data="svccnt_back", style="danger")])
 return rows
def _zoz(key, default):
 try:
  v = int(_zc(_za).get(key, default))
 except (TypeError, ValueError, AttributeError):
  v = default
 return v if v in (1, 2) else default
def _zif(key, v):
 st = _zc(_za)
 st[key] = int(v)
 _zf(st, _za)
def _zav():
 return _zoz("service_cols", 2)
def _ze2():
 return _zoz("country_cols", 2)
def _chunk(btns, n):
 n = max(1, int(n))
 return [btns[i:i + n] for i in range(0, len(btns), n)]
def _zfn():
 return _zq("flag_anim", True)
def _zi1(sids, n):
 n = int(n)
 if n not in _z6:
  return
 st = _zc(_za)
 m = st.get("service_counts")
 if not isinstance(m, dict):
  m = {}
 for sid in sids:
  m[str(sid)] = n
 st["service_counts"] = m
 _zf(st, _za)
def _zgi(on):
 for key, _l, _s, _d in _zke:
  _zl(key, bool(on))
def _zor(full):
 for key, _l, _s, _d in _zke:
  _zl("size_full_" + key, bool(full))
def _zeg(services):
 buttons = []
 for i, svc in enumerate(services):
  sid = svc.get("sid", f"Service {i+1}")
  buttons.append(InlineKeyboardButton(f"{_zhm(sid)} {sid}: {_za3(sid)}",
callback_data=f"svccnt_{i}", style="primary"))
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 all_btns = [InlineKeyboardButton(f"✦ ALL = {n}", callback_data=f"svccntall_{n}", style="success")
for n in _z6]
 rows = [all_btns[:3], all_btns[3:]] + rows
 rows.append([InlineKeyboardButton("▲ BACK", callback_data="svccnt_back", style="danger")])
 return rows
def _zcd(idx, sid):
 cur = _za3(sid)
 btns = [InlineKeyboardButton((f"• {n}" if n == cur else str(n)),
callback_data=f"svccntset_{idx}_{n}",
style=("success" if n == cur else "primary"))
for n in _z6]
 rows = [btns[:3], btns[3:]]
 rows.append([InlineKeyboardButton("← Prev", callback_data=f"svccntnav_{idx - 1}", style="primary"),
InlineKeyboardButton("Next →", callback_data=f"svccntnav_{idx + 1}", style="primary")])
 rows.append([InlineKeyboardButton("▲ BACK", callback_data="svccnt_menu", style="danger")])
 return rows
def _zcl(nums, flag, sid, stripped=False):
 if _zv() in _zd8:
  return _zdo(nums, flag, sid, stripped, _zv())
 if _zv() == 4:
  return _zbm(nums, flag, sid, stripped)
 rows = []
 num_btns = []
 if sid:
  rows.append([InlineKeyboardButton(f"{_zhm(sid)} {sid}", callback_data="noop_svc", style="primary")])
 for num in nums:
  shown = _zkc(num, stripped)
  label = f"{_zshort(num, flag)} {shown}".strip()
  if CopyTextButton is not None:
   copy_btn = InlineKeyboardButton(label, copy_text=CopyTextButton(text=shown), style="success")
  else:
   copy_btn = InlineKeyboardButton(label, callback_data=f"copy_text_{shown}", style="success")
  num_btns.append(copy_btn)
 rows += _chunk(num_btns, 1)
 new_btn = InlineKeyboardButton("• NEW NUMBERS", callback_data="same_range", style="success")
 rows.append([new_btn, _zrl(nums, flag, sid, stripped)[0]])
 rows.append([InlineKeyboardButton("⛩️️ CHANGE COUNTRY", callback_data="change_country", style="primary"),
InlineKeyboardButton("✕ Close", callback_data="pe_close", style="danger")])
 return InlineKeyboardMarkup(rows)
_ziy = "✆ <b>GET NUMBER</b>"
_zbo = "✦ <b>Choose a platform</b>\n<i>Tap a service below to get your number •</i>"
_zc8 = "⛩️️ <b>দেশ</b> সিলেক্ট করুন ✎"
def _zq2():
 v = _zv()
 if v == 2:
  return "\n<i>• Many  • Medium  ▲ Few</i>"
 if v == 4:
  return ""
 if v == 3:
  return "\n<i>▰▰▰ stock level  ·  • Many  • Medium  ▲ Few</i>"
 return ""
_zo5 = ["danger", "primary", "success", "danger", "primary", "success",
"danger", "primary", "success", "danger", "primary", "success"]
def _zfy(services):
 buttons = []
 for i, svc in enumerate(services):
  sid = svc.get("sid", f"Service {i+1}")
  label = f"{_zpv(sid)} ({len(svc.get('ranges', []))})"
  buttons.append(_zru(sid, label, f"svc_{i}", _zo5[i % len(_zo5)]))
 rows = _chunk(buttons, _zav())
 rows.append([InlineKeyboardButton("✎ কাস্টম রেঞ্জ দিন", callback_data="custom_range", style="danger")])
 return InlineKeyboardMarkup(rows)

_LETTER_ICON = {
"A": "🅰", "B": "🅱", "C": "🅲", "D": "🅳", "E": "🅴", "F": "🅵",
"G": "🅶", "H": "🅷", "I": "🅸", "J": "🅹", "K": "🅺", "L": "🅻",
"M": "🅼", "N": "🅽", "O": "🅾", "P": "🅿", "Q": "🆀", "R": "🆁",
"S": "🆂", "T": "🆃", "U": "🆄", "V": "🆅", "W": "🆆", "X": "🆇",
"Y": "🆈", "Z": "🆉",
}
_zjz = {
"WHATSAPP": "🆆", "INSTAGRAM": "🅸", "TIKTOK": "🆃", "IMO": "🅸", "FACEBOOK": "🅵",
"TELEGRAM": "🆃", "GOOGLE": "🅶", "GMAIL": "🅶", "PAYPAL": "🅿", "META": "🅼", "META AI": "🅼",
"XING": "🆇", "TWITTER": "🆇", "TWITTER / X": "🆇", "X": "🆇", "SNAPCHAT": "🆂",
"DISCORD": "🅳", "VIBER": "🆅", "LINKEDIN": "🅻", "AMAZON": "🅰", "APPLE": "🅰",
"MICROSOFT": "🅼", "LINE": "🅻", "WECHAT": "🆆", "TWITCH": "🆃", "OTHER / ANY": "🅾",
"OTHER": "🅾", "ANY": "🅰", "FB": "🅵", "IG": "🅸", "WA": "🆆", "TG": "🆃",
}

def _zletter_icon(sid):
 """Service first letter as squared icon emoji (F→🅵, G→🅶 ...)."""
 name = str(sid or "").strip().upper()
 # strip leading non-letters
 for ch in name:
  if "A" <= ch <= "Z":
   return _LETTER_ICON.get(ch, "✦")
 return "✦"

def _zot(sid, data, style):
 name = str(sid).strip().upper()
 if name.isdigit():
  name = "+" + name
 _al = _zhn(sid)
 if _al:
  name = _al
 eid = _zjc(sid)
 if eid:
  return InlineKeyboardButton(name, callback_data=data, style=style, icon_custom_emoji_id=eid)
 icon = _zicon_resolve(sid)
 return InlineKeyboardButton(f"{icon} {name}", callback_data=data, style=style)
def _zfv(services):
 items = [(i, svc.get("sid", f"Service {i+1}"), len(svc.get("ranges", [])))
for i, svc in enumerate(services)]
 items.sort(key=lambda t: -t[2])
 rows = _chunk([_zot(sid, f"svc_{i}", "primary") for i, sid, _c in items], _zav())
 rows.append([InlineKeyboardButton("✎ Custom Range", callback_data="custom_range", style="primary")])
 rows.append([InlineKeyboardButton("✕ Close", callback_data="pe_close", style="danger")])
 return InlineKeyboardMarkup(rows)
def _zbm(nums, flag, sid, stripped=False):
 rows = []
 num_btns = []
 if sid:
  rows.append([_zot(sid, "noop_svc", "success")])
 for num in nums:
  shown = _zkc(num, stripped)
  label = f"{_zshort(num, flag)} {shown}".strip()
  if CopyTextButton is not None:
   btn = InlineKeyboardButton(label, copy_text=CopyTextButton(text=shown), style="primary")
  else:
   btn = InlineKeyboardButton(label, callback_data=f"copy_text_{shown}", style="primary")
  num_btns.append(btn)
 rows += _chunk(num_btns, 1)
 rows.append([InlineKeyboardButton("• Change Number", callback_data="same_range", style="danger"),
_zrl(nums, flag, sid, stripped)[0]])
 rows.append([InlineKeyboardButton("⛩️️ CHANGE COUNTRY", callback_data="change_country", style="primary"),
InlineKeyboardButton("✕ Close", callback_data="pe_close", style="danger")])
 return InlineKeyboardMarkup(rows)
def _ze4():
 v = _zv()
 if v == 4:
  return _zbo
 if v in _zd8:
  return _zd8[v] + "\n\n" + _zbo
 return _ziy + "\n\n" + _zbo + _zq2()
_ziw = 9
def _zqv(sid):
 name = _zbw(sid)
 return name if len(name) <= _ziw else name[:_ziw - 1] + "…"
def _zfw(services):
 items = [(i, svc.get("sid", f"Service {i+1}"), len(svc.get("ranges", [])))
for i, svc in enumerate(services)]
 items.sort(key=lambda t: -t[2])
 buttons = []
 for i, sid, count in items:
  filled = 0 if count <= 0 else (3 if count >= _zq7 else 2 if count >= _zry else 1)
  bar = "▰" * filled + "▱" * (3 - filled)
  buttons.append(InlineKeyboardButton(f"{_zqv(sid)} {bar} {count}",
callback_data=f"svc_{i}", style=_zpu(count)))
 rows = _chunk(buttons, _zav())
 rows.append([InlineKeyboardButton("✎ কাস্টম রেঞ্জ দিন", callback_data="custom_range", style="danger")])
 return InlineKeyboardMarkup(rows)
_zd8 = {
5: "➤ <b>GET YOUR NUMBER</b>",
6: "▦ <b>SERVICE LIST</b>",
7: "• <b>QUICK PICK</b>",
8: "• <b>RAINBOW NUMBERS</b>",
9: "• <b>TOP SERVICES</b>",
10: "• <b>ROYAL NUMBER CLUB</b> •",
}
_zlv = {
5: ("✦ {n} ✦", "success", "✦ Next Number", "primary", "success"),
6: ("{n}  ▦", "primary", "• Change Number", "success", "primary"),
7: ("{n}", "primary", "• Change", "primary", "primary"),
8: ("{n}", None, "• Change Number", "danger", "success"),
9: ("{rank} {n}", "success", "• New Number", "primary", "primary"),
10: ("◆ {n} ◆", "primary", "• New Number", "success", "danger"),
}
def _zjn(sid):
 return str(_zhn(sid) or sid).strip().upper()
def _v_btn(sid, text, data, style):
 eid = _zjc(sid)
 if eid:
  return InlineKeyboardButton(text, callback_data=data, style=style, icon_custom_emoji_id=eid)
 return InlineKeyboardButton(f"{_zicon_resolve(sid)} {text}", callback_data=data, style=style)
def _zf9(services, v):
 items = [(i, svc.get("sid", f"Service {i+1}"), len(svc.get("ranges", [])))
for i, svc in enumerate(services)]
 items.sort(key=lambda t: -t[2])
 cols = _zav()
 if v == 5:
  btns = [_v_btn(sid, f"{_zjn(sid)} ✦", f"svc_{i}", ("success", "primary")[(n // cols + n % cols) % 2])
for n, (i, sid, _c) in enumerate(items)]
  rows = _chunk(btns, cols)
 elif v == 6:
  rows = [[_v_btn(sid, f"{_zjn(sid)}  ›  {c}", f"svc_{i}", "primary")] for i, sid, c in items]
 elif v == 7:
  rows = _chunk([_v_btn(sid, _zbw(sid), f"svc_{i}", "primary") for i, sid, _c in items], 3)
 elif v == 8:
  btns = [_v_btn(sid, _zjn(sid), f"svc_{i}", ("danger", "success", "primary")[(n // cols) % 3])
for n, (i, sid, _c) in enumerate(items)]
  rows = _chunk(btns, cols)
 elif v == 9:
  rows = []
  if items:
   i, sid, c = items[0]
   rows.append([_v_btn(sid, f"• {_zjn(sid)} · {c}", f"svc_{i}", "success")])
   second = [_v_btn(s_, f"{m} {_zbw(s_)}", f"svc_{j}", "primary")
for m, (j, s_, _n) in zip(("•", "•"), items[1:3])]
   if second:
    rows.append(second)
   rows += _chunk([_v_btn(s_, _zjn(s_), f"svc_{j}", "primary") for j, s_, _n in items[3:]], cols)
 else:
  rows = [[InlineKeyboardButton("• VIP SERVICES •", callback_data="noop_svc", style="danger")]]
  if items:
   i, sid, _c = items[0]
   rows.append([_v_btn(sid, f"◆ {_zjn(sid)} ◆", f"svc_{i}", "success")])
   rows += _chunk([_v_btn(s_, f"◆ {_zbw(s_)}", f"svc_{j}", "primary") for j, s_, _n in items[1:]], cols)
 rows.append([InlineKeyboardButton("✎ Custom Range", callback_data="custom_range",
style="success" if v in (5, 10) else "primary")])
 rows.append([InlineKeyboardButton("✕ Close", callback_data="pe_close", style="danger")])
 return InlineKeyboardMarkup(rows)
def _zdo(nums, flag, sid, stripped, v):
 label_t, num_style, change_t, change_style, grp_style = _zlv[v]
 rows = []
 if sid:
  title = f"• {_zjn(sid)} •" if v == 10 else _zjn(sid)
  rows.append([_v_btn(sid, title, "noop_svc", "danger" if v in (8, 10) else "success")])
 num_btns = []
 for n, num in enumerate(nums):
  shown = _zkc(num, stripped)
  rank = ("•", "•", "•")[n] if n < 3 else "•"
  label = f"{_zshort(num, flag)} {label_t.format(n=shown, rank=rank)}".strip()
  kw = {"style": num_style or ("success", "primary", "danger")[n % 3]}
  if CopyTextButton is not None:
   kw["copy_text"] = CopyTextButton(text=shown)
  else:
   kw["callback_data"] = f"copy_text_{shown}"
  num_btns.append(InlineKeyboardButton(label, **kw))
 rows += _chunk(num_btns, 1)
 cc_btn = _zrl(nums, flag, sid, stripped)[0]
 change = InlineKeyboardButton(change_t, callback_data="same_range", style=change_style)
 rows.append([change, cc_btn])
 rows.append([InlineKeyboardButton("⛩️️ CHANGE COUNTRY", callback_data="change_country", style="primary"),
InlineKeyboardButton("✕ Close", callback_data="pe_close", style="danger")])
 return InlineKeyboardMarkup(rows)
# অক্ষরের আনুমানিক চওড়া (ছোট-বড় করে লাইন সোজা করতে)
_AL_W = {"I": .27, "J": .45, "L": .45, "M": .72, "W": .78, "T": .48, "F": .46, " ": .25, "/": .38}
def _al_width(name):
 words = str(name).split()
 w = .25 * max(0, len(words) - 1)
 for word in words:
  for n, ch in enumerate(word.upper()):
   # প্রথম অক্ষর বড়, বাকিগুলো ছোট ক্যাপ
   w += _AL_W.get(ch, .54) * (1.18 if n == 0 else 1.0)
 return w
def _al_pads(names):
 widths = [_al_width(n) for n in names]
 top = max(widths, default=0)
 return [round((top - w) / .2) for w in widths]
def _zsvc_kb_clean(services):
 sids = [svc.get("sid", f"Service {i+1}") for i, svc in enumerate(services)]
 names = [_zbw(sid) for sid in sids]
 btns = []
 for i, (sid, name, pad) in enumerate(zip(sids, names, _al_pads(names))):
  icon = _zicon_resolve(sid)
  # custom icon as text; premium custom emoji if mapped
  eid = _zjc(sid)
  if eid:
   btns.append(InlineKeyboardButton(f"{name}\u2063\u2800", callback_data=f"svc_{i}", style="primary", al_pad=pad, icon_custom_emoji_id=eid))
  else:
   btns.append(InlineKeyboardButton(f"{icon} {name}\u2063\u2800", callback_data=f"svc_{i}", style="primary", al_pad=pad))
 rows = _chunk(btns, 2)
 rows.append([InlineKeyboardButton("🎨 কাস্টম রেঞ্জ দিন", callback_data="custom_range", style="danger")])
 return InlineKeyboardMarkup(rows)
def _zby(services):
 return _zsvc_kb_clean(services)
def _zby_old(services):
 v = _zv()
 if v in _zd8:
  return _zf9(services, v)
 if v == 4:
  return _zfv(services)
 if v == 3:
  return _zfw(services)
 if v == 2:
  return _zfx(services)
 return _zfy(services)
def _zfx(services):
 items = []
 for i, svc in enumerate(services):
  sid = svc.get("sid", f"Service {i+1}")
  items.append((i, sid, len(svc.get("ranges", []))))
 items.sort(key=lambda t: -t[2])
 buttons = [
_zru(sid, f"{_zbw(sid)} · {count}", f"svc_{i}", _zpu(count))
for i, sid, count in items
]
 rows = _chunk(buttons, _zav())
 rows.append([InlineKeyboardButton("✎ কাস্টম রেঞ্জ দিন", callback_data="custom_range", style="danger")])
 return InlineKeyboardMarkup(rows)
_zsp = "\u2800"
_zrr = ["primary", "success", "danger"]
_zhv = {}
_zj1 = set()
_zrq = ("•", "•", "•")
def _zr6(v, n, flag, cname, tail, pad):
 if v == 5:
  return f"✦ {flag} {cname}{tail}{pad}"
 if v == 6:
  return f"{flag} {cname}  ›{tail}"
 if v == 7:
  return f"{flag} {cname}{tail}"
 if v == 8:
  return f"{flag} {cname}{tail}{pad}"
 if v == 9:
  return f"{_zrq[n] if n < 3 else '•'} {flag} {cname}{tail}"
 if v == 10:
  return f"◆ {flag} {cname}{tail} ◆"
 if v == 3:
  return f"{flag} {cname} ▰▰▰{tail}"
 if v == 2:
  return f"⊕ {flag} {cname}{tail}{pad}"
 return f"{flag} {cname}{tail}{pad}"
def _zr7(v, n, phase):
 ph = phase or 0
 if v == 5:
  return ("success", "primary")[(n + ph) % 2]
 if v == 8:
  return ("danger", "success", "primary")[(n // 2 + ph) % 3]
 if v == 9:
  return "success" if n == 0 else "primary"
 if v == 10:
  return "success" if (n + ph) % 5 == 0 else "primary"
 if v in (6, 7):
  return "primary"
 return _zrr[(n + ph) % 3]
def _zsd(v):
 if v == 6:
  return 1
 if v == 7:
  return 3
 return _ze2()
def _zan(ranges, service_idx, sid=None, phase=None):
 allowed = _zbi(sid) if sid else None
 btns, seen = [], set()
 items = []
 # build country list
 for i, r in enumerate(ranges):
  if len(items) >= 40:
   break
  prefix = re.sub(r'[xX]+$', '', str(r)).strip()
  prefix_clean = re.sub(r'\D', '', prefix)
  flag, cname, cc = _zo(prefix_clean, True)
  if allowed is not None and cc not in allowed:
   continue
  if cc in seen:
   continue
  seen.add(cc)
  name = _zsr_name(sid, cc) or str(cname).upper()
  rate = _zsr_show(sid, cc)
  items.append((i, flag, name, rate, cc, str(cname)))
 # rank by OTP hits when possible
 try:
  rank_map = {}
  for j, (flag, short, n, full) in enumerate(_zhit_rank(sid, 40)):
   rank_map[full.upper()] = j
   rank_map[short.upper()] = j
  items.sort(key=lambda t: rank_map.get(str(t[2]).upper(), rank_map.get(str(t[5]).upper(), 999)))
 except Exception:
  pass
 # compact colorful buttons: 2 per row like FRD
 for (i, flag, name, rate, cc, cname) in items:
  # short label: flag + ISO/short name
  iso = ""
  try:
   for k, v in _zq5().items():
    if str(v[2]).upper() == str(cc).upper() or v[1].upper() == str(cname).upper():
     iso = v[2]
     break
  except Exception:
   pass
  label = f"{flag} {iso or str(name)[:10]}"
  btns.append(InlineKeyboardButton(label, callback_data=f"rng_{i}", style="success"))
 rows = []
 row = []
 for b in btns:
  row.append(b)
  if len(row) == 2:
   rows.append(row)
   row = []
 if row:
  rows.append(row)
 if not btns:
  rows.append([InlineKeyboardButton("ℹ️ এখন কোনো দেশ চালু নেই", callback_data="noop_svc", style="primary")])
 rows.append([InlineKeyboardButton("⬅️ BACK", callback_data="back_services", style="danger")])
 return InlineKeyboardMarkup(rows)

async def _zq4(bot, chat_id, msg_id, ranges, idx, sid, frames=10, delay=1.1):
 key = (chat_id, msg_id)
 token = object()
 _zhv[key] = token
 try:
  for ph in range(1, frames + 1):
   await asyncio.sleep(delay)
   if _zhv.get(key) is not token:
    return
   try:
    await bot.edit_message_reply_markup(chat_id=chat_id, message_id=msg_id,
reply_markup=_zan(ranges, idx, sid, phase=ph))
   except Exception as e:
    if "not modified" in str(e).lower():
     continue
    return
  await asyncio.sleep(delay)
  if _zhv.get(key) is token:
   try:
    await bot.edit_message_reply_markup(chat_id=chat_id, message_id=msg_id,
reply_markup=_zan(ranges, idx, sid))
   except Exception:
    pass
 finally:
  if _zhv.get(key) is token:
   _zhv.pop(key, None)
def _zfc(query, context, ranges, idx, sid):
 try:
  if not _zfn() or query.message is None:
   return
  t = asyncio.create_task(_zq4(context.bot, query.message.chat_id, query.message.message_id, ranges, idx, sid))
  _zj1.add(t)
  t.add_done_callback(_zj1.discard)
 except Exception as e:
  print(f"[flag anim] {e}")
async def _zgb(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 await _zt()
 services = _zi()
 disabled = _zbh()
 services = [s for s in services if s.get("sid") not in disabled and s.get("enabled", True)]
 if not services:
  await _RT(update,
"▲ <b>No service available</b>\n◷ Please try again in a moment.\n"
"Admin: Settings → Services থেকে সার্ভিস অ্যাড/অন করুন।",
parse_mode=_PH,
reply_markup=_ze(uid)
)
  return
 _UD(context)["la_services"] = services
 keyboard = _zby(services)
 await _RT(update,
_ze4(),
parse_mode=_PH,
reply_markup=keyboard
)
_GRP_ALLOWED = ("FACEBOOK", "INSTAGRAM", "WHATSAPP")
_grp_dups = {}
def _grp_dup(service, otp):
 otp = str(otp or "").strip()
 if not otp or otp == "N/A":
  return False
 now = time.time()
 svc = str(service or "").upper()
 if any(x in svc for x in ("FACEBOOK", "FB", "INSTAGRAM", "INSTA", "WHATSAPP", "WA")):
  _win = 45
 else:
  _win = 90
 if len(_grp_dups) > 8000:
  for _k in [k for k, v in _grp_dups.items() if now - v > 120]:
   _grp_dups.pop(_k, None)
 key = (re.sub(r"[^A-Z]", "", svc)[:6], otp)
 if now - _grp_dups.get(key, 0) < _win:
  return True
 _grp_dups[key] = now
 return False
_grp_seen = {}
def _grp_allowed(service_name):
 return bool(str(service_name or "").strip())
def _zrec_add(digits, service, otp):
 if not digits:
  return
 try:
  now = time.time()
  rows = [r for r in _zs("svc_hits", {}).get("rows", []) if now - r[0] < 86400]
  key = f"{digits}:{otp}"
  if any(r[3] == key for r in rows):
   return
  rows.append([now, str(service).upper(), _zo(digits)[0] + " " + _zo(digits)[1], key])
  _zf({"rows": rows[-3000:]}, "svc_hits")
 except Exception as e:
  print(f"[recommend] {e}")
async def _zrec_cmd(update, context):
 if not is_admin(update.effective_user.id):
  return
 args = list(context.args or [])
 codes, name = [], []
 for a in args:
  for part in a.split(","):
   d = re.sub(r"[xX+]", "", part.strip())
   if d.isdigit():
    codes.append(d)
   elif part.strip() and part.strip() != "-":
    name.append(part.strip())
 name = " ".join(name).upper()
 if not name or (not codes and "-" not in args):
  await update.effective_message.reply_text("লিখুন: /rec Meta 221 998 258\nমুছতে: /rec Meta -")
  return
 pins = dict(_zs("svc_pins", {}))
 bad = [c for c in codes if not _zo(c, with_prefix=True)]
 codes = [c for c in codes if c not in bad]
 if codes:
  pins[name] = codes
 elif "-" in args:
  pins.pop(name, None)
 _zf(pins, "svc_pins")
 msg = _zrec_pins() or "তালিকা খালি"
 if bad:
  msg += "\nভুল কোড: " + ", ".join(bad)
 await update.effective_message.reply_text(msg, parse_mode="HTML")
def _zrec_pins():
 out = []
 for name, codes in _zs("svc_pins", {}).items():
  out.append(f"\n<b>{html.escape(name)}</b>")
  for c in codes:
   flag, country = _zo(c)
   out.append(f"  {flag} {html.escape(country)} — <code>{c}XXX</code>")
 return "• <b>রিকমেন্ডেড দেশ</b>" + "\n".join([""] + out) + "\n\n" if out else ""
def _zrec_text():
 now = time.time()
 found = {}
 for r in _zs("svc_hits", {}).get("rows", []):
  if now - r[0] < 86400:
   c = found.setdefault(r[1], {})
   c[r[2]] = c.get(r[2], 0) + 1
 if not found:
  return "• <b>AI সাজেশন</b>\n<i>এখনো যথেষ্ট তথ্য নেই। OTP আসা শুরু হলে এখানে দেখাবে।</i>\n\n"
 out = ["• <b>AI সাজেশন — কোথায় কাজ হচ্ছে</b> (শেষ ২৪ ঘণ্টা)"]
 for name, c in sorted(found.items(), key=lambda x: -sum(x[1].values()))[:8]:
  out.append(f"\n<b>{html.escape(name)}</b>")
  for country, n in sorted(c.items(), key=lambda x: -x[1])[:3]:
   mark = "✦ স্ট্রং" if n >= 5 else "✓"
   out.append(f"  {html.escape(country)} — {n} OTP {mark}")
 return "\n".join(out) + "\n\n"

def _zhit_rank(sid, limit=6):
 """Return [(flag, iso_or_name, count), ...] ranked by OTP hits for service in last 24h."""
 now = time.time()
 counts = {}
 sid_u = str(sid or "").strip().upper()
 for r in _zs("svc_hits", {}).get("rows", []):
  try:
   ts, svc, country, _key = r[0], r[1], r[2], r[3]
  except Exception:
   continue
  if now - float(ts) > 86400:
   continue
  if sid_u and str(svc).upper() != sid_u and sid_u not in str(svc).upper():
   continue
  counts[str(country)] = counts.get(str(country), 0) + 1
 ranked = sorted(counts.items(), key=lambda x: -x[1])[:limit]
 out = []
 for country, n in ranked:
  # country is like "🇧🇩 Bangladesh" from _zo
  parts = str(country).split(" ", 1)
  flag = parts[0] if parts else "🌍"
  name = parts[1] if len(parts) > 1 else str(country)
  # short ISO if possible
  iso = ""
  try:
   for k, v in _zq5().items():
    if v[1] == name or name in v[1]:
     iso = v[2]
     break
  except Exception:
   pass
  out.append((flag, iso or name[:8], n, name))
 return out

def _zrank_text(sid):
 rows = _zhit_rank(sid, 6)
 lines = [
f"📊 <b>SELECT A COUNTRY</b>",
f"<b>SERVICE:</b> {html.escape(str(sid).upper())}",
f"<b>COUNTRIES RANKED BY OTP</b>",
 ]
 if not rows:
  lines.append("<i>এখনো যথেষ্ট OTP ডেটা নেই — সব দেশ দেখানো হচ্ছে।</i>")
 else:
  for i, (flag, short, n, _full) in enumerate(rows, 1):
   fire = " 🔥" if i == 1 and n >= 3 else ("" if n < 2 else " ✨")
   lines.append(f"{i}. {flag} <b>{html.escape(str(short))}</b>{fire}")
 return "\n".join(lines)

def _grp_card(num, service_name, otp_code, shown=None):
 """Short-group style OTP card — used for bot OTPs and relay OTPs (same design)."""
 digits = re.sub(r"\D", "", str(num or ""))
 flag, cname = _zo(digits) if digits else ("⊕", "Unknown")
 _zrec_add(digits, service_name, otp_code)
 if shown is None:
  if digits and len(digits) > 8:
   shown = f"{digits[:5]}XXX{digits[-4:]}"
  else:
   shown = digits or str(num or "")
 t = (
f"• <b>OTP RECEIVED</b> •\n\n"
f"{flag} <b>{html.escape(str(cname))}</b>\n\n"
f"◈ <b>Service</b> ⟫ {html.escape(str(service_name).upper())}\n"
f"◈ <b>Number</b> ⟫ <code>{html.escape(str(shown))}</code>\n"
f"◈ <b>Time</b> ⟫ {datetime.now().strftime('%d %b %Y  •  %H:%M:%S')}"
)
 rows = []
 otp_txt = str(otp_code or "").strip()
 if CopyTextButton is not None and otp_txt and otp_txt != "N/A":
  rows.append([InlineKeyboardButton(f"▦ {otp_txt}", copy_text=CopyTextButton(text=otp_txt), style="success")])
 elif otp_txt and otp_txt != "N/A":
  rows.append([InlineKeyboardButton(f"▦ {otp_txt}", callback_data=f"copy_text_{otp_txt}", style="success")])
 rows.extend(_rows([
_zb2("✎ NUMBER", PANEL_BOT_LINK, style="primary"),
_zb2("• CHANNEL", CHANNEL_LINK, style="danger")
]))
 return t, InlineKeyboardMarkup(rows)
async def _grp_forward(app, num, otp_code, service_name):
 t, kb = _grp_card(num, service_name, otp_code)
 await app.bot.send_message(OTP_GROUP_ID, t, parse_mode=_PH, reply_markup=kb)
_zpolled = {}
_zpoll_at = [0.0]
async def _zpoll_active():
 if time.time() - _zpoll_at[0] < 5:
  return []
 _zpoll_at[0] = time.time()
 now = datetime.now()
 todo = [(n, e["request_id"]) for n, e in list(active_numbers.items())
  if time.time() - _zpolled.get(n, 0) >= 10 and e.get("request_id") is not None and e.get("timestamp") and (now - e["timestamp"]).total_seconds() < 1200]
 todo.sort(key=lambda t: _zpolled.get(t[0], 0))
 panels = [x for x in _zd1() if _zis_v4_panel(x)]
 async def one(num, rid):
  _zpolled[num] = time.time()
  for p in panels:
   try:
    obj = await _zeh(p, "otp_poll", {"request_id": rid})
   except Exception:
    continue
   if isinstance(obj, dict) and obj.get("otp"):
    return {"number": num, "otp": obj["otp"], "message": str(obj.get("message") or obj.get("sms") or obj["otp"]), "otp_id": str(rid)}
  return None
 res = await asyncio.gather(*[one(n, r) for n, r in todo[:8]], return_exceptions=True)
 return [r for r in res if isinstance(r, dict)]
_zptask = [None]
def _zpoll_bg():
 t = _zptask[0]
 if t is not None and not t.done():
  return []
 out = []
 if t is not None and not t.cancelled() and t.exception() is None:
  out = t.result()
 _zptask[0] = asyncio.create_task(_zpoll_active())
 return out
async def _zqr(app):
 range_db = _zc(_zee)
 processed_in_session = set()
 while True:
  if len(processed_in_session) > 5000:
   processed_in_session.clear()
  try:
   otps = await _zeq()
   extra = _zpoll_bg()
   if extra:
    otps = (otps or []) + extra
   if otps is not None:
    _first_poll = not _grp_seen.get("_init")
    for otp in otps:
     num = _zn(otp.get("number", ""))
     full_sms = otp.get('message') or otp.get('otp') or otp.get('sms') or "No SMS Content"
     otp_code = _zlj(full_sms)
     if otp_code == "N/A":
      continue
     otp_id = str(otp.get("otp_id", ""))
     sms_key = f"{otp_id}_{otp_code}" if otp_id else f"{num}_{full_sms}"
     if sms_key not in _grp_seen:
      _grp_seen[sms_key] = 1
      if len(_grp_seen) > 20000:
       for _k in list(_grp_seen.keys())[:5000]:
        _grp_seen.pop(_k, None)
      if not _first_poll and num:
       _sv = _ze3(otp, full_sms, active_numbers.get(num), (active_numbers.get(num) or {}).get("uid"))
       if _grp_allowed(_sv) and not _grp_dup(_sv, otp_code):
        try:
         await _grp_forward(app, num, otp_code, _sv)
        except Exception as e:
         print(f"▲ Group Send Fail: {e}")
     if num in active_numbers and sms_key not in processed_in_session:
      details = active_numbers[num]
      credited = await _zej(otp_id or sms_key, details["uid"], otp_code, number=num)
      processed_in_session.add(sms_key)
      try:
       if credited:
        await _zbn(app.bot, details["uid"], num, otp_code)
      except Exception as e:
       print(f"[adv on_otp] error: {e}")
      _zdi(details["uid"], "OTP_RECEIVED", {"number": num, "otp": otp_code, "sms": full_sms})
      num_range_info = range_db.get(num, {}).get("range", "")
      if not num_range_info:
       num_range_info = active_numbers.get(num, {}).get("range", "")
      if not num_range_info and num:
       _d = re.sub(r'\D', '', str(num))
       num_range_info = (_d[:-3] + 'XXX') if len(_d) > 3 else (_d + 'XXX')
      country_flag, country_name = _zo(num)
      service_name = _ze3(otp, full_sms, details, details["uid"])
      clean_num = num.replace('+', '').strip()
      full_number = f"+{clean_num}"
      masked_number = f"+{_zre(clean_num)}"
      safe_full_sms = html.escape(str(full_sms))
      safe_otp_code = html.escape(str(otp_code))
      user_msg = (
f"• <b>OTP RECEIVE SUCCESSFUL</b> •\n\n"
f"<blockquote>⛩️️ RANGE: <code>{num_range_info}</code></blockquote>\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {country_name}</code></blockquote>\n"
f"<blockquote>✎ SERVICE: <code>{service_name}</code></blockquote>\n"
f"<blockquote>✎ আপনার নাম্বার: <code>{full_number}</code></blockquote>\n"
f"<blockquote>• OTP: <code>{safe_otp_code}</code></blockquote>\n\n"
f"<blockquote>• FULL SMS:\n<code>{safe_full_sms}</code></blockquote>\n\n"
f"<b>• ADD BALANCE FOR {_zj7(details['uid'], num):.2f} BDT</b>"
)
      user_markup = None
      if _z4():
       user_msg = _zm6(country_flag, clean_num, otp_code)
       user_markup = _zjg(otp_code)
      user_msg, user_markup = _zg0(details["uid"], clean_num, otp_code, service_name, credited)
      group_msg, group_buttons = _grp_card(clean_num, service_name, otp_code)
      try:
       await app.bot.send_message(details["uid"], user_msg, parse_mode=_PH, reply_markup=user_markup)
      except Exception as e:
       print(f"▲ User Message Send Fail: {e}")
      try:
       if credited:
        _zl8(app.bot, num, service_name, details["uid"])
      except Exception as e:
       print(f"[code_alert] enqueue error: {e}")
    _grp_seen["_init"] = 1
    current_time = datetime.now()
    for num_key in list(active_numbers.keys()):
     entry = active_numbers[num_key]
     if 'timestamp' not in entry:
      entry['timestamp'] = current_time
     elif (current_time - entry['timestamp']).total_seconds() > 3600:
      del active_numbers[num_key]
  except Exception as e:
   print(f"Monitor Error: {e}")
  await asyncio.sleep(_zpq)
_zij = {
"alert": "<b>AI •</b>\n{flag} <b>{cc}</b>  •  <b>{service}</b>\n<b>{number}</b>\u2800\u2800\u2800\u2800\u2800\u2800\u2800\u2800\u2800\u2800\u2800\u2800\n\n<blockquote>• <b>{service}</b> এর কাজ হচ্ছে •\nআপনারা তাড়াতাড়ি কাজ শুরু করুন •••</blockquote>",
"morning": "<b>AI notice •</b>\n\n<blockquote>• <b>গুড মরনিং!</b> •\n\nআমাদের বটে আপনারা এখন সেল করতে পারবেন:\n• <b>Facebook Cookies</b>\n• <b>Instagram 2FA</b>\n• <b>Gmail</b>\n\nআজই কাজ শুরু করুন, প্রতিদিন আয় বাড়ান! •</blockquote>\n\n<blockquote>• নাম্বার নিন · OTP ধরুন · কুকিজ সেল করুন •</blockquote>",
"level_bronze": "• <b>LEVEL UP!</b>\n\n<blockquote>অভিনন্দন! আপনি এখন <b>{level}</b> এ পৌঁছেছেন!\nমোট OTP: <b>{total}</b>\nসুবিধা: {perks}</blockquote>",
"level_silver": "• <b>LEVEL UP!</b>\n\n<blockquote>অভিনন্দন! আপনি এখন <b>{level}</b> এ পৌঁছেছেন!\nমোট OTP: <b>{total}</b>\nসুবিধা: {perks}</blockquote>",
"level_gold": "• <b>LEVEL UP!</b>\n\n<blockquote>অভিনন্দন! আপনি এখন <b>{level}</b> এ পৌঁছেছেন!\nমোট OTP: <b>{total}</b>\nসুবিধা: {perks}</blockquote>",
}
_zo4 = {"alert": "• Code Alert মেসেজ", "morning": "• সকালের নোটিস", "afternoon": "• দুপুরের নোটিস", "night": "• রাতের নোটিস", "level_bronze": "• Bronze Level মেসেজ", "level_silver": "• Silver Level মেসেজ", "level_gold": "• Golden Level মেসেজ"}
_zsf = {
"alert": "{flag} {cc} {country} {service} {number}",
"morning": "(কোনো প্লেসহোল্ডার নেই)", "afternoon": "(কোনো প্লেসহোল্ডার নেই)", "night": "(কোনো প্লেসহোল্ডার নেই)",
"level_bronze": "{level} {total} {perks}", "level_silver": "{level} {total} {perks}", "level_gold": "{level} {total} {perks}",
}
def _zop(key):
 try:
  v = (_zc(_za).get("msg_tpl") or {}).get(key)
  if isinstance(v, str) and v.strip():
   return v
 except Exception:
  pass
 return _zij[key]
def _zod(key, text):
 settings = _zc(_za)
 d = settings.get("msg_tpl")
 d = d if isinstance(d, dict) else {}
 if text is None:
  d.pop(key, None)
 else:
  d[key] = text
 settings["msg_tpl"] = d
 _zf(settings, _za)
def _zj8(key, **kw):
 t = _zop(key)
 for k, v in kw.items():
  t = t.replace("{" + k + "}", str(v))
 return t
_zrn = {"flag": "🇧🇩", "cc": "BD", "number": "88017XXX3444", "country": "Bangladesh", "service": "FACEBOOK", "level": "• Silver Level", "total": "50", "perks": "প্রতি OTP 0.40 Tk"}
async def _zn0(update, context):
 uid = update.effective_user.id
 if not is_admin(uid):
  return
 _UD(context).pop("edit_tpl", None)
 rows = [[InlineKeyboardButton(lbl, callback_data=f"tpl_edit_{k}", style="primary")] for k, lbl in _zo4.items()]
 await _RT(update,
"✎ <b>MESSAGE EDITOR</b>\n\nইউজারদের কাছে বট যে মেসেজ পাঠায় তার কোনটা এডিট করবেন বেছে নিন:",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
async def _zqn(update, context):
 q = update.callback_query
 uid = q.from_user.id
 if not is_admin(uid):
  await q.answer("Admin only", show_alert=True)
  return
 data = q.data or ""
 await q.answer()
 if data.startswith("tpl_edit_"):
  key = data[len("tpl_edit_"):]
  if key not in _zij:
   return
  _UD(context)["edit_tpl"] = key
  cur = html.escape(_zop(key))
  await q.message.reply_text(
f"✎ <b>{_zo4[key]}</b>\n\nবর্তমান মেসেজ:\n<pre>{cur}</pre>\n\n"
f"ব্যবহার করা যাবে: <code>{_zsf[key]}</code>\n"
"নতুন মেসেজ এখন পাঠান (Bold/Italic ফরম্যাটিং সহ লিখতে পারবেন)। বাতিল করতে cancel লিখুন।",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("• ডিফল্টে ফিরুন", callback_data=f"tpl_reset_{key}", style="danger")]]))
 elif data.startswith("tpl_reset_"):
  key = data[len("tpl_reset_"):]
  if key in _zij:
   _zod(key, None)
   _UD(context).pop("edit_tpl", None)
   await q.message.reply_text("• ডিফল্ট মেসেজ ফিরিয়ে আনা হয়েছে।")
async def _zqu(update, context):
 key = _UD(context).get("edit_tpl")
 msg = update.message
 raw = (msg.text or "").strip()
 if raw.lower() in ("/cancel", "cancel"):
  _UD(context).pop("edit_tpl", None)
  await msg.reply_text("▲ বাতিল করা হয়েছে।")
  return True
 new_text = msg.text_html or raw
 try:
  preview = new_text
  for k, v in _zrn.items():
   preview = preview.replace("{" + k + "}", v)
  await context.bot.send_message(msg.chat_id, "• প্রিভিউ:\n\n" + preview, parse_mode=_PH)
 except Exception as e:
  await msg.reply_text(f"▲ মেসেজটি পাঠানো যাচ্ছে না (ফরম্যাট ভুল): {str(e)[:120]}\nআবার পাঠান বা cancel লিখুন।")
  return True
 _zod(key, new_text)
 _UD(context).pop("edit_tpl", None)
 await msg.reply_text("• মেসেজ সেভ হয়েছে। এখন থেকে ইউজারদের কাছে এটাই যাবে।")
 return True
_zly = 4200
_zj5 = "@arafat_7394"
_zix = {}
_zea = None
_zdd = None
def _zis():
 return _zq("code_alert", True)
async def _zmm():
 while True:
  bot, flag, cname, cc, service, masked, skip_uid = await _zea.get()
  try:
   text = _zj8("alert", flag=flag, cc=cc, number=masked, country=html.escape(str(cname)), service=html.escape(str(service)))
   kb = InlineKeyboardMarkup(_rows([_zb2("✎ NUMBER", PANEL_BOT_LINK, style="primary"), _zb2("• CHANNEL", CHANNEL_LINK, style="danger")]))
   try:
    await bot.send_message(_zj5, text, parse_mode=_PH, reply_markup=kb)
   except Exception as e:
    print(f"[code_alert] channel post failed ({_zj5}): {e}")
   users = [u for u in _zl6() if str(u) != str(skip_uid) and not _zj(u)]
   ok = 0
   for k in range(0, len(users), 20):
    chunk = users[k:k + 20]
    res = await asyncio.gather(*[bot.send_message(int(u), text, parse_mode=_PH, reply_markup=kb) for u in chunk], return_exceptions=True)
    ok += sum(1 for r in res if not isinstance(r, Exception))
    await asyncio.sleep(1.1)
   print(f"[code_alert] {cname}/{service}: sent {ok}/{len(users)}")
  except Exception as e:
   print(f"[code_alert] worker error: {e}")
def _zl8(bot, number, service_name, skip_uid=None):
 global _zea, _zdd
 if not _zis():
  return
 flag, cname = _zo(number)
 key = "global"
 now = time.time()
 if now - _zix.get(key, 0) < _zly:
  return
 _zix[key] = now
 if _zea is None:
  _zea = asyncio.Queue()
 if _zdd is None or _zdd.done():
  _zdd = asyncio.create_task(_zmm())
 _d = re.sub(r"\D", "", str(number))
 _masked = f"{_d[:5]}XXX{_d[-4:]}" if len(_d) > 8 else _d
 _zea.put_nowait((bot, flag, cname, _zc9(_d), service_name, _masked, skip_uid))
async def _zgz(update, context):
 uid = update.effective_user.id
 if not is_admin(uid):
  return
 cmd = (update.message.text or "").split()[0].lstrip("/").split("@")[0].lower()
 if cmd == "alert_off":
  _zl("code_alert", False)
 elif cmd == "alert_on":
  _zl("code_alert", True)
 elif cmd == "signal_off":
  _zl("range_signal", False)
 elif cmd == "signal_on":
  _zl("range_signal", True)
 elif cmd == "relay_off":
  _zl("relay", False)
 elif cmd == "relay_on":
  _zl("relay", True)
 await _RT(update,
f"• Auto Code Alert: {'• ON' if _zis() else '• OFF'}  (/alert_on /alert_off)\n"
f"• Range Signal (পুরনো ডিজাইন): {'• ON' if _zgf() else '• OFF'}  (/signal_on /signal_off)\n"
f"• Active Range Relay: {'• ON' if _zq('relay', True) else '• OFF'}  (/relay_on /relay_off)\n৳ Rates: /rates")
async def _zd0(range_str):
 try:
  return await api_get_number(range_str)
 except Exception as e:
  print(f"Fetch number error: {e}")
 return None
def _zbf():
 return _zq("fresh_filter", True)
def _zmatch_country(number, range_text):
 """Strict country/range match: only accept numbers belonging to the selected country/range."""
 if not range_text or not number:
  return True
 clean = _zn(number)
 if not clean:
  return False
 rng = re.sub(r"[^\d]", "", str(range_text)).strip()
 if not rng:
  return True
 expected = _zo(rng, with_prefix=True)
 if expected:
  return clean.startswith(expected)
 return clean.startswith(rng)
async def _zgg(range_text, tries=3):
 is_v4 = any(_zis_v4_panel(p) for p in _zd1())
 effective_tries = 25 if is_v4 else (max(tries, 10) if _zbf() else max(tries, 5))
 used = _zcv()
 res = None
 for attempt in range(max(1, effective_tries)):
  res = await _zd0(range_text)
  if not res or not res.get("number"):
   continue
  n = _zn(res["number"])
  if not n:
   continue
  if not _zmatch_country(n, range_text):
   _ZGN_ERR["msg"] = f"প্যানেল অন্য দেশের নাম্বার দিচ্ছে (চাওয়া {range_text}, পেয়েছে +{n}) — প্যানেল country সিলেক্ট সাপোর্ট করছে না"
   print(f"[country-filter] rejected {n} for range {range_text} (try {attempt+1}/{effective_tries})")
   res = None
   continue
  if _zbf() and (n in used or n in active_numbers):
   res = None
   continue
  return res
 if res and res.get("number"):
  n = _zn(res["number"])
  if not _zmatch_country(n, range_text):
   return None
  if _zbf() and (n in used or n in active_numbers):
   return None
 return res
async def _zli(range_text, exclude, tries=2):
 used = _zcv()
 for _ in range(max(1, tries)):
  res = await _zd0(range_text)
  if not res or not res.get("number"):
   break
  n = _zn(res["number"])
  if n and n not in exclude and n not in used and n not in active_numbers:
   return res
 return None
async def _zfu(range_text, count, max_rounds=2):
 entries, seen = [], set()
 for _ in range(max_rounds):
  need = count - len(entries)
  if need <= 0:
   break
  results = await asyncio.gather(*[_zli(range_text, seen) for _ in range(need)],
return_exceptions=True)
  had = len(entries)
  for r in results:
   if isinstance(r, Exception) or not r or not r.get("number"):
    continue
   clean = _zn(r["number"])
   if not clean or clean in seen:
    continue
   seen.add(clean)
   entries.append({"num": clean, "request_id": r.get("request_id"), "otp_now": bool(r.get("otp_now") and r.get("otp")),
"otp": r.get("otp"), "sms": r.get("sms")})
   if len(entries) >= count:
    break
  if len(entries) == had:
   break
 return entries
async def _zd6(query, context, range_text, sid, count):
 uid = query.from_user.id
 try:
  entries = await _zfu(range_text, count)
 except Exception as e:
  await query.message.edit_text(f"▲ Server error: {str(e)[:100]}")
  return
 if not entries:
  await query.message.edit_text(
"▲ <b>No number found.</b>\n\n"
"<blockquote>▲ No number is available in this range right now, or the server is busy.\n"
"Please try another range.</blockquote>" + _zgn_note(uid),
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("▲ BACK", callback_data="back_services", style="danger")]])
)
  return
 _zda(uid, len(entries))
 _zhi[uid] = range_text
 _zci[uid] = {"range": range_text, "sid": sid}
 for e in entries:
  _zbb(e["num"])
  active_numbers[e["num"]] = {"uid": uid, "range": range_text, "timestamp": datetime.now(), "sid": sid, "request_id": e.get("request_id")}
  _za9(uid, e["num"], range_text)
  if e["otp_now"]:
   _zb7(uid)
 country_flag, country_name = _zo(entries[0]["num"])
 otp_lines = [f"{country_flag} <code>+{e['num']}</code>  • <code>{html.escape(str(e['otp']))}</code>"
for e in entries if e["otp_now"]]
 text = f"{country_flag} <b>{_zshort(entries[0]['num'], '')} · YOUR {len(entries)} NUMBERS</b>"
 if otp_lines:
  text += "\n\n<blockquote>" + "\n".join(otp_lines) + "</blockquote>"
 text += "\n\n<b>• SMS STATUS: ◷ WAITING...</b>"
 keyboard = _zcl([e["num"] for e in entries], country_flag, sid, stripped=_zbv(uid))
 try:
  await query.message.edit_text(text, parse_mode=_PH, reply_markup=keyboard)
 except Exception as ex:
  print(f"multi allocate edit error: {ex}")
async def _zkj(query, context, range_text, sid):
 uid = query.from_user.id
 if _zj(uid):
  await query.message.edit_text(tr(uid, "banned"))
  return
 _cnt = _za3(sid) if sid else 1
 if _cnt > 1:
  await _zd6(query, context, range_text, sid, _cnt)
  return
 try:
  res = await _zgg(range_text)
 except Exception as e:
  await query.message.edit_text(f"▲ Server error: {str(e)[:100]}")
  return
 if not res or not res.get("number"):
  await query.message.edit_text(
"▲ <b>No number found.</b>\n\n"
"<blockquote>▲ No number is available in this range right now, or the server is busy.\n"
"Please try another range.</blockquote>" + _zgn_note(uid),
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("▲ BACK", callback_data="back_services", style="danger")
]])
)
  return
 clean_num = _zn(res["number"])
 if _zgx(clean_num):
  await query.message.edit_text(
"▲ <b>NUMBER ALREADY USED</b>\n\n<blockquote>Please try another range.</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("▲ BACK", callback_data="back_services", style="danger")
]])
)
  return
 _zbb(clean_num)
 _zda(uid, 1)
 _zhi[uid] = range_text
 _zci[uid] = {"range": range_text, "sid": sid}
 active_numbers[clean_num] = {
"uid": uid, "range": range_text, "timestamp": datetime.now(), "sid": sid,
"request_id": res.get("request_id")
}
 _za9(uid, clean_num, range_text)
 try:
  _zrk(uid, clean_num, range_text)
  _zju()
 except Exception:
  pass
 country_flag, country_name = _zo(clean_num)
 _v2 = _z4()
 if res.get("otp_now") and res.get("otp"):
  otp_safe = html.escape(str(res["otp"]))
  sms_safe  = html.escape(str(res.get("sms") or ""))
  _zb7(uid)
  text = _zax(country_flag, clean_num, res["otp"], res.get("sms")) if _v2 else (
f"• <b>YOUR NUMBER</b> •\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {html.escape(country_name)}</code></blockquote>\n"
f"<blockquote>⛩️️ RANGE: <code>{range_text}</code></blockquote>\n"
f"<blockquote>✎ আপনার নাম্বার: <code>+{clean_num}</code></blockquote>\n"
f"<blockquote>• OTP: <code>{otp_safe}</code></blockquote>"
+ (f"\n<blockquote>• SMS: <code>{sms_safe}</code></blockquote>" if sms_safe else "")
+ "\n\n<b>• OTP RECEIVED INSTANTLY!</b>"
)
 else:
  text = _zax(country_flag, clean_num) if _v2 else (
f"• <b>YOUR NUMBER</b> •\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {html.escape(country_name)}</code></blockquote>\n"
f"<blockquote>⛩️️ RANGE: <code>{range_text}</code></blockquote>\n"
f"<blockquote>✎ আপনার নাম্বার: <code>+{clean_num}</code></blockquote>\n\n"
f"<b>• SMS STATUS: ◷ WAITING...</b>"
)
 keyboard = _zbj(clean_num, _v2, country_flag, sid, stripped=_zbv(uid))
 try:
  await query.message.edit_text(text, parse_mode=_PH, reply_markup=keyboard)
 except Exception as e:
  print(f"fast_allocate edit error: {e}")
async def worker():
 while True:
  task = await _zdv.get()
  try:
   if task['type'] == 'process_numbers':
    await process_numbers(task['update'], task['context'], task['range_text'], task['count'])
   elif task['type'] == 'search_otp':
    await _zl4(task['update'], task['context'], task['target_num'])
   elif task['type'] == 'auto_number':
    await _zlc(task['update'], task['context'], task['range_text'])
  except Exception as e:
   print(f"Worker Error: {e}")
  finally:
   _zdv.task_done()
async def _zlc(update, context, range_text):
 uid = update.effective_user.id
 chat_id = update.effective_chat.id
 if _zj(uid):
  await context.bot.send_message(chat_id=chat_id, text=tr(uid, "banned"), reply_markup=_ze(uid))
  return
 status_msg = _zr2(context, chat_id)
 try:
  res = await _zgg(range_text)
  if not res:
   await status_msg.edit_text("▲ NO NUMBERS FOUND. TRY A VALID RANGE.")
   return
  generated_num = _zn(res["number"]) if res else None
  if not generated_num:
   await status_msg.edit_text("▲ NO NUMBERS FOUND. TRY A VALID RANGE.")
   return
  _zbb(generated_num)
  _zda(uid, 1)
  _zhi[uid] = range_text
  _zci.pop(uid, None)
  active_numbers[generated_num] = {"uid": uid, "range": range_text, "timestamp": datetime.now(), "request_id": res.get("request_id")}
  _za9(uid, generated_num, range_text)
  country_flag, country_name = _zo(generated_num)
  _v2 = _z4()
  if res.get("otp_now") and res.get("otp"):
   instant_otp = html.escape(str(res["otp"]))
   instant_sms = html.escape(str(res.get("sms") or ""))
   _zb7(uid)
   final_text = _zax(country_flag, generated_num, res["otp"], res.get("sms")) if _v2 else (
f"• <b>YOUR NUMBER DETAILS</b> •\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {country_name}</code></blockquote>\n"
f"<blockquote>⛩️️ RANGE: <code>{range_text}</code></blockquote>\n\n"
f"<blockquote>✎ আপনার নাম্বার: <code>+{generated_num}</code></blockquote>\n\n"
f"<blockquote>• OTP: <code>{instant_otp}</code></blockquote>\n"
+ (f"<blockquote>• SMS: <code>{instant_sms}</code></blockquote>\n" if instant_sms else "")
+ f"\n<b>• OTP RECEIVED INSTANTLY!</b>"
)
  else:
   final_text = _zax(country_flag, generated_num) if _v2 else (
f"• <b>YOUR NUMBER DETAILS</b> •\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {country_name}</code></blockquote>\n"
f"<blockquote>⛩️️ RANGE: <code>{range_text}</code></blockquote>\n\n"
f"<blockquote>✎ আপনার নাম্বার: <code>+{generated_num}</code></blockquote>\n\n"
f"<b>• SMS STATUS: ◷ WAITING...</b>"
)
  keyboard = _zbj(generated_num, _v2, country_flag, "", stripped=_zbv(uid))
  await status_msg.edit_text(final_text, parse_mode=_PH, reply_markup=keyboard)
 except Exception as e:
  print(f"Auto Number Error: {e}")
  await status_msg.edit_text(f"▲ Error: {str(e)}")
class _zr2:
 def __init__(self, context, chat_id, msg=None):
  self.context, self.chat_id, self.msg = context, chat_id, msg
 async def edit_text(self, text, **kw):
  if self.msg is None:
   self.msg = await self.context.bot.send_message(chat_id=self.chat_id, text=text, **kw)
   return self.msg
  return await self.msg.edit_text(text, **kw)
def _zc3():
 return InlineKeyboardMarkup([
[InlineKeyboardButton("• NEW NUMBER", callback_data="same_range", style="success")],
[InlineKeyboardButton("⛩️️ CHANGE COUNTRY", callback_data="change_country", style="danger")],
])
async def process_numbers(update_or_query, context, range_text, count, target_msg=None):
 if isinstance(update_or_query, Update) and update_or_query.callback_query:
  uid = update_or_query.callback_query.from_user.id
  chat_id = update_or_query.callback_query.message.chat_id
 else:
  uid = update_or_query.effective_user.id
  chat_id = update_or_query.effective_chat.id
 if _zj(uid):
  await context.bot.send_message(chat_id=chat_id, text=tr(uid, "banned"), reply_markup=_ze(uid))
  return
 status_msg = _zr2(context, chat_id, target_msg)
 try:
  _zda(uid, count)
  _zhi[uid] = range_text
  _uniq = await _zfu(range_text, count)
  valid_results = [{"number": e["num"], "request_id": e.get("request_id"), "otp_now": e["otp_now"], "otp": e["otp"], "sms": e["sms"]}
for e in _uniq]
  if not valid_results:
   await status_msg.edit_text("▲ নতুন নাম্বার পাওয়া যায়নি। আবার চেষ্টা করুন বা অন্য দেশ বেছে নিন।", reply_markup=_zc3())
   return False
  num_entries = []
  for r in valid_results:
   clean_num = _zn(r["number"])
   if clean_num:
    _zbb(clean_num)
    active_numbers[clean_num] = {"uid": uid, "range": range_text, "timestamp": datetime.now(), "request_id": r.get("request_id"), "sid": (_zci.get(uid) or {}).get("sid")}
    _za9(uid, clean_num, range_text)
    num_entries.append({
"num":     clean_num,
"otp_now": r.get("otp_now", False),
"otp":     r.get("otp"),
"sms":     r.get("sms"),
})
  if not num_entries:
   await status_msg.edit_text("▲ নতুন নাম্বার পাওয়া যায়নি। আবার চেষ্টা করুন বা অন্য দেশ বেছে নিন।", reply_markup=_zc3())
   return False
  country_flag, country_name = _zo(num_entries[0]["num"])
  num_lines = []
  for entry in num_entries:
   if entry["otp_now"] and entry["otp"]:
    otp_safe = html.escape(str(entry["otp"]))
    sms_safe = html.escape(str(entry.get("sms") or ""))
    _zb7(uid)
    line = (
f"<blockquote>✎ আপনার নাম্বার: <code>+{entry['num']}</code>\n"
f"• OTP: <code>{otp_safe}</code>"
+ (f"\n• SMS: <code>{sms_safe}</code>" if sms_safe else "")
+ "</blockquote>"
)
   else:
    line = f"<blockquote>✎ আপনার নাম্বার: <code>+{entry['num']}</code></blockquote>"
   num_lines.append(line)
  num_list_text = "\n".join(num_lines)
  any_instant = any(e["otp_now"] and e["otp"] for e in num_entries)
  sms_status = "• OTP RECEIVED INSTANTLY!" if any_instant else "• SMS STATUS: ◷ WAITING..."
  final_text = (
f"• <b>YOUR NUMBER DETAILS</b> •\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {country_name}</code></blockquote>\n"
f"<blockquote>⛩️️ RANGE: <code>{range_text}</code></blockquote>\n\n"
f"{num_list_text}\n\n"
f"<b>{sms_status}</b>"
)
  _v2 = _z4()
  if _v2:
   _e0 = num_entries[0]
   final_text = _zax(country_flag, _e0["num"], _e0["otp"] if _e0["otp_now"] else None)
  _svc = _zci.get(uid) or {}
  _sid = _svc.get("sid", "") if _svc.get("range") == range_text else ""
  keyboard = _zbj(num_entries[0]["num"], _v2, country_flag, _sid, stripped=_zbv(uid))
  await status_msg.edit_text(final_text, parse_mode=_PH, reply_markup=keyboard)
  return True
 except Exception as e:
  print(f"Process Number Error: {e}")
  try:
   await status_msg.edit_text(f"▲ System Error: {str(e)}", reply_markup=_zc3())
  except Exception:
   pass
  return False
async def _zl4(update, context, target_num):
 uid = str(update.effective_user.id)
 if _zj(int(uid)):
  await _RT(update,tr(int(uid), "banned"), reply_markup=_ze(int(uid)))
  return
 if not is_admin(int(uid)):
  range_db = _zcv()
  owner_record = range_db.get(target_num)
  if not owner_record or str(owner_record.get("user_id")) != uid:
   await _RT(update,
"▲ <b>এই নাম্বারটি আপনার নেওয়া নয়।</b>\n\n"
"<blockquote>শুধু নিজের নেওয়া নাম্বারের OTP সার্চ করা যাবে।</blockquote>",
parse_mode=_PH,
reply_markup=_ze(int(uid))
)
   return
 status_msg = await _RT(update,"✎ SEARCHING IN SERVER...")
 try:
  all_otps = await _zeq()
  if all_otps is not None:
   found_otps = [o for o in all_otps if _zn(o.get("number", "")) == target_num]
   if not found_otps:
    error_msg = (
"━━━━━━━━━━━━━━━━━━\n▲ NO OTP FOUND\n━━━━━━━━━━━━━━━━━━\n\n"
f"✎ NUMBER:\n`+{target_num}`\n\n◷ PLEASE TRY AGAIN LATER\n━━━━━━━━━━━━━━━━━━"
)
    await status_msg.edit_text(error_msg, parse_mode="Markdown")
    await _RT(update,"▲ RETURNING TO MAIN MENU...", reply_markup=_ze(int(uid)))
   else:
    await status_msg.delete()
    for o in found_otps:
     full_sms = o.get('message') or o.get('otp') or o.get('sms') or "No Content Found"
     otp_code = _zlj(full_sms)
     otp_id = str(o.get("otp_id", ""))
     sms_key = otp_id if otp_id else f"{target_num}_{full_sms}"
     credited = await _zej(sms_key, uid, otp_code, number=target_num)
     if credited:
      try:
       await _zbn(context.bot, uid, target_num, otp_code)
      except Exception as e:
       print(f"[adv on_otp] error: {e}")
     if credited:
      payment_status = f"• ADD BALANCE FOR {_zj7(uid, target_num):.2f} BDT"
     else:
      payment_status = "▲ ALREADY PAID"
     country_flag, country_name = _zo(target_num)
     service_name = _ze3(o, full_sms, None, uid)
     msg = (
f"• <b>OTP FOUND!</b>\n\n"
f"<blockquote>⛩️️ COUNTRY: <code>{country_flag} {country_name}</code></blockquote>\n"
f"<blockquote>✎ SERVICE: <code>{service_name}</code></blockquote>\n"
f"<blockquote>✎ আপনার নাম্বার: <code>+{target_num}</code></blockquote>\n"
f"<blockquote>• OTP: <code>{html.escape(otp_code)}</code></blockquote>\n\n"
f"<blockquote>• FULL SMS:\n<code>{html.escape(str(full_sms))}</code></blockquote>\n\n"
f"<b>{payment_status}</b>"
)
     card_text, card_markup = _zg0(uid, target_num, otp_code, service_name, credited)
     await _RT(update,card_text, parse_mode=_PH, reply_markup=card_markup)
     await _RT(update,"⛩️️ MAIN MENU", reply_markup=_ze(int(uid)))
  else:
   await status_msg.edit_text("▲ SERVER RETURNED AN ERROR.")
   await _RT(update,"▲ Returning to Main Menu...", reply_markup=_ze(int(uid)))
 except Exception as e:
  try:
   await status_msg.edit_text(f"▲ Error: {str(e)}")
  except:
   await _RT(update,f"▲ Error: {str(e)}")
  await _RT(update,"▲ Returning to Main Menu...", reply_markup=_ze(int(uid)))
async def _zl2(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 user_data = _zbr(uid)
 bot_info = await context.bot.get_me()
 referral_link = f"https://t.me/{bot_info.username}?start={uid}"
 successful_refers = _zdx(uid)
 bonus = _zbg()
 total_reward = float(_zas().get(str(uid), {}).get("earned", 0.0))
 comm_line = ""
 if _zbq() and _zdk() > 0:
  comm_line = f"<blockquote>• PLUS {_zdk():g} BDT FOR EVERY OTP YOUR REFERRALS RECEIVE</blockquote>\n\n"
 refer_msg = (
f"• <b>❖ REFER & EARN SYSTEM</b> •\n\n"
f"<blockquote>• INVITE FRIENDS &amp; EARN {_zh(bonus)} BDT EACH! •</blockquote>\n\n"
f"{comm_line}"
f"<b>• YOUR REFERRAL LINK:</b>\n"
f"<blockquote><code>{referral_link}</code></blockquote>\n\n"
f"<b>• YOUR STATS:</b>\n"
f"<blockquote>• TOTAL REFERS: {successful_refers}\n"
f"• TOTAL EARNED: {_zh(total_reward)} BDT</blockquote>\n\n"
f"• <b>SHARE LINK &amp; EARN MONEY!</b> •"
)
 await _RT(update,
refer_msg,
parse_mode=_PH,
disable_web_page_preview=True,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("• YOUR REFERRAL", callback_data=f"my_ref_{uid}", style="primary")
]])
)
async def _zg7(update, context):
 text = (update.message.text or "").strip()
 uid = update.effective_user.id
 if text == "▲ CANCEL":
  _UD(context)["withdraw_mode"] = None
  await _RT(update,"▲ WITHDRAW CANCELLED", reply_markup=_ze(uid))
  return
 label_to_key = {v: k for k, v in _zm.items() if _zam(k)}
 method_map = {v: _zku[k] for k, v in _zm.items() if _zam(k)}
 if text in method_map:
  balance = _zbr(uid)['balance']
  method_key = label_to_key[text]
  _UD(context)["withdraw_method"] = method_map[text]
  _UD(context)["withdraw_method_key"] = method_key
  _UD(context)["withdraw_mode"] = "amount"
  msg = (
f"<blockquote>• SEND YOUR AMOUNT!\n"
f"• TOTAL BALANCE: {_zh(balance)} BDT</blockquote>\n\n"
f"<blockquote>• MINIMUM WITHDRAW {_zb6(method_key):.0f} BDT</blockquote>"
)
  await _RT(update,msg, parse_mode=_PH, reply_markup=_zb())
 else:
  await _RT(update,"▲ PLEASE SELECT A VALID PAYMENT METHOD!", reply_markup=_zbu())
async def _zg8(update, context):
 text = update.message.text.strip()
 uid = update.effective_user.id
 if text == "▲ CANCEL":
  _UD(context)["withdraw_mode"] = None
  await _RT(update,"▲ WITHDRAW CANCELLED", reply_markup=_ze(uid))
  return
 try:
  amount = float(text)
 except:
  await _RT(update,"▲ PLEASE SEND A VALID AMOUNT!", reply_markup=_zb())
  return
 balance = _zbr(uid)['balance']
 min_withdraw = _zb6(_UD(context).get("withdraw_method_key"))
 if amount < min_withdraw or amount > _zno:
  await _RT(update,f"• MIN: {min_withdraw:.0f} BDT | MAX: {_zno} BDT", reply_markup=_zb())
  return
 if amount > balance:
  await _RT(update,"▲ INSUFFICIENT BALANCE!", reply_markup=_zb())
  return
 _UD(context)["withdraw_amount"] = amount
 _UD(context)["withdraw_mode"] = "number"
 method_key = _UD(context).get("withdraw_method_key")
 if method_key == "pm_binance":
  await _RT(update,
"🆔 PLEASE SEND YOUR BINANCE ID!\n\n<blockquote>✎ EXAMPLE: 432767980</blockquote>",
parse_mode=_PH, reply_markup=_zb()
)
 else:
  await _RT(update,
"✎ PLEASE SEND YOUR PAYMENT NUMBER!\n\n<blockquote>✎ EXAMPLE: 017XXXXXXXX</blockquote>",
parse_mode=_PH, reply_markup=_zb()
)
async def _zg6(update, context):
 text = update.message.text.strip()
 uid = update.effective_user.id
 if text == "▲ CANCEL":
  _UD(context)["withdraw_mode"] = None
  await _RT(update,"▲ WITHDRAW CANCELLED", reply_markup=_ze(uid))
  return
 method_key = _UD(context).get("withdraw_method_key")
 is_binance = method_key == "pm_binance"
 if is_binance:
  if not _zlf(text):
   await _RT(update,"▲ PLEASE SEND A VALID BINANCE ID!", reply_markup=_zb())
   return
 else:
  if not _zf7(text):
   await _RT(update,"▲ PLEASE SEND VALID NUMBER! 017XXXXXXXX", reply_markup=_zb())
   return
 method = _UD(context).get("withdraw_method")
 amount = _UD(context).get("withdraw_amount")
 payment_number = text
 payment_id = _zlh()
 _UD(context)["temp_withdraw"] = {
"method": method, "amount": amount,
"number": payment_number, "payment_id": payment_id
}
 number_label = "BINANCE ID" if is_binance else "NUMBER"
 msg = (
"• <b>YOUR PAYMENT DETAILS!</b> •\n\n"
f"<blockquote>✎ METHOD: {method}\n"
f"✎ {number_label}: {payment_number}\n\n"
f"• CORRECT → CONFIRM\n▲ WRONG → CANCEL</blockquote>"
)
 await _RT(update,
msg, parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("▲ CANCEL", callback_data="withdraw_cancel", style="danger"),
InlineKeyboardButton("• CONFIRM", callback_data="withdraw_confirm", style="success")
]])
)
async def _zhe(update, context):
 query = update.callback_query
 uid = query.from_user.id
 await query.answer()
 temp_data = _UD(context).get("temp_withdraw")
 if not temp_data:
  await query.message.reply_text("▲ SESSION EXPIRED.", reply_markup=_ze(uid))
  return
 _UD(context)["temp_withdraw"] = None
 _UD(context)["withdraw_mode"] = None
 method = temp_data["method"]
 amount = temp_data["amount"]
 payment_number = temp_data["number"]
 payment_id = temp_data["payment_id"]
 new_balance = await _zdq(uid, amount)
 if new_balance is None:
  await query.message.edit_text("▲ INSUFFICIENT BALANCE! Your balance may have changed since you started this request.")
  return
 wr = _zai()
 wr[str(payment_id)] = {
"user_id": uid, "method": method, "amount": amount,
"number": payment_number, "payment_id": payment_id,
"status": "pending", "timestamp": datetime.now().isoformat()
}
 _zcc(wr)
 number_label = "BINANCE ID" if method == "BINANCE" else "NUMBER"
 await query.message.edit_text(
f"• <b>WITHDRAWAL REQUEST SUBMITTED</b> •\n\n"
f"<blockquote>✎ METHOD: <code>{method}</code>\n"
f"✎ {number_label}: <code>{payment_number}</code>\n"
f"• AMOUNT: <code>{_zh(amount)} BDT</code>\n"
f"🆔 ID: <code>{payment_id}</code></blockquote>",
parse_mode=_PH
)
 await context.bot.send_message(uid, "• <b>WITHDRAW REQUEST SUBMITTED!</b>", parse_mode=_PH, reply_markup=_ze(uid))
 usd_line = f"\n• USD (≈{_zj6} BDT/$): <code>{amount / _zj6:.2f} USD</code>" if method == "BINANCE" else ""
 admin_msg = (
f"• <b>NEW WITHDRAWAL REQUEST</b>\n\n"
f"<blockquote>🆔 USER: <code>{uid}</code>\n"
f"✎ METHOD: <code>{method}</code>\n"
f"✎ {number_label}: <code>{payment_number}</code>\n"
f"• AMOUNT: <code>{_zh(amount)} BDT</code>{usd_line}\n"
f"🆔 ID: <code>{payment_id}</code></blockquote>"
)
 admin_kb = InlineKeyboardMarkup([[
InlineKeyboardButton("▲ REJECT", callback_data=f"admin_reject_{payment_id}", style="danger"),
InlineKeyboardButton("• APPROVE", callback_data=f"admin_approve_{payment_id}", style="success")
]])
 for admin_id in ADMINS:
  try:
   await context.bot.send_message(admin_id, admin_msg, parse_mode=_PH, reply_markup=admin_kb)
  except Exception as e:
   print(f"Admin notify fail {admin_id}: {e}")
async def _zh3(update, context):
 query = update.callback_query
 uid = query.from_user.id
 await query.answer()
 _UD(context)["temp_withdraw"] = None
 _UD(context)["withdraw_mode"] = None
 await query.message.edit_text("▲ WITHDRAW CANCELLED")
 await context.bot.send_message(uid, tr(uid, "menu_prompt"), parse_mode="Markdown", reply_markup=_ze(uid))
async def _zi3(update, context, payment_id):
 query = update.callback_query
 await query.answer()
 wr = _zai()
 if payment_id not in wr:
  await query.message.reply_text("▲ REQUEST NOT FOUND!")
  return
 rd = wr[payment_id]
 uid = rd["user_id"]
 method = rd["method"]
 amount = rd["amount"]
 payment_number = rd["number"]
 current_status = rd.get("status")
 if current_status in ("approved", "rejected"):
  await query.answer(f"▲ Already {current_status}, no action taken.", show_alert=True)
  return
 wr[payment_id]["status"] = "approved"
 _zcc(wr)
 try:
  await context.bot.send_message(
uid,
f"• <b>WITHDRAWAL APPROVED!</b>\n\n"
f"<blockquote>✎ METHOD: <code>{method}</code>\n"
f"✎ NUMBER: <code>{payment_number}</code>\n"
f"• AMOUNT: <code>{_zh(amount)} BDT</code></blockquote>",
parse_mode=_PH
)
 except:
  pass
 await query.message.edit_text(
f"• APPROVED | User: {uid} | Amount: {_zh(amount)} BDT",
reply_markup=None
)
async def _zjm(update, context, payment_id):
 query = update.callback_query
 await query.answer()
 wr = _zai()
 if payment_id not in wr:
  await query.message.reply_text("▲ REQUEST NOT FOUND!")
  return
 rd = wr[payment_id]
 uid = rd["user_id"]
 amount = rd["amount"]
 current_status = rd.get("status")
 if current_status in ("approved", "rejected"):
  await query.answer(f"▲ Already {current_status}, no action taken.", show_alert=True)
  return
 wr[payment_id]["status"] = "rejected"
 _zcc(wr)
 new_balance = await _zw(uid, amount)
 try:
  await context.bot.send_message(
uid,
f"▲ <b>WITHDRAWAL REQUEST REJECTED</b>\n\n"
f"<blockquote>• AMOUNT REFUNDED: <code>{_zh(amount)} BDT</code>\n"
f"• NEW BALANCE: <code>{_zh(new_balance)} BDT</code></blockquote>\n\n"
f"Contact admin for more info.",
parse_mode=_PH
)
 except:
  pass
 await query.message.edit_text(
f"▲ REJECTED & REFUNDED | User: {uid} | Amount: {_zh(amount)} BDT",
reply_markup=None
)
async def _zh8(update, context):
 _UD(context)["add_balance_mode"] = True
 _UD(context)["remove_balance_mode"] = False
 await _RT(update,"• SEND USER ID TO ADD BALANCE:")
async def _zf8(update, context):
 _UD(context)["remove_balance_mode"] = True
 _UD(context)["add_balance_mode"] = False
 await _RT(update,"• SEND USER ID TO REMOVE BALANCE:")
async def _zhf(update, context):
 uid_to_add = update.message.text.strip()
 if not uid_to_add.isdigit():
  await _RT(update,"▲ INVALID USER ID!")
  return
 uid_to_add_int = int(uid_to_add)
 if not _zhz(uid_to_add_int):
  await _RT(update,"▲ USER NOT FOUND!")
  _UD(context)["add_balance_mode"] = False
  return
 _UD(context)["pending_add_user"] = uid_to_add_int
 await _RT(update,"• SEND AMOUNT TO ADD:")
async def _zfi(update, context):
 uid_to_remove = update.message.text.strip()
 if not uid_to_remove.isdigit():
  await _RT(update,"▲ INVALID USER ID!")
  return
 uid_to_remove_int = int(uid_to_remove)
 if not _zhz(uid_to_remove_int):
  await _RT(update,"▲ USER NOT FOUND!")
  _UD(context)["remove_balance_mode"] = False
  return
 _UD(context)["pending_remove_user"] = uid_to_remove_int
 await _RT(update,"• SEND AMOUNT TO REMOVE:")
async def _zf6(update, context):
 try:
  amount = float(update.message.text.strip())
  if amount <= 0: raise ValueError
 except:
  await _RT(update,"▲ INVALID AMOUNT!")
  return
 uid = _UD(context).get("pending_add_user")
 if not uid:
  _UD(context)["add_balance_mode"] = False
  await _RT(update,"▲ SESSION EXPIRED.")
  return
 old_balance = _zbr(uid).get("balance", 0)
 new_balance = await _zw(uid, amount)
 await _RT(update,
f"• **ADD BALANCE SUCCESSFUL**\n🆔 USER: `{uid}`\n"
f"• ADDED: `{_zh(amount)} BDT`\n"
f"• NEW BALANCE: `{_zh(new_balance)} BDT`",
parse_mode="Markdown"
)
 try:
  await context.bot.send_message(uid, f"• ADMIN ADDED `{_zh(amount)} BDT` TO YOUR ACCOUNT!\n• NEW BALANCE: `{_zh(new_balance)} BDT`", parse_mode="Markdown")
 except:
  pass
 _UD(context)["add_balance_mode"] = False
 _UD(context)["pending_add_user"] = None
async def _ze0(update, context):
 try:
  amount = float(update.message.text.strip())
  if amount <= 0: raise ValueError
 except:
  await _RT(update,"▲ INVALID AMOUNT!")
  return
 uid = _UD(context).get("pending_remove_user")
 if not uid:
  _UD(context)["remove_balance_mode"] = False
  await _RT(update,"▲ SESSION EXPIRED.")
  return
 old_balance = _zbr(uid).get("balance", 0)
 if amount > old_balance:
  await _RT(update,f"▲ INSUFFICIENT BALANCE! Current: {_zh(old_balance)} BDT")
  _UD(context)["remove_balance_mode"] = False
  _UD(context)["pending_remove_user"] = None
  return
 new_balance = await _zw(uid, -amount)
 await _RT(update,
f"• **REMOVE BALANCE SUCCESSFUL**\n🆔 USER: `{uid}`\n"
f"• REMOVED: `{_zh(amount)} BDT`\n"
f"• NEW BALANCE: `{_zh(new_balance)} BDT`",
parse_mode="Markdown"
)
 try:
  await context.bot.send_message(uid, f"▲ ADMIN REMOVED `{_zh(amount)} BDT` FROM YOUR ACCOUNT!\n• NEW BALANCE: `{_zh(new_balance)} BDT`", parse_mode="Markdown")
 except:
  pass
 _UD(context)["remove_balance_mode"] = False
 _UD(context)["pending_remove_user"] = None
def _zjq():
 other, rates = _zpk()
 lines = [f"• {_zmu.get(c, '+' + c)} (+{c}): {r:.2f} BDT" for c, r in rates.items()]
 return "\n".join(lines) + f"\n• OTHER COUNTRIES: {other:.2f} BDT"
async def _zkl(update, context):
 _UD(context)["otp_rate_mode"] = True
 await _RT(update,
f"• CURRENT OTP RATES\n\n{_zjq()}\n\n"
"✎ TO CHANGE:\n"
"• ONE COUNTRY: send  CODE=RATE  (e.g. 228=0.35)\n"
"• ALL OTHER COUNTRIES: send only the rate (e.g. 0.25)",
reply_markup=_zb()
)
async def _zh4(update, context):
 _UD(context)["otp_rate_mode"] = False
 raw = (update.message.text or "").strip()
 try:
  if "=" in raw:
   code, val = raw.split("=", 1)
   code = re.sub(r"\D", "", code)
   new_rate = float(val.strip())
   if not code:
    raise ValueError
  else:
   code, new_rate = None, float(raw)
  if new_rate <= 0:
   raise ValueError
 except (TypeError, ValueError):
  await _RT(update,"▲ INVALID! Send e.g. 0.25 (other countries) or 228=0.35 (one country)", reply_markup=_zd())
  return
 _zqo(new_rate, code)
 await _RT(update,
f"• OTP RATE UPDATED\n\n{_zjq()}",
reply_markup=_zd()
)
_zce = "manual_numbers"
def _zq1(name):
 slug = re.sub(r"[^a-z]", "", str(name).lower())
 return (slug or "svc")[:12]
def _zgm():
 d = _zc(_zce)
 return d if isinstance(d, dict) else {}
def _zit():
 out = []
 for sid, info in _zgm().items():
  nums = info.get("numbers") or []
  prefixes = []
  for n in nums:
   pre = _zfo(n) or n[:3]
   if pre not in prefixes:
    prefixes.append(pre)
  if prefixes:
   out.append({"sid": info.get("name") or sid, "ranges": [f"{p}XXX#{sid}" for p in prefixes[:24]], "manual": True})
 return out
def _zfr(range_str):
 sid = str(range_str).split("#", 1)[1]
 pre = re.sub(r"\D", "", str(range_str).split("#", 1)[0])
 data = _zgm()
 info = data.get(sid)
 if not info:
  return None
 nums = info.get("numbers") or []
 for n in list(nums):
  if n in active_numbers:
   continue
  if _zgx(n):
   try:
    nums.remove(n)
   except ValueError:
    pass
   continue
  if (_zfo(n) or n[:3]) == pre:
   nums.remove(n)
   info["numbers"] = nums
   _zf(data, _zce)
   _zbb(n)
   return {"number": n, "otp_now": False, "otp": None, "sms": None}
 return None
def _zk0(text):
 seen, out = set(), []
 for tok in re.split(r"[\s,;]+", text or ""):
  d = re.sub(r"\D", "", tok)
  if 7 <= len(d) <= 15 and d not in seen:
   seen.add(d)
   out.append(d)
 return out
def _zrj(name, numbers):
 data = _zgm()
 sid = _zq1(name)
 info = data.get(sid) or {"name": name, "numbers": []}
 info["name"] = name
 have = set(info["numbers"])
 added = [n for n in numbers if n not in have]
 info["numbers"].extend(added)
 data[sid] = info
 _zf(data, _zce)
 return len(added), len(info["numbers"])
async def _zh7(update, context):
 _UD(context)["addnum_mode"] = "name"
 stock = _zgm()
 stock_txt = "\n".join(f"• {i.get('name')}: {len(i.get('numbers') or [])} numbers" for i in stock.values()) or "• (empty)"
 await _RT(update,
f"• ADD NUMBERS\n\nCURRENT STOCK:\n{stock_txt}\n\n"
"✎ SEND THE SERVICE NAME (e.g. Instagram):",
reply_markup=_zb()
)
async def _zld(update, context, text):
 mode = _UD(context).get("addnum_mode")
 if text == "▲ CANCEL":
  _UD(context)["addnum_mode"] = None
  _UD(context).pop("addnum_name", None)
  await _RT(update,"▲ CANCELLED", reply_markup=_zd())
  return
 if mode == "name":
  _UD(context)["addnum_name"] = text.strip()[:30]
  _UD(context)["addnum_mode"] = "list"
  await _RT(update,
f"• SERVICE: {text.strip()[:30]}\n\n• NOW SEND THE NUMBERS (one per line, with country code, e.g. 22890123456)\n"
"OR UPLOAD A .txt FILE.",
reply_markup=_zb()
)
  return
 if mode == "list":
  nums = _zk0(text)
  await _zft(update, context, nums)
async def _zft(update, context, nums):
 if not nums:
  await _RT(update,"▲ NO VALID NUMBER FOUND. Send again or press CANCEL.", reply_markup=_zb())
  return
 name = _UD(context).get("addnum_name") or "Service"
 added, total = _zrj(name, nums)
 _UD(context)["addnum_mode"] = None
 _UD(context).pop("addnum_name", None)
 await _zt()
 await _RT(update,
f"• DONE\n\n✎ SERVICE: {name}\n• ADDED: {added}\n• TOTAL IN STOCK: {total}",
reply_markup=_zd()
)
async def _zoo(update, context):
 uid = update.effective_user.id
 _sm = _UD(context).get("shop_mode")
 if isinstance(_sm, dict) and _sm.get("k") == "csub" and update.message and update.message.document:
  _d = update.message.document
  if (_d.file_size or 0) > 2_000_000:
   await _RT(update,"▲ ফাইল বড় (সর্বোচ্চ 2 MB)")
   return
  _f = await _d.get_file()
  _raw = await _f.download_as_bytearray()
  await _zk3(update, context, bytes(_raw).decode("utf-8", "ignore"))
  return
 if is_admin(uid) and update.message and update.message.document and (
_UD(context).get("subbot_upload") or _UD(context).get("subbot_replace")
):
  doc = update.message.document
  fname = (doc.file_name or "subbot.py").strip()
  if not fname.lower().endswith(".py"):
   await _RT(update,"▲ Only .py files allowed for sub-bots.", reply_markup=_zb())
   return
  if (doc.file_size or 0) > 5_000_000:
   await _RT(update,"▲ FILE TOO BIG (max 5 MB)", reply_markup=_zb())
   return
  f = await doc.get_file()
  raw = await f.download_as_bytearray()
  replace_sid = _UD(context).get("subbot_replace")
  if replace_sid:
   bots = _zac()
   meta = bots.get(replace_sid)
   if not meta:
    _UD(context).pop("subbot_replace", None)
    await _RT(update,"▲ Sub-bot no longer exists.", reply_markup=_zd())
    return
   dest = _zcq(meta.get("filename") or fname)
   try:
    _zh0(replace_sid)
    dest.write_bytes(bytes(raw))
   except Exception as e:
    await _RT(update,f"▲ Save failed: {e}")
    return
   meta["status"] = "stopped"
   meta["pid"] = None
   meta["uploaded_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
   bots[replace_sid] = meta
   _zb0(bots)
   _UD(context).pop("subbot_replace", None)
   ok, msg = _zch(replace_sid)
   status = "• restarted" if ok else f"▲ start failed: {msg}"
   await _RT(update,
f"✎ Code replaced for <code>{html.escape(meta.get('name') or replace_sid)}</code>\n"
f"ID: <code>{replace_sid}</code>\n{status}",
parse_mode=_PH,
reply_markup=_zd(),
)
   return
  safe = _zcw(fname)
  dest = _zcq(safe)
  try:
   dest.write_bytes(bytes(raw))
  except Exception as e:
   await _RT(update,f"▲ Save failed: {e}")
   return
  sid = hashlib.sha1(f"{safe}:{time.time()}".encode()).hexdigest()[:12]
  bots = _zac()
  bots[sid] = {
"id": sid,
"name": safe.replace(".py", ""),
"filename": safe,
"status": "stopped",
"pid": None,
"uploaded_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
"last_start": None,
}
  _zb0(bots)
  _UD(context).pop("subbot_upload", None)
  ok, msg = _zch(sid)
  status = "• started" if ok else f"▲ start failed: {msg}"
  await _RT(update,
f"• Sub-bot saved as <code>{html.escape(safe)}</code>\n"
f"ID: <code>{sid}</code>\n{status}",
parse_mode=_PH,
reply_markup=_zd()
)
  return
 if not (is_admin(uid) and _UD(context).get("addnum_mode") == "list" and update.message and update.message.document):
  return
 doc = update.message.document
 if (doc.file_size or 0) > 2_000_000:
  await _RT(update,"▲ FILE TOO BIG (max 2 MB)", reply_markup=_zb())
  return
 f = await doc.get_file()
 raw = await f.download_as_bytearray()
 await _zft(update, context, _zk0(bytes(raw).decode("utf-8", "ignore")))
def _zk2():
 return [k for k in TEXTS["bn"].keys() if k != "welcome"]
async def _zkm(update, context):
 keys = _zk2()
 ovr = _zcp()
 _UD(context)["editbot_mode"] = "pick"
 lines = []
 for i, k in enumerate(keys, 1):
  cur = str(ovr.get(k) or TEXTS["bn"].get(k) or "").replace("\n", " ")[:38]
  lines.append(f"{i}. {'✎' if k in ovr else '▫️'} {k}: {cur}")
 chunk, size = [], 0
 for ln in lines:
  if size + len(ln) > 3500:
   await _RT(update,"\n".join(chunk))
   chunk, size = [], 0
  chunk.append(ln)
  size += len(ln) + 1
 chunk.append("\n✎ = edited by you\n✎ SEND THE NUMBER of the text/button you want to edit.")
 await _RT(update,"\n".join(chunk), reply_markup=_zb())
async def _znv(update, context, text):
 mode = _UD(context).get("editbot_mode")
 keys = _zk2()
 if text == "▲ CANCEL":
  _UD(context)["editbot_mode"] = None
  _UD(context).pop("editbot_key", None)
  await _RT(update,"▲ CANCELLED", reply_markup=_zd())
  return
 if mode == "pick":
  if not text.strip().isdigit() or not (1 <= int(text.strip()) <= len(keys)):
   await _RT(update,"▲ SEND A VALID NUMBER FROM THE LIST", reply_markup=_zb())
   return
  key = keys[int(text.strip()) - 1]
  _UD(context)["editbot_key"] = key
  _UD(context)["editbot_mode"] = "text"
  cur = _zcp().get(key) or TEXTS["bn"].get(key) or ""
  await _RT(update,
f"✎ EDITING: {key}\n\nCURRENT:\n{cur}\n\n"
"✎ SEND THE NEW TEXT (HTML/Markdown as the old text uses).\nSEND  RESET  to go back to the default.",
reply_markup=_zb())
  return
 if mode == "text":
  key = _UD(context).get("editbot_key")
  ovr = _zcp()
  if text.strip().upper() == "RESET":
   ovr.pop(key, None)
   msg = "• RESET TO DEFAULT"
  else:
   ovr[key] = text
   msg = "• SAVED"
  _zf(ovr, "text_overrides")
  _UD(context)["editbot_mode"] = None
  _UD(context).pop("editbot_key", None)
  await _RT(update,f"{msg}: {key}", reply_markup=_zd())
async def _zkn(update, context):
 _UD(context)["admin_ban_mode"] = True
 _UD(context)["admin_unban_mode"] = False
 await _RT(update,"▲ SEND TELEGRAM ID TO BAN USER:")
async def _zi2(update, context):
 _UD(context)["admin_unban_mode"] = True
 _UD(context)["admin_ban_mode"] = False
 await _RT(update,"• SEND TELEGRAM ID TO UNBAN USER:")
async def _znw(update, context):
 uid_to_ban = update.message.text.strip()
 if not uid_to_ban.isdigit():
  await _RT(update,"▲ INVALID USER ID!")
  return
 uid_to_ban_int = int(uid_to_ban)
 if not _zhz(uid_to_ban_int):
  await _RT(update,"▲ USER NOT FOUND!")
  _UD(context)["admin_ban_mode"] = False
  return
 if _zj(uid_to_ban_int):
  await _RT(update,"▲ USER IS ALREADY BANNED!")
  _UD(context)["admin_ban_mode"] = False
  return
 _zp8(uid_to_ban_int)
 try:
  await context.bot.send_message(uid_to_ban_int, "▲ **YOU HAVE BEEN BANNED**\n✎ Contact support.", parse_mode="Markdown")
 except:
  pass
 await _RT(update,f"• USER `{uid_to_ban}` BANNED!", parse_mode="Markdown", reply_markup=_zd())
 _UD(context)["admin_ban_mode"] = False
async def _zl3(update, context):
 uid_to_unban = update.message.text.strip()
 if not uid_to_unban.isdigit():
  await _RT(update,"▲ INVALID USER ID!")
  return
 uid_to_unban_int = int(uid_to_unban)
 if not _zj(uid_to_unban_int):
  await _RT(update,"▲ THIS USER IS NOT BANNED!")
  _UD(context)["admin_unban_mode"] = False
  return
 _zpr(uid_to_unban_int)
 try:
  await context.bot.send_message(uid_to_unban_int, "• **YOU HAVE BEEN UNBANNED!** Use /start", parse_mode="Markdown")
 except:
  pass
 await _RT(update,f"• USER `{uid_to_unban}` UNBANNED!", parse_mode="Markdown", reply_markup=_zd())
 _UD(context)["admin_unban_mode"] = False
async def _ziz(update, context):
 banned_list = _zak()
 if not banned_list:
  await _RT(update,"• NO BANNED USERS.", reply_markup=_zd())
  return
 text = "• **BANNED USER LIST**\n━━━━━━━━━━━━━━━━━━━━\n\n"
 for i, uid in enumerate(banned_list, 1):
  text += f"{i}. `{uid}`\n"
 text += f"\n• Total: {len(banned_list)}"
 await _RT(update,text, parse_mode="Markdown", reply_markup=_zd())
def _z5(services):
 disabled = _zbh()
 buttons = []
 for i, svc in enumerate(services):
  sid = svc.get("sid", f"Service {i+1}")
  is_off = sid in disabled
  status = "▲" if is_off else "•"
  buttons.append(InlineKeyboardButton(
f"{status} {sid}",
callback_data=f"togsvc_{i}",
style=("danger" if is_off else "success")
))
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.append([InlineKeyboardButton("✎ RENAME SERVICE BUTTONS", callback_data="svcren_menu", style="success")])
 rows.append([InlineKeyboardButton("✎ NUMBERS PER SERVICE (1-6)", callback_data="svccnt_menu", style="primary")])
 rows.append([InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")])
 return rows
async def _zgt(update, context):
 if not _zi():
  await _zt()
 services = _zc2()
 if not services:
  await _RT(update,_znm, parse_mode=_PH, reply_markup=_zd())
  return
 _UD(context)["admin_svc_list"] = services
 rows = _z5(services)
 await _RT(update,
"⛩️️ <b>MANAGE SERVICES</b>\n\n"
"<blockquote>• = shown to users | ▲ = hidden from users\n"
"Tap a service to enable/disable it in GET NUMBER.\n\n"
"Design: System Settings → Menu Design</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(rows)
)
def _zar():
 flags = _zhk()
 buttons = []
 for key, label in _zm.items():
  enabled = flags.get(key, True)
  status = "•" if enabled else "▲"
  buttons.append(InlineKeyboardButton(
f"{status} {label}",
callback_data=f"togpay_{key}",
style=("success" if enabled else "danger")
))
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.append([InlineKeyboardButton("• MINIMUM WITHDRAW LIMITS", callback_data="minwd_menu", style="primary")])
 rows.append([InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")])
 return rows
def _ze6():
 amounts = _zfa()
 buttons = [
InlineKeyboardButton(f"{_zm[key]}: {amounts[key]:.0f} BDT", callback_data=f"selminwd_{key}", style="primary")
for key in _zm
]
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.append([InlineKeyboardButton("▲ BACK", callback_data="minwd_back", style="danger")])
 return rows
async def _zfd(update, context):
 rows = _zar()
 await _RT(update,
"• <b>PAYMENT SETUP</b>\n\n"
"<blockquote>• = shown to users | ▲ = hidden from withdraw list\n"
"Tap a payment method to turn it on/off, or tap MINIMUM WITHDRAW LIMITS to set each method's own minimum.</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(rows)
)
async def _zhl(update, context, key):
 _UD(context)["min_withdraw_mode"] = True
 _UD(context)["min_withdraw_target"] = key
 current = _zb6(key)
 await update.effective_message.reply_text(
f"• {_zm[key]} — CURRENT MINIMUM WITHDRAW: `{current:.0f} BDT`\n\n• SEND THE NEW MINIMUM (e.g. 50):",
parse_mode="Markdown",
reply_markup=_zb()
)
async def _zfj(update, context):
 _UD(context)["min_withdraw_mode"] = False
 key = _UD(context).get("min_withdraw_target")
 _UD(context)["min_withdraw_target"] = None
 if key not in _zm:
  await _RT(update,"▲ Session expired — please reopen MINIMUM WITHDRAW LIMITS.", reply_markup=_zd())
  return
 try:
  new_amount = float(update.message.text.strip())
  if new_amount <= 0:
   raise ValueError
 except (TypeError, ValueError):
  await _RT(update,"▲ INVALID AMOUNT! SEND A POSITIVE NUMBER, e.g. 50", reply_markup=_zd())
  return
 _znr(key, new_amount)
 await _RT(update,
f"• **MINIMUM WITHDRAW UPDATED**\n{_zm[key]} — NEW MINIMUM: `{new_amount:.0f} BDT`",
parse_mode="Markdown",
reply_markup=_zd()
)
def _zba():
 flags = _zny()
 buttons = []
 for key, label in _zah.items():
  enabled = flags.get(key, True)
  status = "•" if enabled else "▲"
  buttons.append(InlineKeyboardButton(
f"{status} {label}",
callback_data=f"togbtn_{key}",
style=("success" if enabled else "danger")
))
 rows = [buttons[i:i + 2] for i in range(0, len(buttons), 2)]
 rows.insert(0, [InlineKeyboardButton("✓ ALL ON", callback_data="btnall_on", style="success"),
InlineKeyboardButton("✕ ALL OFF", callback_data="btnall_off", style="danger")])
 rows.append([InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")])
 return rows
async def _zha(update, context):
 rows = _zba()
 await _RT(update,
"• <b>MANAGE BUTTONS</b>\n\n"
"<blockquote>• = visible in main menu | ▲ = hidden from main menu\n"
"Tap a button to show/hide it for users.</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(rows)
)
def _zbl():
 on = _zdw()
 v2 = _z4()
 return [
[InlineKeyboardButton(
f"{'•' if on else '▲'} OLD NUMBER DELETE: {'ON' if on else 'OFF'}",
callback_data="togoldnum",
style=("success" if on else "danger")
)],
[InlineKeyboardButton(
f"{'•' if v2 else '▲'} NUMBER TEMPLATE V2: {'ON' if v2 else 'OFF'}",
callback_data="togtplv2",
style=("success" if v2 else "danger")
)],
[InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")]
]
async def _zh1(update, context):
 await _RT(update,
"✎ <b>NUMBER MANAGE</b>\n\n"
"<blockquote>▲ OFF (default) = old number stays above when a user gets a NEW NUMBER\n"
"• ON = old number message is deleted automatically when a user gets a NEW NUMBER</blockquote>\n\n"
"<blockquote>• <b>NUMBER TEMPLATE V2</b>\n"
"▲ OFF (default) = normal message (country, range, number, status)\n"
"• ON = flag + NEW NUMBER header, platform button, number as a one-tap copy button, CHANGE COUNTRY, NEW NUMBER / OTP GROUP buttons, and a neat OTP RECEIVED message</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_zbl())
)
def _zc7():
 on = _zbq()
 return [
[InlineKeyboardButton(f"• REFER BONUS: {_zbg():.2f} BDT ✎", callback_data="refctl_bonus", style="primary")],
[InlineKeyboardButton(f"{'•' if on else '▲'} OTP COMMISSION: {'ON' if on else 'OFF'}", callback_data="refctl_tog", style=("success" if on else "danger"))],
[InlineKeyboardButton(f"• COMMISSION PER OTP: {_zcg():.2f} BDT ✎", callback_data="refctl_comm", style="primary")],
[InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")]
]
def _zfp():
 return (
"• <b>REFER CONTROL</b>\n\n"
f"<blockquote>• <b>REFER BONUS</b>\nA new user joins with someone's link → that person gets {_zbg():.2f} BDT.</blockquote>\n\n"
f"<blockquote>• <b>OTP COMMISSION</b> (OFF by default)\nEvery successful OTP of a referred user pays the referrer {_zcg():.2f} BDT extra (paid by the bot, not taken from the user).</blockquote>"
)
async def _zds(update, context):
 await _RT(update,
_zfp(), parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_zc7())
)
_zpy = {
"bonus": ("referral_bonus", "REFER BONUS"),
"comm": ("ref_commission", "COMMISSION PER OTP"),
}
async def _zm1(update, context):
 key = _UD(context).get("ref_input")
 _UD(context)["ref_input"] = None
 setting, label = _zpy[key]
 try:
  value = float(update.message.text.strip())
  if value < 0:
   raise ValueError
 except (TypeError, ValueError):
  await _RT(update,"▲ INVALID AMOUNT! SEND A NUMBER, e.g. 0.50", reply_markup=_zd())
  return
 _zoc(setting, value)
 await _RT(update,f"• {label} UPDATED: {value:.2f} BDT", reply_markup=_zd())
 await _zds(update, context)
_zbc       = "adv_tickets"
_z7  = "adv_scheduled_bc"
_zcu           = "adv_vip"
_z8  = "adv_compensation"
_za1   = "adv_admin_roles"
_zau     = "adv_audit_log"
_zbd       = "adv_loyalty"
_zdf       = "adv_heatmap"
_za8        = "adv_alerts"
_zn7       = "adv_rewards"
_zbp         = "adv_fraud"
_zf1 = [
{"key": "starter", "name": "• Starter",      "min_otps": 0,   "perks": "প্রতি OTP 0.30 Tk"},
{"key": "bronze",  "name": "• Bronze Level", "min_otps": 40,  "perks": "প্রতি OTP 0.30 Tk (আর ১০টি OTP হলে Silver)"},
{"key": "silver",  "name": "• Silver Level", "min_otps": 50,  "perks": "প্রতি OTP 0.40 Tk"},
{"key": "gold",    "name": "• Golden Level", "min_otps": 100, "perks": "প্রতি OTP 0.50 Tk"},
]
_zeo = {
"super":     {"name": "• Super Admin",    "perms": "all"},
"support":   {"name": "• Support",         "perms": ["tickets", "ban", "unban", "broadcast"]},
"finance":   {"name": "৳ Finance",         "perms": ["balance_add", "balance_remove", "withdraw_approve", "deposit_approve"]},
"moderator": {"name": "• Moderator",      "perms": ["ban", "unban", "tickets", "broadcast"]},
}
def _zs(section, default):
 d = _zc(section)
 return d if isinstance(d, type(default)) else default
def _zaj(section, data):
 _zf(data, section)
def _zat(admin_uid, action, target="", details=""):
 log = _zs(_zau, [])
 if not isinstance(log, list):
  log = []
 log.append({
"ts": datetime.now().isoformat(),
"admin": str(admin_uid),
"action": str(action)[:60],
"target": str(target)[:60],
"details": str(details)[:200],
})
 if len(log) > 1000:
  log = log[-1000:]
 _zaj(_zau, log)
def _zcb(uid):
 uid_s = str(uid)
 if int(uid) in ADMINS:
  return "super"
 roles = _zs(_za1, {})
 return roles.get(uid_s) if isinstance(roles, dict) else None
def _zkx(tid, status):
 tickets = _zs(_zbc, {})
 if tid in tickets:
  tickets[tid]["status"] = status
  tickets[tid]["updated"] = datetime.now().isoformat()
  _zaj(_zbc, tickets)
def _zh9():
 return [(tid, t) for tid, t in _zs(_zbc, {}).items() if t.get("status") == "open"]
def _zqb(text, when_iso, recurring="none"):
 items = _zs(_z7, [])
 if not isinstance(items, list):
  items = []
 items.append({
"id": ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)),
"text": str(text)[:4000],
"when": when_iso,
"recurring": recurring,
"sent_count": 0,
"last_sent": None,
})
 _zaj(_z7, items)
def _zes():
 return _zs(_z7, [])
def _zn3(sid):
 items = _zs(_z7, [])
 items = [s for s in items if s.get("id") != sid]
 _zaj(_z7, items)
def _zsk(uid):
 data = _zs(_zcu, {})
 return data.get(str(uid)) or {"tier": "starter", "upgraded_at": None}
def _zma(total_otps):
 cur = _zf1[0]
 for t in _zf1:
  if total_otps >= t["min_otps"]:
   cur = t
 return cur
def _zmb(uid):
 if not _zl5():
  return None
 total_o = _zfg(uid)
 new = _zma(total_o)
 cur = _zsk(uid)
 if cur.get("tier") != new["key"]:
  data = _zs(_zcu, {})
  data[str(uid)] = {"tier": new["key"], "upgraded_at": datetime.now().isoformat()}
  _zaj(_zcu, data)
  keys = [t["key"] for t in _zf1]
  if cur.get("tier") in keys and keys.index(new["key"]) > keys.index(cur.get("tier")):
   return new, cur
 return None
def _zrk(uid, number, range_text):
 data = _zs(_z8, {})
 if not isinstance(data, dict):
  data = {}
 data[number] = {"uid": str(uid), "taken_at": time.time(), "range": range_text}
 _zaj(_z8, data)
def _zqf(number):
 data = _zs(_z8, {})
 if isinstance(data, dict) and number in data:
  data.pop(number, None)
  _zaj(_z8, data)
def _zgn():
 s = _zc(_za)
 return {
"enabled": _zq("adv_compensation", False),
"timeout_min": int(s.get("adv_comp_timeout", 20)),
"bonus": float(s.get("adv_comp_bonus", 0.30)),
}
def _ze5(enabled=None, timeout_min=None, bonus=None):
 s = _zc(_za)
 if enabled is not None:
  _zl("adv_compensation", bool(enabled))
 if timeout_min is not None:
  s["adv_comp_timeout"] = int(timeout_min)
 if bonus is not None:
  s["adv_comp_bonus"] = float(bonus)
 _zf(s, _za)
def _zlq():
 return _zs(_za1, {})
def _zr5(uid, role):
 data = _zlq()
 data[str(uid)] = role
 _zaj(_za1, data)
def _zqx(uid):
 data = _zlq()
 data.pop(str(uid), None)
 _zaj(_za1, data)
def _zbs():
 s = _zc(_za)
 return {
"enabled": _zq("adv_daily_report", False),
"hour": int(s.get("adv_daily_hour", 23)),
"minute": int(s.get("adv_daily_minute", 0)),
"last_sent": s.get("adv_daily_last_sent", ""),
}
def _zhq(enabled=None, hour=None, minute=None):
 s = _zc(_za)
 if enabled is not None:
  _zl("adv_daily_report", bool(enabled))
 if hour is not None:
  s["adv_daily_hour"] = max(0, min(23, int(hour)))
 if minute is not None:
  s["adv_daily_minute"] = max(0, min(59, int(minute)))
 _zf(s, _za)
async def _zdp():
 users = _zc(_zk)
 today_n, today_o, seven_n, seven_o, tot_n, tot_o = _zdy()
 total_bal = sum(float(v.get("balance", 0)) for v in users.values())
 pend_wd = sum(1 for w in _zai().values() if w.get("status") == "pending")
 new_users_today = 0
 today_mid = _zb1()
 for u, v in users.items():
  pass
 return (
f"◷ <b>DAILY REPORT — {datetime.now().strftime('%Y-%m-%d %H:%M')}</b>\n"
f"━━━━━━━━━━━━━━━━━━━━\n\n"
f"<blockquote>≋ <b>TODAY</b>\n✎ Numbers: <b>{today_n}</b>\n• OTPs: <b>{today_o}</b>\n\n"
f"≋ <b>LAST 7 DAYS</b>\n✎ Numbers: <b>{seven_n}</b>\n• OTPs: <b>{seven_o}</b>\n\n"
f"• <b>ALL TIME</b>\n✎ Numbers: <b>{tot_n}</b>\n• OTPs: <b>{tot_o}</b>\n\n"
f"☏ Total users: <b>{len(users)}</b>\n▲ Banned: <b>{len(_zak())}</b>\n"
f"৳ Total balance: <b>{total_bal:.2f} BDT</b>\n◷ Pending withdraws: <b>{pend_wd}</b>\n\n"
f"• Open tickets: <b>{len(_zh9())}</b>\n"
f"✦ VIP users: <b>{len(_zs(_zcu, {}))}</b></blockquote>"
)
def _zjt(uid, points, reason):
 uid_s = str(uid)
 data = _zs(_zbd, {})
 if not isinstance(data, dict):
  data = {}
 rec = data.get(uid_s) or {"points": 0, "history": []}
 rec["points"] = int(rec.get("points", 0)) + int(points)
 rec["history"] = (rec.get("history") or [])[-20:] + [{"t": datetime.now().isoformat(), "pts": points, "reason": reason[:60]}]
 data[uid_s] = rec
 _zaj(_zbd, data)
def _za7():
 s = _zc(_za)
 return {
"on": _zq("adv_maintenance", False),
"until": s.get("adv_maintenance_until", 0),
"message": s.get("adv_maintenance_msg", "• বট এই মুহূর্তে মেইনটেনেন্স মোডে আছে। কিছুক্ষণ পর আবার চেষ্টা করুন।"),
}
def _zb8(on=None, until=None, message=None):
 s = _zc(_za)
 if on is not None:
  _zl("adv_maintenance", bool(on))
 if until is not None:
  s["adv_maintenance_until"] = int(until)
 if message is not None:
  s["adv_maintenance_msg"] = str(message)[:500]
 _zf(s, _za)
def _zju():
 data = _zs(_zdf, {})
 if not isinstance(data, dict):
  data = {"grid": [[0]*24 for _ in range(7)]}
 grid = data.get("grid")
 if not isinstance(grid, list) or len(grid) != 7:
  grid = [[0]*24 for _ in range(7)]
 now = datetime.now()
 grid[now.weekday()][now.hour] += 1
 data["grid"] = grid
 _zaj(_zdf, data)
def _zpm():
 try:
  import matplotlib
  matplotlib.use("Agg")
  import matplotlib.pyplot as plt
  from matplotlib.colors import LinearSegmentedColormap
  from matplotlib import font_manager as fm
 except ImportError:
  return None
 data = _zs(_zdf, {})
 grid = data.get("grid") if isinstance(data, dict) else None
 if not isinstance(grid, list) or len(grid) != 7:
  grid = [[0]*24 for _ in range(7)]
 try:
  fm.fontManager.addfont('/usr/share/fonts/truetype/chinese/NotoSansSC-Regular.ttf')
  plt.rcParams['font.sans-serif'] = ['Noto Sans SC', 'DejaVu Sans']
 except Exception:
  pass
 plt.rcParams['axes.unicode_minus'] = False
 fig, ax = plt.subplots(figsize=(12, 4), constrained_layout=True)
 cmap = LinearSegmentedColormap.from_list("heat", ["#1a1a2e", "#0f3460", "#e94560", "#ffd460"])
 im = ax.imshow(grid, cmap=cmap, aspect="auto", interpolation="nearest")
 days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
 ax.set_yticks(range(7)); ax.set_yticklabels(days)
 ax.set_xticks(range(0, 24, 2))
 ax.set_xticklabels([f"{h:02d}:00" for h in range(0, 24, 2)], rotation=45, ha="right")
 ax.set_xlabel("Hour of day")
 ax.set_title("User Activity Heatmap (last 7 days)")
 for i in range(7):
  for j in range(24):
   v = grid[i][j]
   if v > 0:
    ax.text(j, i, str(v), ha="center", va="center", color="white" if v < max(max(row) for row in grid)//2 else "black", fontsize=8)
 fig.colorbar(im, ax=ax, label="Actions")
 buf = io.BytesIO()
 fig.savefig(buf, format="png", dpi=80)
 plt.close(fig)
 buf.seek(0)
 buf.name = "heatmap.png"
 return buf
async def _zii(context):
 cfg = _zs(_za8, {"rules": {}, "history": [], "last_state": {}})
 if not isinstance(cfg, dict):
  cfg = {"rules": {}, "history": [], "last_state": {}}
 rules = cfg.get("rules") or {}
 history = cfg.get("history") or []
 last = cfg.get("last_state") or {}
 users = _zc(_zk)
 stats = _zc(_zhw)
 pend_wd = sum(1 for w in _zai().values() if w.get("status") == "pending")
 today_mid = _zb1()
 today_o = 0
 for s in stats.values():
  today_o += sum(1 for t in s.get("otps_received", []) if datetime.fromisoformat(t) >= today_mid)
 fired = []
 if rules.get("pend_wd_on", True) and pend_wd >= int(rules.get("pend_wd_max", 10)) and last.get("pend_wd_alerted_ot", 0) < time.time() - 3600:
  fired.append(f"◷ অনেকগুলো pending withdraw: <b>{pend_wd}</b> টা")
  last["pend_wd_alerted_ot"] = time.time()
 if rules.get("zero_otp_on", True) and 8 <= datetime.now().hour <= 23 and today_o == 0 and last.get("zero_otp_alerted_day", "") != datetime.now().strftime("%Y-%m-%d"):
  fired.append("▲ আজ এখনও কোনো OTP receive হয়নি — API সমস্যা হতে পারে")
  last["zero_otp_alerted_day"] = datetime.now().strftime("%Y-%m-%d")
 if rules.get("user_drop_on", True):
  last_count = last.get("user_count", len(users))
  if len(users) < last_count - 5 and last_count > 10:
   fired.append(f"≋ ইউজার কমেছে: {last_count} → {len(users)}")
  last["user_count"] = len(users)
 if rules.get("ban_spike_on", True):
  banned = len(_zak())
  if banned >= int(rules.get("ban_max", 20)) and last.get("ban_alerted_count", 0) < banned - 5:
   fired.append(f"▲ অনেক ইউজার banned হয়েছে: <b>{banned}</b>")
   last["ban_alerted_count"] = banned
 if fired:
  msg = "• <b>SMART ALERT</b>\n\n" + "\n".join(f"• {f}" for f in fired) + f"\n\n• {datetime.now().strftime('%H:%M')}"
  for aid in ADMINS:
   try:
    await context.bot.send_message(aid, msg, parse_mode=_PH)
   except Exception:
    pass
  history.append({"ts": datetime.now().isoformat(), "fired": fired})
  history = history[-50:]
 cfg["rules"] = rules
 cfg["history"] = history
 cfg["last_state"] = last
 _zaj(_za8, cfg)
def _zdb():
 s = _zc(_za)
 return {
"enabled": _zq("adv_surprise", True),
"min_pts": float(s.get("adv_surprise_min", 0.10)),
"max_pts": float(s.get("adv_surprise_max", 0.50)),
"chance": float(s.get("adv_surprise_chance", 0.05)),
}
def _zfe(enabled=None, min_pts=None, max_pts=None, chance=None):
 s = _zc(_za)
 if enabled is not None:
  _zl("adv_surprise", bool(enabled))
 if min_pts is not None:
  s["adv_surprise_min"] = float(min_pts)
 if max_pts is not None:
  s["adv_surprise_max"] = float(max_pts)
 if chance is not None:
  s["adv_surprise_chance"] = max(0.0, min(1.0, float(chance)))
 _zf(s, _za)
async def _zi4(context, uid):
 cfg = _zdb()
 if not cfg["enabled"]:
  return
 if random.random() > cfg["chance"]:
  return
 amount = round(random.uniform(cfg["min_pts"], cfg["max_pts"]), 2)
 if amount <= 0:
  return
 try:
  await _zw(uid, amount)
  _zjt(uid, 1, "Surprise reward")
  try:
   await context.bot.send_message(
int(uid),
f"❖ <b>SURPRISE REWARD!</b>\n\n<blockquote>আপনি সক্রিয় থাকার জন্য <b>{amount:.2f} BDT</b> বোনাস পেয়েছেন! ✦</blockquote>",
parse_mode=_PH
)
  except Exception:
   pass
 except Exception as e:
  print(f"[surprise] error: {e}")
async def _zkr(uid, number, otp_code):
 try:
  _zju()
  _zjt(uid, 1, "OTP received")
  _zqf(number)
  upgrade = _zmb(uid)
  if upgrade:
   new_tier, old_tier = upgrade
   try:
    pass
   except Exception:
    pass
 except Exception as e:
  print(f"[adv on_otp] error: {e}")
 return upgrade if 'upgrade' in locals() else None
async def _zbn(bot, uid, number, otp_code):
 upgrade = await _zkr(uid, number, otp_code)
 if upgrade:
  new_tier, old_tier = upgrade
  try:
   await bot.send_message(
int(uid),
_zj8("level_" + new_tier["key"], level=html.escape(new_tier["name"]), total=_zfg(uid), perks=html.escape(new_tier["perks"])),
parse_mode=_PH
)
  except Exception:
   pass
 await _zi4(bot, uid)
async def _zji(app):
 await asyncio.sleep(10)
 while True:
  try:
   items = _zes()
   now_dt = datetime.now()
   changed = False
   for s in items:
    try:
     when_dt = datetime.fromisoformat(s["when"])
    except Exception:
     continue
    due = when_dt <= now_dt
    if not due:
     continue
    if s.get("last_sent") and s.get("recurring") == "none":
     continue
    user_db = _zc(_zk)
    sent, fail = 0, 0
    for uid_s in list(user_db.keys()):
     try:
      await app.bot.send_message(int(uid_s), s["text"][:3500])
      sent += 1
     except Exception:
      fail += 1
     await asyncio.sleep(0.04)
    s["last_sent"] = now_dt.isoformat()
    s["sent_count"] = int(s.get("sent_count", 0)) + 1
    if s.get("recurring") == "daily":
     s["when"] = (when_dt + timedelta(days=1)).isoformat()
    elif s.get("recurring") == "weekly":
     s["when"] = (when_dt + timedelta(weeks=1)).isoformat()
    changed = True
    for aid in ADMINS:
     try:
      await app.bot.send_message(aid, f"◷ Scheduled broadcast sent.\n✓ {sent} | ✕ {fail}", parse_mode=_PH)
     except Exception:
      pass
   if changed:
    _zaj(_z7, items)
  except Exception as e:
   print(f"[adv sched bc] error: {e}")
  await asyncio.sleep(30)
async def _zjl(app):
 await asyncio.sleep(15)
 while True:
  try:
   cfg = _zgn()
   if not cfg["enabled"]:
    await asyncio.sleep(60)
    continue
   data = _zs(_z8, {})
   if not isinstance(data, dict):
    data = {}
   now = time.time()
   timeout_s = cfg["timeout_min"] * 60
   bonus = cfg["bonus"]
   to_remove = []
   for num, info in list(data.items()):
    try:
     if now - float(info.get("taken_at", 0)) < timeout_s:
      continue
     uid = int(info.get("uid", 0))
     if uid <= 0:
      to_remove.append(num); continue
     await _zw(uid, bonus)
     _zjt(uid, 2, "Auto-compensation (no OTP)")
     try:
      await app.bot.send_message(
uid,
f"• <b>AUTO-COMPENSATION</b>\n\n"
f"<blockquote>আপনার নাম্বার <code>+{html.escape(str(num))}</code> এর জন্য {cfg['timeout_min']} মিনিটে OTP আসেনি।\n"
f"তাই আপনাকে <b>{bonus:.2f} BDT</b> ক্ষতিপূরণ দেওয়া হলো।</blockquote>",
parse_mode=_PH
)
     except Exception:
      pass
     to_remove.append(num)
    except Exception as e:
     print(f"[adv comp] item error: {e}")
     to_remove.append(num)
   if to_remove:
    for n in to_remove:
     data.pop(n, None)
    _zaj(_z8, data)
  except Exception as e:
   print(f"[adv comp loop] error: {e}")
  await asyncio.sleep(60)
async def _zjk(app):
 await asyncio.sleep(20)
 while True:
  try:
   cfg = _zbs()
   if not cfg["enabled"]:
    await asyncio.sleep(300)
    continue
   now = datetime.now()
   today_key = now.strftime("%Y-%m-%d")
   already_sent = cfg["last_sent"] == today_key
   if not already_sent and now.hour == cfg["hour"] and now.minute >= cfg["minute"]:
    try:
     report = await _zdp()
     for aid in ADMINS:
      try:
       await app.bot.send_message(aid, report, parse_mode=_PH)
      except Exception:
       pass
     s = _zc(_za)
     s["adv_daily_last_sent"] = today_key
     _zf(s, _za)
     _zat(0, "AUTO_DAILY_REPORT_SENT", "", "")
    except Exception as e:
     print(f"[adv daily] error: {e}")
  except Exception as e:
   print(f"[adv daily loop] error: {e}")
  await asyncio.sleep(300)
async def _zkk(app):
 await asyncio.sleep(5)
 while True:
  try:
   cfg = _za7()
   if cfg["on"] and cfg["until"]:
    if time.time() > int(cfg["until"]):
     _zb8(on=False, until=0)
     for aid in ADMINS:
      try:
       await app.bot.send_message(aid, "• Maintenance mode স্বয়ংক্রিয়ভাবে বন্ধ হয়েছে।")
      except Exception:
       pass
  except Exception:
   pass
  await asyncio.sleep(30)
async def _zjh(app):
 await asyncio.sleep(30)
 while True:
  try:
   await _zii(app)
  except Exception as e:
   print(f"[adv alerts loop] error: {e}")
  await asyncio.sleep(300)
_zqm = "|JeWF01!$>Nk#wx0RR9200961|JwjV01*oe4-5(s4-O9#5)l*`DjOLW7a21oCLSt0H9tN(H99#%OJGq$M_NcZI#Y2}T4QEwY->PJc7AkdePC&8XaCy(Lje*K6B!m6F&i5(XGJ<iXJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ=<;XJ`Mw01*fQssTU)0U`hb5di}c0sq7R8UO$S0|5a50000000000000970Rja82LHqWKo9@|0RsXA1Oo;I0|NsE0RRC40{{dOAu$CKK~WPTVR15nkp>h(p|QauGg8sv6=LutLvmAs@g+24bCRO}!~huq00RL50RR910000000000009C61O@-Z03#6r0RRF60RRF60RaI3000000Rj;N5+N}JK@%cTGD30x+5ij#0RRFK0}%i}09$(ORN}Z+u3f8&>{YQ{)|P@XUCUA`aYlyJ#da$AuH~hmpcOT2S7MC>S7M}8=9pB9;3~$tgGMT>wR-BBWnMZS3LPoNT+o_7O3uYfqDh)MwJgX~<W-}S8XAU@oK~W#rIo0v)ET>9inIpRnFN7bdTd+_X{`XwS!rc?AK^nz!3(nLF+rdWD&S(6OMdyHi*@TyKud3f<wdF>2sAZp)j*mYyHP5#p=3Cq6b7pyz^UaUaZ6lDh5*wcIjXMSLsVDIbdBURfg*Du_oE+%mj};BW96VAZ(Suq9co<U)P@yt(x$r^uBR$9tx49ZYQt&*F^Zb*wK$+6yA?Gf+JLSqaaIC~kUO0e(lA1dS8~&_@aY?UDTw%Duf%9JS1xMnZtb#~*;{xc8sJr4;t01R>p{rQP9H07F-Be+%c~PalZhtCq?%Ss`5!<rOF-DRhB2=6mDrE)<1`kL-*z=pDr_4KmW0vv-k8OAE^2N&KE)N84KW;<u4uDCDp1yTX{5_yODP9R*5OwXFae0qV_tq~HKV~M03hO$p4t%+8VWj)HW;rnW5n4ovJyvn-M6_}Mu+EAW=k5Vb_TmOBA5|Qm1?Tuu2g}V0t}emh>grCDO~2S41@tdF(e_i8`fpzvj)gq)}lxaODee9n0fq^YMCGSX0+}sLuZs$Wz<GBIvN2rIchr{DR|GAQQDCvI+MLsG^sk8ni$xwt75o{?9-K8S7N5PidqN)tShllI@8ckEm}1k+SDnjqd}npM5~f$-+6{HxD}JkM_QccdYuilWa2<*gEX_>%HEW=E2urJ(>w0QhDK^}Q;c+=ZCqDky$=tvg=1Kxjb!Hlv0+oi_;sunGRqVyucpUsdQ^6mT`sosxUR)p71c;aD}brSYQbpGSC**p<Qg_AaZ2KHvaW5(2NWn+$D>xkj1jddHLyDh%Pd-Bnj@4`wzqEsWlmSMWnrT@CYXw0)}w7U^;UdECL8Nds|FfZkcvWwDsXFB%ZT9e$@Qlx?YO3xO+_ONt02fU(mgX)XagM33KTn2p~0wR4k!eJk*yv%^VWwf4bqfhEN7_{2C|T7GutGIf+<KY@uP1}M>uL>i*dtR7Uql`cBPvj;EY$MAzW*ULhpyHfR!5345ZquHK}M`5<?9;)mM6&86Z~?nvg1Sitll$j8yW})PX=(71*odqZ9>d!n&grv=T)|F;Wdq^sET0MG=-%MIaV91l3JSk`6)Erki5hgj=Y8yh<OS<v6Ilw}wZCJt9!Nsz-lXt(%91a>cv%6x&(}pbvt|nQRTtnpYPld3=rLGf1+K5RIJRVEc-mKXRhUAqUSR0!N^zx3iENl!^Q`kd8yYC_0)-<Aq)L&Aiwj7HHu6?HOCGGf1xGqNGnFa-uUgU@~e-GPW5?p2oWO7;1(Vr<RP6J8Y(p9}kiD7^XB+6(KzhYemABbFDI#F{eR7y0I4B+whvR*hmII`BvyylciQmh?RfMDt%s3dt9AH4I=ThZC-}=l1IwYGQb>T8rE52sdPpuv+qr#=98M-#&Rp7mz3b|SuM3|cJTG)THCa{Ns~DluPq#ajp>-BXvkz@4LMJ5R&$Jsfhkk1Wm)k+*jLc{)A{Gr9EznHSrvtI#29Hy071y3MJ7HfV667KoKo46B0E;W<#9{R26|8ehJ1}pG#etb-WF4lnwY05aMS~mz><T^HLTg}nk<zcD$$Nyjp)8s8tY2H@glmWrxn`cR}~{_kTYG13Dwm&sl@?YR}HGzrtElmy$)7IQo94zmAX`$B1Lf0wj<zVW5<(}^$Igd+uAE!;lU^yUs{`<C)Sn4R~5T21&hEkMp;h$r%^(WhA8;4N@Xv>aj=&UY%>GYX<L>usuHD!4%*diEh36R<psKWQ7$8m<8XlliaC{l>NTz&d@pX%z8?_MvN3!PUSht~dwGMa5_LM(Y*K}>StZrvCCdBjQE7CX<$18jrYkHvOSpSzWi90;Ra802z}~HJu+JDI0(uj;u81t8831l=R<pQ-?Q1(CqXqmV*H#;}viN965)PFuaU5e|SnYE&wgJIC1w_{O5vPeNI8)TuLn&HPaTHy#@}(r=Y<3inFQsv#MY_?k4|zB72?^MBq48T$YjB}iin`<j(u>39Sk)Vt05|ldxRuzux#nE*DCJt^;^fOLtgFjX7XpZ&9+WjSMK#f5DMFeM!(mz17PvWG4QrE;LukVdt30u3D;_r}aB0Zp(|WwtVaA)%46h4d)^=FAPvo6x`#vJjkR&9IhO%RuB8;t?QmN`-xk-=}B8qFvLvr@*lsa~;t4<)3E~Eq7tzOS<2;8q)VO%i5G>17JwRq*A%*hCCcBJKl2Ahst=xXd0#wZM+?HhHbW4O;+wATGaD9RA_G{XQ_Rk2nPme^Ngja+8C6nO1qZG|x(4r9L5wlvLoQa1|vXRk^!DRJc)9mN-n@ZlYpkZM)6_N=R0xou?19FOTcR~}sVk3Cg&Ye#1z>@X?IFl}}tApGihcNT)_c{E4tdePR-GP!0v$5X9ddH(<=Kh=17Pnm?a#lXn|v!^+cTL2GgxP@UJM{F};vUIE5s;mb+F|Bjims=}N-k6?siomwyi~-!z*6ePga1Shi=zG-_#O%tMV1s;V@~MJmjNwX#!NT{e$C6`=*#7{k6p3+fBKXHf8er*0hE8H*AdYZAIM|w)ZXS3UE)xtJ2b;Z3{LA6N3btA1U!e0J(y_~ua(byWwU9_#lO9zZpq))L){xE0<p5>)NEpQ|RD-eaO+>{4f_*9R=kBy+VSG#*IuFXbjfHy*^;Q_88%5<Djf0=9Da2rRvH%m5Y?baQ<Ca)u>0gBSY5?X#xZ5?lr5-##Dah1UnTAGzi5MjPD3V=D;~dx>mYm0vE=~TK%%q6oDH2|~!;V3Xwg!i73ePZ&n5aEPRO?r^AID#M>*T#~wU+lrn$_a534+*|>^f3-uT5(xIZ`&PjxdOq&B`&53CBZR{{W4g&Un1>^JFnnrxn!|*33mZRfPy-8n-no0EKC5n{{>CnNy{6jEc_Uxma>U(Kn@DDYeBtJRz$-Yj#7-4%LmvO(sSI)x(t_slo0k6q^THVO%hyYHe9@EkaGX>so-Tj%79FLjz6PU%jyalFRy2lx@DOMI9#6kz43mFx=y6T23U1@ak!)xFiH%no{i}BP8uu&&4HUpvTUZmU$#TcPHmSYRAKrYTD6+Fh|f;EoF0g7?VZU+MD7KtoGtW05Cl|jMlfBcI#Mm^JUt2Q*2Pp@E;Cpt71<1qa~zjKqP0etGPn-rNpgu3&cUg3|E|*Hi_97VV7}U)osyw3ds9I!^1`QnAgmo7CMUM{ERzIhn-g_bge5+F)UbFSh9EOD>as?rxnGHcN@4Kl-&67Wm_QZL9V*Hc7wxllEe&-y8cy%ZF2U{&bqHvt@~7t>yVMn8{p$R*IdqWW53v+Ov5WjDH!D##wkZF<2cuuPDO1YhEdA#jGx6>lSSt^(T0Y(Ipyo)ZD_-hC8|zH$R27^2^!;yCy=V!h9{e;I%bK;i)-iRD$UAQ8P0Y!ZWjSXmE9OK58;<O;8r+WZmOD=`3N)Kx?rAuxYUXabFe#%V{NlVx*3Qt@4a_poU_1Mb_qNMP88=l(b0jj&i-BLX%n6@xCEUCy)kU55;A~Jop&|Mjmq*<O}a%A0HH_9g~aWmYgds~L*yKR>r)~aQ=3*NL+MMU!$|y!$`lX_9ddmuf9AY?RO$^k3WTJ5yC=ont0HT6w<JH6vz5ng_2{6;7&_87=?jx2m?1_6AAd^P=id+hqT@cZ#q_E)$2WXcO|{JVo5OeJ)S9x%5nvVtQPi;}wryX^1~l(eGslL^ai3EsZ?)%2^5}Fus<@~4!y{ieAlLxMxui{c6WO*_YUu{M71+&o)Tme*w>46`I?~WsfJW2_BMd0{(x8B9E+;E0=GR_jrGuEx4Q$An6qUueaiAHjvc;sxG?SQ76@e6!hK04F$0%xrnGJ)HMveKmr9*31X7cG(C^gHSstTG6GY~M;+TryS!$R8TJA?}UQZ)@t-8);_9zsaSIrOgKmX@z(BWRU~-#gOsFyZ%24kn#Q9IK4zdS<z~GRG;|GFc7UUoF#e4G0-Emv+T3We@RZBR#rN?OX1*rdGBvLd%bfn+H96Qyf$zutuN)@-`K*sOw8s@%<Yh+*(M;RT%(xss8|0G9x622w{UmOJUB=<TD=B6tQ=>2p9xEh}Tvb&bq0xv5%FRPeY248%V%LrI?&@sL3^}#P}5Uz|MtaOl0G6Mf*1hB3be03=kf}t#M_K_7fUXeibBqFidUcjzmAi=hPKFN3}-<zx%Y@vPcpj3Djo>y^K;T0)%RFzgqLRoIV>zzK}vBjy4iTnZO4gZ;<UzDJ0%CcO5k2x{4@-%EDO3RXH>t=T2@?LRF8$(y;gy&B(d%qU9svA%=i=uRxamW^`Z!Zh&BCxU8(UE?uH~sN#)bEth5u%1*;Nkyesl4oF?*Jd)`gVS1lh%)JHWnpaLy3}HY$OB!N0$)3$*IL6xb(zD<88)`(GoNZiY!DJ<fBLL9xEJj6e3cHdI?L)TB#GLOTNQv^QoD=FzUw{0=TgLFY1gnC$&$<5qnWn=LolbG33iF1n(LaYHBRc{~*V2P-FJdT@JV8O_4UF@9)#HuA`e)RZOdV?g_{(`BK)n7Nd|1E+v^b6PMGzK+44l|*ytPXh-Zmme%eR>O(aUABCY!VIyg%doeF*7DUs!lks85Bp&uY_HP6i(gJ#$edsGTH^Mm)!;uAVEDnuV4-V0;XD4ti&}qDONyLkS}ROf{QZIPnPOJ!rA4QVw4an0E`2Rs7Or*2Z0L>6miFlafzURU(^~)r5owMH$nXz%)O*G0;g4fBk~HWr)=VxQx-h=Qc7En18f`LuF(*a8&w?Q{Kx;1Fj8mt|L0s6N)q)oL6&KV>;9kQWo4$WlpqCYJ;s!hY3v>U_)z2$qPn#mbIixS=T$(Sz@`7IHkzejm@P7SPn}ro|Q=DA+Ty1OS7tIu}abGbfr=AMN>`-9<Rguqw}o6W6sPr_NbQP)<k&;M<8VS)-3n(+(xM6V0P<5hBuwCnA5!%j~r#xM{T_=hle~o#O03pG?e(Xyv%4_Q~us`U;Jqp)@w)c48Bzw;NulB-2LJ3tV?4o#<?Z4%Dq7(nMmhcVC(_TJt{4y4y;b#(A$RFv1V409Q6(RR%1ymrQ;-w0PoyVyN2`<UFOzAB$17~(%cW8D`Jj?RIwl(4I-CiCmi~&IjP%Q*yMg@$U=T*oXdYrw-YFk5_KIbq_kU)6|<gjM=slpR(-w1a!)8n2Rj3%-{PN!Ng>dtLkx<nI@zOPSz50PyOt?+E})}rkPg2**00_o5vWs_C#5a+q60Oe$sUr#41)(;b^VXZyxcC=yfxBiEMt^w=)jNH6&D>{Cwgk}tCc8$8zNUS6P|-X`_o)J36|DEbdMp=u5v3MibvpG!{X^~im?t{WZ-L$nXf?)FWu9@7(z0-V@l5)H+ECnw-LKBTa{KN-#9&oQ&Vr0V7#ilplQvV3Jvn}aQQipm=MD{WYV@xB&*6l5W}%OJ63$YWPA1KgZPoCA3EnnafeLnoqN)@iyD6oJeb*YO{+4*#F6Qm>*LB<>XPuqFa?xz4UQ>BwkF`bdE`3iaZDx3fr4mKUL+9~Y{<mnQAVtK0aKmh&%mLWTPr+=mtD<5OK~o_5Q2JuT>Q2lI;3jrnXVieTVTHm4#WG<{7y&HEH}?;C-m?QCBKxg%SpF0`H$!O3Wl~5sa9q!jWTqm6B)rA#ELX%IeKkdPj1UkK2w#5APjF^$~zCGGsGbf&!O_L$e<n0xvr^WE46u4YykGFiDXfL<c`g#{OYwJV|uNUlHs-Rz&&|S?LsOy2P404dSe-?ym{1U{TO!bQ`*AT%bhf+8Xai3=FgNX4xK&442)Ko-J;DZeJY0_(J_rGtSF&EMG4l5!m36^D+bCs((=F@c0K9lT+oVERy34=W{lvBVvii%>e56QV2V}I;yUWR#YVK!U9@?rz8xqMl{#c+G=VkI$Wg;}6?L3zUCMxRHW(iCJ8492_+Kdl6`v%nD;8s#Y7#!{>s;C6?%Hg`moFS8h#GD{r4ron8;6;jmMj1W-j=y(IdS4KQ@G6^hF>DuG+Oh6oK{zK&0KKhXgQV6SHEh!kwXogvqd0gkREKEkF`a-&2=w>3OQmmz|9U`6E(D`Wf(vX80oL+QK}IKJ6s>ThUXq)M@nXXH#|+^cx#1Ugy&H}w!D(sCXOcx806_n-Sf`;xy#5x>rPIy#M*a(i;MflxVdQxL|F3V<1N!2v0CrK_-mj@qDam`0R|45jQ9E0e*tMe=OK3HGe~lIvPl|#)Y7s>>`Q8gEHk#9epP$$<IjDfb0-vFc0~i<u4(&DA$pbuX)Q}eiZJ*f8ta=_<@-_@m^wHz1?*I8MS3eq2?bbb-lt!oBMmr$$^zZSf)X;wPIc&OPRhz2UTDr@I;aQttS&chvGG<&+erXmIxc_Vtu7UR7>OWb%E&Oe8WGyE)a~e>TV~D|05ocSw56xAkiYQdW7n05BkN2p!E9^=StShk=yuI@S%y<fXZQn?lf+bUrzoJ<r;6`BLn37m{-@`+u%|e*iEUwVGOipc)D3cUs#u_k#u%}oLG{IBIHosbm1WVNP<jdl!vQBE4q|hR57vs2vp*u71sa+<@-LGdxYJ&}bTpNq8gio~jEy(VFE#j2iHX3@`cdZ!*#K|3tecJ=T4JjD9dLE5vgFJ3=*NzJ#%?JICsI%8QoK^!?wxy5Cxy5e3<;%VwrCHXd3|Y2^8Wx=(;xBZBe}Di0e~LVZ@NVK#~~j2it^!#oaUUjzLGsTzO_@IlN4SYYg$`*BHeO7s8EjdTTUpf0=_fWk2SK$z9brVQC)mrl{50W^WnJr2*{knO&Dx@RVR-Kk}iS9qp|Bp#x$!q4R6SI$;Z?DS6(;QJ)Sejst`pJrB{00nxtt}D_6x(oKc{oF11pki;Rk?6&4MaWT8BH1QD8Wu4;u3YKw}cCld(>B<bFzh{?gor3f~XcZ{F^0Gf8$1oA5Lss`%aDij%PRDI>*7+t8hF!&QRe9HLQmt#OHkyBt+Taw-CqA?t4D!-WSD~x$P>har3aNY|tsnl(n%HySN>3+@lQ1IoHuwN4-mOJZ=R@KYLac?9@W0AngO~LD4SaC?>g(L7CRR#*^Fn@Zae`uWsVT`C_%aX%yYMGRiOW9lV;ZG{Am^lmB8m3*+GtGnX6WWhFZ^Uk1NFb6#(-H;8O?~NU%fO71uPcLs2*Io@{i1>QxuBFRGP)}^NLIx>^QZb$f#fDxE(0A-Nae=0k0XB-b=z8Zlf>cC%A^)&04{Yo&0U@pr-bCoZ+QUcx#aMfK-GxQeL<~(#HWtTW(+u!k<@v$131Xr-m<tHE+TLoB#hoe)M_)2mTS{+)s6tMMxjt-V0HDSG3{Dnz>Y=Y7lu||d1Uh8Gld`UR@eG`k;lyhYo1+HH(z=zw$R((yr`jCRl{R!_xaW1oxD#jNIGVh@JoNO>6c-C!e&`isBZrNgo@FQc-leXo^pSur@v}i?g%_bD)EMuxw+l;^a7XR_cFZ90W3W>tS(t`-9p}u@wRC=9msqKz+wkrMH)8`XB3O5F{vL)=2e;pje+y2T1$aS-Vw5w`L@lCdap|A$1d3Vsr92It7eg@1I~4-Pa^B-M7U#(cckSxQZNYYcC0xv{W>tm_JQ$@YO{`44TFuUK+X;@MHx^z-m;Tzx1b7ks=O-e%Hx=CgH140bxvR%x)WAt!zswn9BZXt@zi&f=PzvyyK^q6diJHpyH}->1(qVGRc?n$^Y<3dZ*tMMsRZ@xXp;P=F2hG)a=j~GhH)GatWRpjVyZV&$*JtM(Yqrn1E)+>Wrn?qmws2Pxs6XO$~13?Ql)VuBmV%%PyYbsi(xO1WO8$Xn(0+UZ#I4fDx=ibf8*tIp165&n6mw<Fil^UyA|q5<Bq6TN~s={L#0<4){OwjuH^=a%T*wXGy@o@B8iIbT3ujeItNm$G7TsTTS>~tD0V%oR^rX=w2-eiRR>W@$r{LoNXRvYnnmp)Yq>;dKx3}7?Z*XccubPq!~h!(wT&CKv-oa*@oGGd#YR}3+SJoDvsrj*5*Aj@uFaZu<<(*V01J%(tTB#oPI-FMZ+@Bpx^2GImQheE)2U(9esx|GY$bRSRX!WBV0(eRQsQN4JT9lG=}rBgd#Tt(9kWP~l7+zl0D5cIu$cO9RcXnjZj0zKx20iyu!RJ%%7YxI!#_-lVoo#uop7;VSjvka0cBDSaD6&rk-y@$w=%R>{vnH;NfRjMBn>cq>sze~^U9`MlD{hSQE;g~<f0Y9<<p<bk8ZV@z}gu2j85YMNeEtJ*c^U%uT}|Z00gl*)LeE_F$~SZt}Nl4a*UGgoQz{1I`kH@d6lCffY&+G6rUO4t9`?kQoscBtbuv3F|OS)So|v0{5EMF*4H4g>7Bl{Hp~xtdPuKN61cgJB?z$)7DMI?deC0vs6G>_;E|RYC)ieWmw#}aTie8A3IJ|x$Uc<CpAtbc8A7z6WpwG=(z3Z+ucvZS>f+!INfA{JhsXsx!)}l$Sdc1#^{S}*+Z(CEy6zAi0R8G-ZeRe75DkKiQpba}+IG{KmRo*xQ_Kh&b*zi{-YcZLwm6wSA^kvirUmSQLZJ!=r4PhuCzVO_DOO*Y&Yv)At1NXDGTk=~+;^}EBlczNYOUInme)51TSMT?H7Y(AsZJyWz8%{5FR=t@eREuS@!jp$$Df*`j$(8f)1@&FF_V;NxC9WoduD>FG77d=I%8Up?u-sW*8@4*8-7(d{{UL6>86Y`0_rlSM#g{Ps+N*D4?bN;@_@L<y+n5@ag9bgfxo|{A30t{IKb;&TbJV>OI$mnC_<W@LmkCuam#R`DMo}g4Qlv-KvF@FoP0RfsjSX9CoQU|_={u$b*RcO8pU&v4hpU@fV!F)Bxop{uPNm~$JkSLTsN8dq#Wn^M&C10*5%^vav$L(g`rSNm-6#=_U>yy*@-R6^OOMRzG!fuLC)l5M&Mv5^r)MQ+9k05DuQ*zbn#=-c;w{EutLT%<QZS&1rTu9@%-2N3e9de0DUsvpi$!EmZ#!&UvY}sa%96$%ka0}ITgM1q@{u3epf=L*0rr~A)IC@7002bC5bK}D&rvS>005-e`4b+&yiKd9^w{)V;gkq-hykQd+Rj_s^=Tga8AQDA_ja8Q%_*e6yb*HyjZX##t1rQvF^Bi#j5klfDcB^8vg)@J=CF)x*!<k=A@aKz9uK!))k?7;u5A0*R3xblyek><ZOG>u2YZ&QX8r7OHT-ubkVvV)fO9w`cRluMI&=~QfTAzqA=-GKuDv+Qg_XI+eH@kF+~`{l?3Cibw8bXSkENN*ark?Mn!7deWAU!ihtq6+^j|loNZX$N~~*Jjm6?{CzPKwcwzE7kD;$CExTM>qQ(n6Ovp#3;-81@6qCUuk@GC?@r(kV_&=p*+1!|g(I?D2-#k=h_rtUmoo)DxMHOXOP5?U-)YjxbXx0m`3?-Ehm}ks#Hm^5lfL?b#SjW`SZ58fiTzpR0{{S@Y)K2u<6Uh$>@YY#5XKW(#X@S4goL094ZhJ(6RUQapa(easYc9^r-(85}^2ZwBH$_p`=T(+gmTv|SSr^IzelD7NRv&KZZEiVr6ud@BEtoLC1-(GVl%2OUZe;vNZ0qx_jvv94-73q6kqBu3_+uRx)St*wcl<tEThkT^404CKs>=)XH0)Xf1TG6R75*UDHE1LdOh<;reGavcZmn+$2EZq`y=ZXUc%Ce;%7anrYfdX-wLfhr?4getUSr(WHyGxI_DLf=xa1=pG&Qc*_TzW@3c}+TD>cNyHavtArr968ZJ)y4j@sQN+5ig2GV8trA5PTMs!0?5<~3kH2^HpJVh%-V+i_M^5zmPe*LvrzaO9Wh(b}wX^IFRBALwJ0HE;f*9)%*959w}FX^3UDpA8(Gr#msGOl^QwvONuDlcH<%%NGur=i$>S?w|ZoQ;IkMeb#+H+fMn0`evykkf&NDkn{`j8D&xhqu}=xg~v7A`InS9&;oQHN@C{Xc>ze2sOoW4wTP}uvVuFBxn*Z&mbbKz9(FDM(V(qJ(Gm;=0d@d(q*3Bm!jk7bHm2Q+L;xCA(s;`(q%FiGD`PQV=-=Gpv2A#Fhy%-&9S2ie)8Szt^}zk<Lz7(`d~*9-`DH>_V~Al84#yhQ<PG<t1t+ClZP}}*tcWP^M8q&qkI|FLX}dlnBoYX&o0%I$ml*jPDp{Ni=ljyv%L>BrWHXR+gQEWcn#(zkl`fC*IDB6T#`_cLy(*T2IXcy??+b97c97+@8v1EMYopSu4e0HLRv6H2P-Tq|N>IFxde<$xze>Fp$S(}IXqnF<;AfPu$)vHRdfSUw=8U0L8T79|d&An(m5ZyXILh~|&iFusR3eOOBasHYq@Mk$%sUm!Mdh$F0L8f&Y<h~f-6RS;;g7Z{wQ(WSS}2br`_`YsKWXn-4;!KLDIT@gSW9V7xvgU#DDy5sq_~ZP&1)dF9PNyl{{R*}JNs8RH{;#Q7mizJ@EdozNl`Fcl;hVL(x7>zZ|cY&I@kLod?|@-Fi1J?j8dO=Ydgu7;~&8}BpiZzV!1baR)ubt!$_@DQZQQ;wPk9Sc3{4@6E1`Q08LL{b6Gq-DK4%Wa+w*<rvkNn2^cYXJnV8xjSr<>Tv_MjManPt*%lcsp**P}^AIpd9X+Zo=a$&>KzSH~IkA#GsP>#WW*n;{50E*baSK<nxiLEffsjX9kKoRIF2cpdE-l~@K-_~;#Ohd`$u$jqbva)aV!=*EdQv>qb!yjMXl<_z)L>wdCU*v;&!?0C2H33V+Z1mQ;+C{~GG;yLOQy`3>P118gCv32W2GuWD^;_a3YsFC%m^5+qe^-^xfMnjgVzR>fO8X_sKit2wv#IijwL$(0Nf|us{Br3r_D<cDy2abbc+5;9GA1O_}d=!Ff%^noSkxLWpKn(HpBI&F^IX^(X)$OlUhtLiYY5$j8o2ht5!v4VDk8R*Lt*ez3MLKhA-*o9dWHDIH26?T25(<(rZveh&L2Dt|EzZg5Q;9$;HroAezp(zLImP<sF49&1l?cUU5kra;pShp*O7H?=yrzOFn>6EqHa!+YVIZO#EyyTXuXp8!$*5&PJ|(YFNy&yQQswmZU`-TJpxY9{ZC=j?8tYz{PcSPm1aq+o0$uffNm@LGN9fTUMTCOX;L=WstB3;LZgG>hbPm=5hu!3N!+S%ZSS}V;c-_LW&tDVi9xdb`@4L+nL5|tzA5BSI{<qnr=QAqgh#)_FV-TU`W0MRrVVFYOuz{(vw=qPmz9mQx?%(D8!OS%l_ui=~g6zQlzmRYobJ-h6Rv?!9KfHXR?Yj;zb<H>*gjm#y=`0w6VaLkbup#FU9WySv+w!Bgvp_;Ew+Q+Oo^)rhu{H5HT+-3yD~^a07Osaa$`XOjCjixh6nQwli5V2_?0el1!KY3IN|-Xl~MoVwA9DeK}ZY4{E8yhF+Iz8VVz1%ts0|8fZmZm<0lmj{V8Rk$?u88ewLQmo3Z=`V5cOwdt>n_SfL?mYq9fQr~FDHxbXF{c7AhiNOS*vyeNLH9T@iE}bX0kT4{IHX!d@+}Pc;#?3NuQZ%b_*JBmQVwP4Si@gL4Rk`^^XH=`UG@<iXImxOMQ%rO^QGv}T3*oS7wA9kkQ&14AiXb{rV^YB5aaQDGr7<X&*1HvW(1gLM<;4muGU36Z+b)8KDduc+rY)0d6IwRf0Yu_*v=%(e@e_sjsJC4OJZ<BZ5X!vVx`1m*j?Ltwg63xOhjM;&%J6H(Qq6_aIL=Sfy(mDV3IH8|s3Qk8Q;H2d?Y|C#oA~lb!2bYF1#H{!>q~GNC{+Idyy|K$twfoUAOxR@f2;h^ZEpM%%Kre%&t2B8VIh1xML-xeZ3yO5kag3oMxQFRA%|^7^~>fP=DTj06*%fT&~Xc?!LB`OGlQP>4ImiSn0dyu@vkK$o=#)6I*}x56+loZ2J$$-UH<^6sMFSidwdzWZQa7-R>ldfcOw(5pbU~ew7i#A>AcCGL!Z*Jor|2YEPYOBC2)Jvyny_?M%_u}Ss&SO57vPES(iQ(2)X{IC;L*2F+*XR&n`@=q=QSu?xgsn13eUSkIIs|x}6~;FkI+J8`X%{9Zd&{d~sW;%N^^VK1{o5Qy9|VV6CghcOh8(^I8VdHn8x&-OWhZxQ1|qXzj?SJ%wqZuHVMw?Tao+=?Ak5<}3yVq>PMHaBy3RqF0GybvrUR!K3m5I#zUd7aR|W0}FrCN`IDi2llObIWop>Cmdz^GjPeGl&i(4I*w|ySvX#U8&=BQLBx~BiGYv~IvoiA0G;SF5U72sXD9MQ>!vFqPl#jIt4_b0=Rs?5eiMV*u+NM9RHe&M$tH^=Y=;cEs$#jWI{K&{Dx^_J#Zjs>dj;|iMKJ{7v?m6DRGJxFYB!~!TQNzEMzrj1jJ=I{=x*L4<{ZoU)`h+NFZjUpG_*}J>Z830nWWHdQ52Cr<Pqp;wF%4RWdrF(k7d@}6RD?RK&Sv3pUSG98IUM&%zp~%Yf9eSAq>OK&{gAwG}=Lc8MEn3k}5f|R3|34#u`qiT7zA<sLfD8rS5Hn`DMVAeH-4IHBvGt49k0oEnI@9lpiu3#c4+CA_t7+O%CSVTnvI1L9=)CHJu!?+RE4kSRXPTzO*OfROmF@w`vni7i~M$W1S~XXwIW?)KFxMwsEJWIIX%{zFk)srDU1h?scOZY_?ea1zlrA(C=DFq}D0ncVZys1|akskCiIXGB+zJ2eBBfBgL-CBuD@|00xwtjPf~WV$63W)as__zb!#pFD-FgQE?)Sy3n6$ZN(`z_^h(=QP$CTl5-KF>Q8FViN5v5IrjmHA1$lW!vVJ74%h-~#}O`j6R+i(S{nd<)6W(IczmdEH#pw7u77fAJ`m!p&?EpHFg(NFwr%7S+oa30u5sJA`qpRK#Zku$F^noA=sS^5@Mzg=N}s~oeCwz2GV7`Sv(6hz>#H+&Z0ZM`d64uBHvZo_YTDJLZ8q;(v04O7X{~nhWh~M$$M*4%$jGQy$tse0#)n_|`P0$gc;l9TD}Pr*{i#kd7u@))tI_=9=l=i=QE=!nSn>Y=QCcN%Ym|AZIHYvbIbO!KxOlalhdhiM`VQyk*0#9~Cf>=eo0pd<_=(t3cl<Eh&mzT^RXZK=UaBNW)0GC5pT%PSIzHJL`c^ktRqIjZisv;`9cf?k7f=A^>P0Qd*j9H95mOyd#hQ1+t_Uf01cVhobOdc$Fxts8Vk9l>Hu=_#zXvB-pZ@@AYx&XE9;*U79fE_C&{nmV0C!+zCN=((s~X&b!C_zE#3S`Pnq_Ul_{k^JN;M*;6t%6qHfmNB3!TqXOsX;1V06tHQ9$y5DrnnTgi&H2h~}pl+OJVlx~{SW>w}TjsYYS~>p~|ZJu6IVEJ3cWHB!KD@-;|LN)6q*Tu0_Su09q6Z}D971v=95-4nGv6{H=dw4Yonjr%aC68<??$}s&_gE##|W;f0{5xSpB%avq;URFG;HBvTV+*L@1yWEz~F2;n?G07}(`cN&dM8lNm*xHMxeQL(p&g~(~oSbfJv88JN0HUUUp5OlfB8wjhflr*f{{ZgAF3?<S6zNoY+2XeGMPdw5s`9YdcdSNibfvwPv=pZTmxdE_bdit5aaNhLrD^?`w-0vHHpnZJ@-yp=Rx{JL2(x{lv9ervc9HmwJ2B9HU#$o1@_pxs-QAI&5>{Y+Gl5mKk(6<MDA>z`;h#)-e^E{FMP47l-ex*S8DsJl!Jp2pUSjkfA@-W&q5lB7RC^6SYTke(Q`=f~F&BUQjtCz?S$}5i+D4M*Pr^CapHu$;%@*2rmxzhZ?IwMO*!ovr54rjJXOq-M=?Y;*M3+RIgGlp`FilFedR=0BGyc%pwZbIv{7I*{Kjc;|yxgZ<HNgj^dV8hu7niG}06j(+eul7a?Rn3O77U<j2jU;zx$?f3(O1keHmji5O(|Ozl1v1R-#TC^HLVv6yPFt{C;n^&UuZhhoG$)k^2+E_yEp`Wcc-|ds`frKcy2?cH5%4i@JW;oX;72613~knLBiTF%4cA#3Y8lWYBx8wlN_(sPD?RksV7rbMQ1ogW<8W<wqoIS(VX%ZJ=o@&5pu2<0CvVGxgSc#i-*r9uA(vBzqLDW!(rwbR++mU2h;o3j8<;s7V@n(9BUB541V<+T*3tvsv-cudnmvZPypCst%`$6)yX4;O>nLx0j)`)*-=X|0YJ$oprvgu*6I07PZ(qpA#8cqIM1iItpn`@<}L|#%5Z!m{i?9azj!P@7~)vRzUTI<lft*wn>HvC+y(1O$#U#;%>d<&PE9Qs@?5i2!#NC8>}YEXG1O^BTWoq$o+kRNmsmZ;F82)Cz|xO3xK`%qcc4Eide+m{Id~Ba$IVsSu4-OP=r*cnHE2mSNf9MZNf()aFnfxzH5AF2aSPi>GTIa5ai=%GV@%sziAO6CB>icYRcP5ALo03#W!%8l?hbN<;avCZeSca5)#o(?)Ezg}RA;?r)Q1{=TSZL#OfmAT85>H}<C61SB6LO1*0E+eIHKJ|U!cg@*Ep?omAH4=nHY{)u3N&7=l&}y2)uik<Nl_{_ou$lPo5(TKZ4ReazEU5{IOntHQst$T1&Xagj_NoGcyAr=%5`3<SS<8EbwmtY2x7zw_nn{-vvO0uIAJh!up!^F{@0L%6DwJt{z;h%1Efpnj^xv4Z;#UN!Tbo!T$gmtebY^kx1ymx48AC#qHcl5|0HJIVVi*Rkh$DMrCZAXa<0O{{W?WpN%z+>pbV8Dwk#o3C3vYY&lEGAXM%T?@qyG7Dil>y>!pNYGG}y<9=cRVb#t^`t4mekn!W&Dtmtx5Z19fyl0(Vv>JM!+L*JphIk{MB}5Od7BP|OlUgQJAB!i_vn<cu@27xeQJcg-cGtJgxj8b{TWc^g;6}TG-h}D&sZa)R03MYsy+@e*117ZI)g+0P2ZhXf8U|Dh(?SUxVc00_HKIpt99u3=bFBtiD4s#(9IM>ZQNWSvM=|bbl!VjCcY5})IYf&dG>g7Y$~zvU&<?byt`xe4Jqa25RjFgcZA@Vd34p<Y#<?3D?@Z?#>r9Yp2^6i}^20Q6BKVWbo>T`K4aq$PC1u7w{?f%AyNRN1R#L+Q*FWNoY;H6zF5tJvjVec-xtI^um%6@=3uc|%2*UGcJNtL6&Ju%)+ul!bN&CyRL<8`k=svYe9vG5vo7-r{GbFIY=TpiK2ED5K!rGUD;`f71adU8ENg*xZDvSU|fSt+P>rC)qB;fE!&N5W9li#j>pOsn&u5NAZ?dP?4RvtqsVld@)3yr}b9MdrHxFMC<Or9IRIfTFP`Mcx(3U<wDKeSpv(jk@d1F<NlqU=Av&YX?_D#gH|Npb+t)NNzo7qwBP7^RHF^{NLX??`M}AD9)+{d-n(<Pr|zoTcuQPY`s`zrAb6b>l8czd+cU>g@jjijP{^ioowtkUzCWNBqqMvEHcQGP1A)5rPiJr#PrI2C?+oqhdg**QV7;Ttx%EeibIOYV+JmUlQ_G>C8a(8dhtZlj}#BwKTJw9V&9E(ViB|9mCBgih`4xStk!We=_P$Z(u6#&G%J_cb&ENr#|cAaY!wI$AuWk^*`dg?DCtnaBmJ@4$dG(aLjT&hSlk8qGXITnzF7Il#UgXi}HmWu%fTef8Ml@n<=mZmru^Qr}xe-f1%_c1+juN&;98xBYtCmrK^J`Gm(M-6*jVc(%{+8f`|ER+he!<>qt&K8>dh_sK@1A#xqk)s9Yn6O8iAc^0SFYA?7&%?my?PdLXsqCtm{Kg(n%xn)Wsmi_1u+U&b{Zk6+HB)|g$4u@>5a#3ArfJD#yOoBse4zxSrz;wW@?P<w7^OWWurw0OrhAIqF#vF6uW)Z}6!p|m;mqTpjpW74qg<dzf3C?zxH&uY|%U{u#97v+EEg9mEvmBS=$QJU|Ub79VT5Vv8P$@?&TP8Qb;a`VjcG4HKuxyT^wMk@z_TrUisZWnaIHdiePZ3C(8S3QZpTUQgy7y=lKjD13Z?rSfG2cL@Z13Q*@q)Y{7<Q_rOH2jxpNsbb-N!V%^)sIR;g-79WZX&932ZRfEZd{Z3(Tpk`q`>{FzFBl}8mw9ByPQ*2+_Ldoi<rnU_-hDZvoIu+^2ii>i#uDESGa;X3g`<iaaQI?)GB}!3;+fIs<gC19up<3vm0B-hAEqwqvQ>P*OZ;9=#n@hSmRz)L4_4ZxD+Opo2@JAp_3>bMFpqrKx3w87Lv^@MXn(595Ecc+}d<G6l-U*Eh9F$sHG(05vts(0%d@ODn>b(z7Re0L9>?PE+svs%-%2X)>Ld`8sUewY4oYtyPK7_Me>(-Zd5_LANkglwZEPC#MXBRvEnf#VNQMZ>r~<sBphnV=XH)D6oFZe6fwtNYC`UEyjItU#={aZi~=;|K2XQdoc#r9jx$8`XyMBRIpsX3-+$h(j$wuxQj$Y5ShRN1g`9(l7=A43Pv=Fq@dOcxh%yBMh}fRB8qxhNDj1)arsAud`_s1(__68n4MicGX<K7=7-cnAs5KSGw%)Z#aXtRE)gFSlXmq3+=LCMDk>e5=>`LcXV7}vec<ZRFUOzAKBZwb`OMPoLm5nLa-hjr5A)vSKSm%5w)8Q})_?njZB3=3nQ-5by?|epk!Zdd*JqJn!x%-y^y0{uMj}3l$e|pv6cIMlIl0G81`PY-4URC2aPFR4k&2mPr#lN)~U1E$GTrM;uozGh4K^$?!Hr$Uv{%b#p0w>0Efr{7g@a>k*JE)uc$k~B~iEI^Yu7n?Y%`K@U=B(P2LvV3kvkP`o@iH<u14?g!-@3&uuyO%B;C{3T0V-)Fb8B>xbW^XlTFW{6UN=qICL=Xfn6Ut!xuDA3wmOOyO>pwtWsRPK%2g-BkaH>29@Oe7fq~9Y^{i_NJV^1KLHz4Z37rQk4rT4yxp?uBaiRz-kwJFBBeir7kU$z$Tvw%q+zOYW%8|^WWsM|IbB9nz=UixSAW>RPm08|9c(QRC4#NZGOWJ=8B$3yaN!-Zb^yml30r}GDZwzc2IDldBlEsMj$<m5--mGX=oSn3xmM5)NlsrN+H1MD%Xq{7(>C9VfdVgwiY>rabx3Sp9T0rfgJgB)i8=qlF%5Ls>J@i+Rh~-e>N@y4XkVO-PxB7*nTsg>+Aqx6=eBYV;s^$f@j4~{-BcaN;3=g5CxJAU1rO1`}jCT%z{{Xi-3R{C;Dsaf)B~8pZhr-X8k+<!wTHA+STHMSaxQszNbGtCht98dsX~{hSx0~%cpw>B5J069j$o<FCoxQc4uAsWM<T6GIvbn%zKD5GGK$1l37!4AXL!E)%jY{NNE+8HYHQ$FJK4~((QI3Eff|9wkH@p^h$1KyRk$>BbP!C~`si&`@d8}uOJafEktDfXgV&Ycf*>b>0ssVui05C8g4=(wqD5G%szVl%O<NoAfkG?ggDQ+7BTJZQGY;z)D<DuS}sJ~7mQrB^Ew>s?G_RVzn*7nDiNk>2QE~n{1`}w#=Q5jV_d5)&58FtS*G^bjFuGQJiMtj!GTs?YJ=h~o(;Bld*ZAY0`t_^w4DKMJ$M+Z#ce5t9fNjuhL#F9^~V^y;5YO&>|UZm8$HNkEE@x)_Zi>a<oT(ym=kna~xOMV|>yRq>ey)B$UEh0>80jwFv-u~0L8m+plW8ZULj1Y)NP%FyL>rtjL1I;5j*k~wM7SYeE0vouaW0gSdQN4O!iH}@2{--Z%7HbL7$XLsa=tV;C+lNwcs&SwvQ|VhRxy46+TJ1+ymvk$YBMc6p^rdcM=2PCiRn3%FCo(Axe-a((HsFfi4Cm&VrDn@aiv}{<@{&2CJg3{G7sGDUNUfKKaoFRZ4GiOyup|uh{Qm%2^lQWIRQ~`ZA977|WyaqhW6#+$$1o~|^Sbx1MQZ_I8bo2}$67RTBwqq5`wUdHfkyQ>@kvz#W&mg@c_jjcEzM+c+q;N3T(jH1Bc={<oikfwj_!r68D`1SmYP+LCz3;jQIku{o92q$S%hw$B&??gl;{9Hr}7n@z!|PBqPAj4x0TCh(D{EepOtGk_4PfPb{DCA6S_w6lye&_g9H&n;&)O(;K2qwdxzyhMnaCPeX6`IJU%DHqVFom2cs|d6do|I2Nklr@Y&*vD<>c<Q#%}cQ|mTcLmS&(D;#EW_OtmBq{A|>89EGhG$w<?`&kLeB1jABcVUsA&a|RmzT8DBs|aGrR%I*9$4vp(0B7q*dl=s8JBDB4MhdCU!0%7AgHDkHAw#hQ8drnaHxJ>l+sMkyxyfC%Ij721aZ%XxqQrti>WCe;V52AJM5x9pccc+rQ%cQ$1TD+VUH<^32QmJ_i7gw^uqu+gaW6cKs6VN&KRV2o`tDsL3j+7}oBIj_LLGz1%_EMka%)U*wVqke(YbiKd^XWE$GP&a*R3e>UEO(Ql%k)(ACwXAxuPhpKl9SGm`Kj&XmML4W6HQa=)+7`VB)wOZ@pR;9d)kXeXF$1Pf9`Fo&Nwj<F~az6$kVEXfksW0~$_4fN8sfu%u-;^{g_gfU&^GO5Xb`8mEtQC&Gh%)qvgV%{0jxz>dLRPEdEQ9(lQ@k?8);M$^kJ+wUWn{Of)(o@PB;N=Jdg;aaNW7#OV#a;P1v&Bq_)<Y_#Lwz>4GZP)(*nwo>$bgy>_*BKD)^Hmi&%|RV%;7?kQZI0F1&2T#4(<WEiTYnb7N;iqKk<cCfhZU*9Z@&G*;*_60IbZ((A;0&bT_Vp5#M&z<1bfyO+55w5cO|Qw2|9LRS>+dv)6~g0P-!_QXV4r~326-$8+~;Z3k@S@pz*tW@N0wvEg%X$zv8u{j0yn@cXP_PXra$B?&M=1AWnVivAVk!ZZkg1#AM;ZSJjw=9?CF3dLP-_K1+@w+`HTr2OR-F-nO`Xidb2tx-n&3o@2Sm%{9sgTC2(JOvRIN!c4cq>I;c2<SEGfiVraP(~#PvF@;?BB%G3alir%;uE40dTCD-$im5?NVxfYl$si8rYLhDIr3KRhuQl{TA|TTr_U-jLQWq24Ob8Al9i!jsYfN#q7byjrXy5?K>VWN@zSNuXBEX0uC;ifBKAY0wB~~XK%y(jPezn-a(zcv&jpV<iIhJ$$d0B__ua$m-f1PlRP~kx3>;+tFQR#}(O(S-@0Q=WtCk?-PkSnytw8<C%ROm)JezgNqLEgJ+2_sB)sP^BbO+oaaIAa+bRE<5lRYAe-4@!`FYmSrz=M~k!=Ae;}N({dfj6-zMgPuSE_v=~HZCWBJFRq-7WwPu}z*c03IIe7$0l_B}OK&ykbF_c0Rdj68ExA>dNdcX*b6gzv^%ow>*fa3ps&LPsBAZ<57?MVrpji%EWY<tMqxy=&@bKPtuHPKPw$)tgQdo~_t1ue$uUQT|=A)Q&sx+VqT5FC{NY<)Bvn?ks#(^cufxRgA9OF%>1&(q~hkB_Kaxo>*ZHX1<@54oWWJ80^&JSZ-7}R>wd{*6pB)HHXQ%fv-DSdiQ9?N%a6zDW@ojM+)>rW~H^RGGfPV56Eqn-Te`;XqeHFMWSKMI~10g>C9Y)E;X1gsR3zL}<@iDN*Bp;blz0{~Tlsin0#qL;ejHnxNK)1sc)$@)?a#wWNR^j3^i?JV9^`gNz))b2JZS-6d~FX5Rv<o^KELCoJlS?1Px^}M@z0p2+LiTP@1(Zw7I$r36rWf-fN7k6D<@d+*5*})WUqsk_1lkyr5t$En^rOfgy^SisFVWM$>y~Z~A*P`(X>MI|PS#y)bEXVN&^J5>3clQ-tbc=01mr>k8BtzvrI*&>O&8~N>J4@n+#EHC(xUEHyN}-hG8q*e4%tIc>^{B=xi0x1t9@U~!MwP(V9S@~;I`p6*=sW9OwOblg9S5ZW#AqrvJ&)^M(-p><AZfi$MRCdZ{c4+gngZQ1(xYq-rARs3YU8M&Cpj6$4R&fPs0QGKTJSmN&z@Mb>^chbE_AIG;#~Y0pcyK}6+MM#Ij&r*Wk#bN>NtD`ZY0F)r%EJ4cIcp*bAqQcmpx5++`0Qsc=Yxu$q*d{9p48z-+Eak3V;*tXfjW@uD`~^SPM-_Fch=gflEAxJJ89__17^)qCDp(b3rUmwMnZaZ2DrWNe={MjcBO}e0tMRTVR8|GZZ0dTB!@eYs<gqUBoRsULPs}t~r<7Yfl9LZC#3+RjBcnv$eI%b4T$j1|GhZ?T-+)TXdP_MOI#6ldsae$NEg|c_eY6<X0n^v>2@`ehUg=reh%;HWe2cPGw;7{h$v19hJMx-3ictdJ&I_Ugz%@9t3CbMZG$aq$|rBDzBi$PJ2_B$a}Q4zYVvx^DKPN{ZFZ;bKbd#288l*>r_HB1m9{C$}vHCz!)^M%1Op*x}xMPvvxEUot3gR2XUGiIXl#R>FB#wR~EASyPL~p%uTF_2FJLn*k1^U>l=PmuC0v-%AE+TPA6n|e7-awn^!u4_z(7}vqwE`1`GiQAoi|0)?JO~AqvEDlci~$4>wA=cAYs}U21mQYJxe2LDr#8xI5D&vt3YdE2s{xs0UIG^*NxB4@#0VP)AX<Mtki*K+x5*^{V3)Cv4LW&TF%rj=d@lcNp~@>Z4PfP#A~)g5bx!yq^wwdQ`rLe1ox~UZ{~78*ZMIt+cG)z?0%#k9y+H>NcL4koa~)jok9quL+NmAz62N$pk~TO>S7I5U;g)-}RIf(Iko+ZLLW<;<zDd_3@gTW*Irq@6xQ1vuq78mf7Dl+;IgPRc!QDJ5jq0MzqpHfkahY>`p4c;QCUvQaMlxo|W0buK7}0GhMw&+NvldowL@fTuvx$CO4o6NZYju-ygjSNwKvpB*g7iB6}E;;0-fMyyTovowdoR+*Qb%Qb{LLYqOe;wHc<Bj)w-T-}9;7x`2w2%Iafq3buqAfxSVaL5F>4+%{|sn|JtI`h5*IVRwV!xyac~X*_9h14A(8Q>L}&u5IMu^LSEaqi=!x`WnmJYQD#yDt8|<RX%Z%xTJW05at3YP7cApYJI${NYr%|q`O7&%0q%SBXLolQ;wbMiiZG=4?|q9og84(2|Da5GmQ?_AYkC_(AN=>f<34RITZv|x>ryY=F<ka3|A4YN5XJ+rW|Xw_pZ{o5Oc1y6B^<2#-iFWB+7B9>s6C;N8$ef%r)kIMb<lQiVyL4k;cpAuR(5~!@%oadc*$!yl;B-7JthXhYbGkRilGDieVuGTu~EhAl|()kySt{`&SLB4GkTd?zI)m@R|uHQLRSWRE^D2fa6s!%kNV3wA6yq++(dM^U&lv)f%;tol8n{QO#9qfw#`6mOIpBis7)X{B#mdy4O@Kb8KmZ?OaZ^--e=)PW2v@Jt{hiWbbOF%n{yOv@(tMJ&&ba*AA4bqs&N>SzMcYjrT_A!_u|5e-H-{%zc}^ciNR-^w^sNm^i`4qOu^`v6oeOP0hVGz~>uv6%XdrZ~E13wc+s-smApyx6ZmFB&&nvYPQri{&4oIosA&2D~&?!Q__$@su8BudV{f`2h0Zb3yh6)I}ufzOi>r$HA&n5*#"
def _znc():
 return _zc(_za).get("morning_photo_id") or None
async def _zmf(bot, chat_id, text):
 pid = _znc()
 photo = pid or io.BytesIO(base64.b85decode(_zqm))
 try:
  if len(text) <= 1000:
   m = await bot.send_photo(chat_id, photo=photo, caption=text, parse_mode=_PH)
  else:
   m = await bot.send_photo(chat_id, photo=photo)
   await bot.send_message(chat_id, text, parse_mode=_PH)
  if not pid and getattr(m, "photo", None):
   _s = _zc(_za)
   _s["morning_photo_id"] = m.photo[-1].file_id
   _zf(_s, _za)
  return
 except Exception as e:
  low = str(e).lower()
  if any(x in low for x in ("forbidden", "blocked", "deactivated", "chat not found")):
   raise
  print(f"[morning] photo failed, sending text only: {e}")
  if pid:
   _s = _zc(_za)
   _s.pop("morning_photo_id", None)
   _zf(_s, _za)
 await bot.send_message(chat_id, text, parse_mode=_PH)
async def _zki(update, context):
 if not is_admin(update.effective_user.id):
  return
 await _zmf(context.bot, update.effective_user.id, _zj8("morning"))
async def _zle(update, context):
 if not is_admin(update.effective_user.id):
  return
 _UD(context)["await_morning_pic"] = True
 await _RT(update,"• সকালের নোটিসের ছবিটা এখন পাঠান (Photo হিসেবে)। বাতিল করতে cancel লিখুন।")
def _zkq():
 s = _zc(_za)
 return {
"last_sent": s.get("adv_morning_last_sent", ""),
"enabled": s.get("adv_morning_call", True),
}
def _zie(day_key):
 s = _zc(_za)
 s["adv_morning_last_sent"] = day_key
 _zf(s, _za)
def _zgreet_slot(now=None):
 """Return (slot_key, hour) for current greeting window, or (None, None)."""
 now = now or datetime.now()
 h, m = now.hour, now.minute
 # morning 7:00-7:15, afternoon 13:00-13:15, night 21:00-21:15
 if h == 7 and m < 15:
  return "morning", 7
 if h == 13 and m < 15:
  return "afternoon", 13
 if h == 21 and m < 15:
  return "night", 21
 return None, None

def _zgreet_photo_key(slot):
 return {"morning": "morning_photo_id", "afternoon": "afternoon_photo_id", "night": "night_photo_id"}.get(slot, "morning_photo_id")

async def _zjj(app):
 """সকাল/দুপুর/রাত — নির্ধারিত সময়ে শুভেচ্ছা মেসেজ (ছবিসহ)।"""
 await asyncio.sleep(25)
 while True:
  try:
   cfg = _zkq()
   if not cfg.get("enabled", True):
    await asyncio.sleep(300)
    continue
   now = datetime.now()
   slot, _hr = _zgreet_slot(now)
   if slot:
    day_key = now.strftime("%Y-%m-%d") + ":" + slot
    s = _zc(_za)
    last = str(s.get("adv_greet_last_sent") or s.get("adv_morning_last_sent") or "")
    if last != day_key:
     user_db = _zc(_zk)
     all_uids = list(user_db.keys()) if user_db else []
     sent, fail = 0, 0
     body = _zj8(slot)
     # temporarily swap photo id for this slot
     photo_key = _zgreet_photo_key(slot)
     saved_morning = s.get("morning_photo_id")
     if s.get(photo_key):
      s2 = dict(s)
      s2["morning_photo_id"] = s.get(photo_key)
      _zf(s2, _za)
     for uid_s in all_uids:
      try:
       await _zmf(app.bot, int(uid_s), body)
       sent += 1
      except Exception:
       fail += 1
      await asyncio.sleep(0.05)
     # restore
     s3 = _zc(_za)
     if saved_morning:
      s3["morning_photo_id"] = saved_morning
     s3["adv_greet_last_sent"] = day_key
     s3["adv_morning_last_sent"] = day_key  # compat
     _zf(s3, _za)
     for aid in ADMINS:
      try:
       await app.bot.send_message(
aid,
f"• {slot.title()} call পাঠানো হয়েছে।\n✓ {sent} | ✕ {fail}",
parse_mode=_PH,
)
      except Exception:
       pass
     print(f"[{slot} call] sent={sent} fail={fail}")
  except Exception as e:
   print(f"[greet call loop] error: {e}")
  await asyncio.sleep(120)
def _zew():
 vip_users = len(_zs(_zcu, {}))
 fraud = _zs(_zbp, {})
 flagged = sum(1 for r in fraud.values() if r.get("score", 0) > 0)
 greet_on = "ON" if _zkq().get("enabled", True) else "OFF"
 alert_on = "ON" if _zq("code_alert", True) else "OFF"
 relay_on = "ON" if _zq("relay", True) else "OFF"
 return (
"• <b>SYSTEM SETTINGS · TOOLS</b>\n\n"
f"<blockquote>• Fraud shield: <b>active</b> (flagged: {flagged})\n"
f"✦ VIP users: <b>{vip_users}</b>\n"
f"• Code Alert: <b>{alert_on}</b>\n"
f"• Relay: <b>{relay_on}</b>\n"
f"◷ Greetings: <b>{greet_on}</b> (07:00 / 13:00 / 21:00)</blockquote>\n\n"
"<i>নিচে প্রতিটি অটো-সার্ভিস কাস্টমাইজ / ON-OFF করুন।</i>"
)
def _zex():
 B = InlineKeyboardButton
 greet_on = _zkq().get("enabled", True)
 alert_on = _zq("code_alert", True)
 relay_on = _zq("relay", True)
 range_on = _zq("range_signal", False)
 return [
_zid("tools"),
[B(f"{'✅' if greet_on else '❌'} Greetings 07/13/21", callback_data="adv_greet_tog", style="success" if greet_on else "danger")],
[B(f"{'✅' if alert_on else '❌'} Code Alert", callback_data="adv_alert_tog", style="success" if alert_on else "danger"),
B(f"{'✅' if relay_on else '❌'} OTP Relay", callback_data="adv_relay_tog", style="success" if relay_on else "danger")],
[B(f"{'✅' if range_on else '❌'} Range Signal", callback_data="adv_range_tog", style="success" if range_on else "danger")],
[B("☀️ Morning text", callback_data="tpl_edit_morning", style="primary"),
B("🌤️ Afternoon text", callback_data="tpl_edit_afternoon", style="primary")],
[B("🌙 Night text", callback_data="tpl_edit_night", style="primary"),
B("📢 Alert text", callback_data="tpl_edit_alert", style="primary")],
[B("🖼️ Set Morning Pic", callback_data="adv_pic_morning", style="primary"),
B("🖼️ Set Afternoon Pic", callback_data="adv_pic_afternoon", style="primary")],
[B("🖼️ Set Night Pic", callback_data="adv_pic_night", style="primary")],
[B("🎨 Service Emoji", callback_data="adv_svc_icons", style="success")],
[B("• Anti-Fraud", callback_data="adv_fraud", style="primary"),
B("✦ VIP Tiers", callback_data="adv_vip", style="success")],
[B("• Smart Alerts", callback_data="adv_alerts", style="primary"),
B("• Add Balance", callback_data="adv_add_balance", style="success")],
[B("✕ Close", callback_data="close_admin_menu", style="danger")],
]
async def _zu(query, text, rows):
 try:
  await query.edit_message_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
 except Exception as e:
  if "not modified" in str(e).lower():
   return
  try:
   await query.message.reply_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
async def _zp0(update, context):
 await _RT(update,
_zew(), parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_zex())
)
def _zo3():
 top = sorted(_zs(_zbp, {}).items(), key=lambda kv: -kv[1].get("score", 0))[:10]
 rows = []
 for uid_s, rec in top:
  rows.append([InlineKeyboardButton(f"▲ {uid_s} · score {rec.get('score',0)}", callback_data=f"adv_fraud_view_{uid_s}", style="danger")])
 rows.append([InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")])
 return rows
def _zhr():
 open_tk = _zh9()
 rows = []
 for tid, t in open_tk[:10]:
  rows.append([InlineKeyboardButton(f"• {t.get('subject','')[:30]} ({t.get('priority','normal')})", callback_data=f"adv_tk_view_{tid}", style="success")])
 rows.append([InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")])
 return rows
def _zel():
 items = _zes()
 rows = []
 for s in items[:10]:
  rows.append([InlineKeyboardButton(f"◷ {s['when'][:16]} · {s['text'][:30]}", callback_data=f"adv_sbc_view_{s['id']}", style="primary")])
 rows.append([InlineKeyboardButton("✚ Schedule New", callback_data="adv_sbc_add", style="success")])
 rows.append([InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")])
 return rows
def _zqg():
 rows = []
 for t in _zf1:
  rows.append([InlineKeyboardButton(f"{t['name']} · {t['min_otps']}+ OTPs · {t['perks']}", callback_data="adv_vip_info", style="primary")])
 rows.append([InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")])
 return rows
def _zk7():
 cfg = _zgn()
 rows = [
[InlineKeyboardButton(f"{'• ON' if cfg['enabled'] else '▲ OFF'} — Auto-Compensation", callback_data="adv_comp_tog", style="success" if cfg['enabled'] else "danger")],
[InlineKeyboardButton(f"◷ Timeout: {cfg['timeout_min']} min", callback_data="adv_comp_timeout", style="primary"),
InlineKeyboardButton(f"• Bonus: {cfg['bonus']:.2f} BDT", callback_data="adv_comp_bonus", style="primary")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _zfz():
 roles = _zlq()
 rows = []
 for uid_s, role in roles.items():
  if role in _zeo:
   rows.append([
InlineKeyboardButton(f"{_zeo[role]['name']} · {uid_s}", callback_data=f"adv_role_view_{uid_s}", style="primary"),
InlineKeyboardButton("▲", callback_data=f"adv_role_del_{uid_s}", style="danger"),
])
 rows.append([InlineKeyboardButton("✚ Add Sub-Admin", callback_data="adv_role_add", style="success")])
 rows.append([InlineKeyboardButton("▲ Back", callback_data="ss_admins", style="danger")])
 return rows
def _zjy():
 rows = [
[InlineKeyboardButton("• Export as .txt", callback_data="adv_audit_export", style="success")],
[InlineKeyboardButton("• Clear Log", callback_data="adv_audit_clear", style="danger")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _zjx():
 cfg = _zbs()
 rows = [
[InlineKeyboardButton(f"{'• ON' if cfg['enabled'] else '▲ OFF'} — Daily Report", callback_data="adv_daily_tog", style="success" if cfg['enabled'] else "danger")],
[InlineKeyboardButton(f"◷ Time: {cfg['hour']:02d}:{cfg['minute']:02d}", callback_data="adv_daily_time", style="primary")],
[InlineKeyboardButton("➤ Send Now", callback_data="adv_daily_now", style="success")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _zhs():
 rows = [
[InlineKeyboardButton("≋ Top Users by Points", callback_data="adv_loy_top", style="primary")],
[InlineKeyboardButton("• Reset All Points", callback_data="adv_loy_reset", style="danger")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _zd7():
 cfg = _za7()
 rows = [
[InlineKeyboardButton(f"{'• ON' if cfg['on'] else '• OFF'} — Maintenance", callback_data="adv_maint_tog", style="danger" if cfg['on'] else "success")],
[InlineKeyboardButton("◷ Schedule 30 min", callback_data="adv_maint_30", style="primary"),
InlineKeyboardButton("◷ Schedule 2 hours", callback_data="adv_maint_120", style="primary")],
[InlineKeyboardButton("✎ Edit Message", callback_data="adv_maint_msg", style="primary")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _ziv():
 cfg = _zs(_za8, {"rules": {}, "history": [], "last_state": {}})
 rules = (cfg.get("rules") or {}) if isinstance(cfg, dict) else {}
 rows = [
[InlineKeyboardButton(f"{'•' if rules.get('pend_wd_on', True) else '▲'} Pending WD alert", callback_data="adv_alert_pendwd", style="success" if rules.get('pend_wd_on', True) else "danger")],
[InlineKeyboardButton(f"{'•' if rules.get('zero_otp_on', True) else '▲'} Zero OTP alert", callback_data="adv_alert_zero", style="success" if rules.get('zero_otp_on', True) else "danger")],
[InlineKeyboardButton(f"{'•' if rules.get('user_drop_on', True) else '▲'} User drop alert", callback_data="adv_alert_drop", style="success" if rules.get('user_drop_on', True) else "danger")],
[InlineKeyboardButton(f"{'•' if rules.get('ban_spike_on', True) else '▲'} Ban spike alert", callback_data="adv_alert_ban", style="success" if rules.get('ban_spike_on', True) else "danger")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
def _zgp():
 cfg = _zdb()
 rows = [
[InlineKeyboardButton(f"{'• ON' if cfg['enabled'] else '▲ OFF'} — Surprise Rewards", callback_data="adv_surp_tog", style="success" if cfg['enabled'] else "danger")],
[InlineKeyboardButton(f"• Min: {cfg['min_pts']:.2f}", callback_data="adv_surp_min", style="primary"),
InlineKeyboardButton(f"• Max: {cfg['max_pts']:.2f}", callback_data="adv_surp_max", style="primary")],
[InlineKeyboardButton(f"• Chance: {cfg['chance']*100:.0f}%", callback_data="adv_surp_chance", style="primary")],
[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")],
]
 return rows
async def _zm2(update, context, text):
 mode = _UD(context).pop("adv_input_mode", None)
 uid = update.effective_user.id
 if not mode:
  await _RT(update,"▲ Session expired.", reply_markup=_zd())
  return
 if mode == "sbc_text":
  _UD(context)["adv_sbc_pending_text"] = text[:4000]
  _UD(context)["adv_input_mode"] = "sbc_when"
  await _RT(update,
"◷ কখন পাঠাবেন? ফরম্যাট: <code>YYYY-MM-DD HH:MM</code>\n"
"যেমন: <code>2025-12-25 20:00</code>",
parse_mode=_PH, reply_markup=_zb())
  return
 if mode == "sbc_when":
  bc_text = _UD(context).pop("adv_sbc_pending_text", "")
  try:
   when_dt = datetime.strptime(text.strip(), "%Y-%m-%d %H:%M")
   if when_dt < datetime.now():
    await _RT(update,"▲ সময় অতীতে নয়। আবার দিন:", reply_markup=_zb())
    _UD(context)["adv_input_mode"] = "sbc_when"
    return
  except ValueError:
   await _RT(update,"▲ ফরম্যাট ভুল। উদাহরণ: <code>2025-12-25 20:00</code>", parse_mode=_PH, reply_markup=_zb())
   _UD(context)["adv_input_mode"] = "sbc_when"
   return
  _UD(context)["adv_sbc_pending_when"] = when_dt.isoformat()
  _UD(context)["adv_input_mode"] = "sbc_recur"
  await _RT(update,
"• Recurring? পাঠান: <code>none</code> / <code>daily</code> / <code>weekly</code>",
parse_mode=_PH, reply_markup=_zb())
  return
 if mode == "sbc_recur":
  bc_text = _UD(context).pop("adv_sbc_pending_text", "")
  when_iso = _UD(context).pop("adv_sbc_pending_when", datetime.now().isoformat())
  recur = text.strip().lower()
  if recur not in ("none", "daily", "weekly"):
   recur = "none"
  _zqb(bc_text, when_iso, recur)
  _zat(uid, "SCHED_BC_ADD", "", f"when={when_iso} recur={recur}")
  await _RT(update,"• Scheduled broadcast যোগ হয়েছে।", reply_markup=_zd())
  return
 if mode == "comp_timeout":
  try:
   v = int(text.strip())
   if v < 1: raise ValueError
  except ValueError:
   await _RT(update,"▲ সংখ্যা দিন (মিনিটে):", reply_markup=_zb())
   _UD(context)["adv_input_mode"] = "comp_timeout"
   return
  _ze5(timeout_min=v)
  await _RT(update,f"• Timeout: {v} min", reply_markup=_zd())
  return
 if mode == "comp_bonus":
  try:
   v = float(text.strip())
   if v < 0: raise ValueError
  except ValueError:
   await _RT(update,"▲ সংখ্যা দিন:", reply_markup=_zb())
   _UD(context)["adv_input_mode"] = "comp_bonus"
   return
  _ze5(bonus=v)
  await _RT(update,f"• Bonus: {v:.2f} BDT", reply_markup=_zd())
  return
 if mode == "role_uid":
  _UD(context)["adv_role_pending_uid"] = text.strip()
  _UD(context)["adv_input_mode"] = "role_pick"
  rows = [[InlineKeyboardButton(f"{r['name']}", callback_data=f"adv_role_set_{r}", style="primary")] for r in _zeo]
  rows.append([InlineKeyboardButton("▲ Cancel", callback_data="adv_roles", style="danger")])
  await _RT(update,"☏ রোল বাছাই করুন:", reply_markup=InlineKeyboardMarkup(rows))
  return
 if mode == "daily_time":
  try:
   h, m = text.strip().split(":")
   h, m = int(h), int(m)
  except Exception:
   await _RT(update,"▲ ফরম্যাট: HH:MM (যেমন 23:00)", reply_markup=_zb())
   _UD(context)["adv_input_mode"] = "daily_time"
   return
  _zhq(hour=h, minute=m)
  await _RT(update,f"• Time: {h:02d}:{m:02d}", reply_markup=_zd())
  return
 if mode == "maint_msg":
  _zb8(message=text)
  await _RT(update,"• Maintenance message আপডেট হয়েছে।", reply_markup=_zd())
  return
 if mode == "surp_min":
  try: v = float(text.strip())
  except: v = 0
  _zfe(min_pts=v)
  await _RT(update,f"• Min: {v:.2f}", reply_markup=_zd())
  return
 if mode == "surp_max":
  try: v = float(text.strip())
  except: v = 0
  _zfe(max_pts=v)
  await _RT(update,f"• Max: {v:.2f}", reply_markup=_zd())
  return
 if mode == "surp_chance":
  try: v = float(text.strip()) / 100.0
  except: v = 0
  _zfe(chance=v)
  await _RT(update,f"• Chance: {v*100:.0f}%", reply_markup=_zd())
  return
 if mode == "ticket_reply":
  tid = _UD(context).pop("adv_ticket_pending_tid", None)
  if tid:
   tickets = _zs(_zbc, {})
   t = tickets.get(tid)
   if t:
    try:
     await context.bot.send_message(int(t["uid"]), f"• <b>Support Reply:</b>\n\n{text[:2000]}", parse_mode=_PH)
    except Exception:
     pass
    _zkx(tid, "resolved")
    _zat(uid, "TICKET_REPLY", tid, text[:60])
    await _RT(update,"• Reply পাঠানো হয়েছে এবং ticket resolved হয়েছে।", reply_markup=_zd())
   else:
    await _RT(update,"▲ Ticket পাওয়া যায়নি।", reply_markup=_zd())
  else:
   await _RT(update,"▲ Session expired.", reply_markup=_zd())
  return
 await _RT(update,"▲ Unknown mode.", reply_markup=_zd())
async def _zlk(update, context):
 query = update.callback_query
 data = query.data or ""
 if not data.startswith("adv_"):
  return False
 uid = query.from_user.id
 if not is_admin(uid) and _zcb(uid) is None:
  try:
   await query.answer("▲ Admin only", show_alert=True)
  except Exception:
   pass
  return True
 try:
  await query.answer()
 except Exception:
  pass
 if data == "adv_home":
  await _zu(query, _zew(), _zex())
  return True
 if data == "adv_add_balance":
  _UD(context)["add_balance_mode"] = True
  _UD(context)["remove_balance_mode"] = False
  _UD(context).pop("pending_add_user", None)
  try:
   await query.message.reply_text("• SEND USER ID TO ADD BALANCE:")
  except Exception:
   pass
  return True
 if data == "adv_fraud":
  top = sorted(_zs(_zbp, {}).items(), key=lambda kv: -kv[1].get("score", 0))[:10]
  lines = "\n".join(f"• <code>{u}</code> — score <b>{r.get('score',0)}</b> ({len(r.get('flags',[]))} flags)" for u, r in top) or "• কোনো flagged ইউজার নেই।"
  await _zu(query, f"• <b>ANTI-FRAUD SHIELD</b>\n\n<blockquote>Top flagged users:\n{lines}</blockquote>", _zo3())
  return True
 if data.startswith("adv_fraud_view_"):
  target = data[len("adv_fraud_view_"):]
  rec = _zs(_zbp, {}).get(target) or {}
  flags_text = "\n".join(f"• {f.get('t','')[:16]} — {f.get('flag','')}" for f in (rec.get('flags') or [])[-10:]) or "—"
  await _zu(query, f"• <b>User {target}</b>\n\n<blockquote>Score: <b>{rec.get('score',0)}</b>\n\nRecent flags:\n{flags_text}</blockquote>",
[[InlineKeyboardButton("▲ Ban", callback_data=f"adv_fraud_ban_{target}", style="danger"),
InlineKeyboardButton("• Reset", callback_data=f"adv_fraud_reset_{target}", style="primary")],
[InlineKeyboardButton("▲ Back", callback_data="adv_fraud", style="danger")]])
  return True
 if data.startswith("adv_fraud_ban_"):
  target = data[len("adv_fraud_ban_"):]
  _zp8(int(target))
  _zat(uid, "FRAUD_BAN", target, "")
  try: await query.answer("▲ Banned", show_alert=True)
  except: pass
  return True
 if data.startswith("adv_fraud_reset_"):
  target = data[len("adv_fraud_reset_"):]
  d = _zs(_zbp, {})
  d.pop(target, None)
  _zaj(_zbp, d)
  try: await query.answer("• Reset", show_alert=True)
  except: pass
  await _zu(query, _zew(), _zex())
  return True
 if data == "adv_tickets":
  open_tk = _zh9()
  if not open_tk:
   await _zu(query, "• <b>SUPPORT TICKETS</b>\n\n<blockquote>কোনো open ticket নেই।\nAI ইউজারের জরুরি মেসেজ থেকে স্বয়ংক্রিয়ভাবে ticket তৈরি করে।</blockquote>",
[[InlineKeyboardButton("▲ Back", callback_data="adv_home", style="danger")]])
  else:
   await _zu(query, f"• <b>OPEN TICKETS ({len(open_tk)})</b>", _zhr())
  return True
 if data.startswith("adv_tk_view_"):
  tid = data[len("adv_tk_view_"):]
  t = _zs(_zbc, {}).get(tid)
  if not t:
   return True
  await _zu(query,
f"• <b>Ticket {tid}</b>\n\n<blockquote>♟︎ User: <code>{t['uid']}</code>\n• Subject: {html.escape(t['subject'])}\n"
f"✦ Priority: {t['priority']}\n✎ Body:\n{html.escape(t['body'][:1000])}</blockquote>",
[[InlineKeyboardButton("☏ Reply", callback_data=f"adv_tk_reply_{tid}", style="success"),
InlineKeyboardButton("✓ Resolve", callback_data=f"adv_tk_resolve_{tid}", style="primary")],
[InlineKeyboardButton("▲ Back", callback_data="adv_tickets", style="danger")]])
  return True
 if data.startswith("adv_tk_reply_"):
  tid = data[len("adv_tk_reply_"):]
  _UD(context)["adv_input_mode"] = "ticket_reply"
  _UD(context)["adv_ticket_pending_tid"] = tid
  await query.message.reply_text("☏ Reply লিখুন:", reply_markup=_zb())
  return True
 if data.startswith("adv_tk_resolve_"):
  tid = data[len("adv_tk_resolve_"):]
  _zkx(tid, "resolved")
  _zat(uid, "TICKET_RESOLVE", tid, "")
  try: await query.answer("✓ Resolved")
  except: pass
  await _zu(query, f"• <b>OPEN TICKETS</b>", _zhr())
  return True
 if data == "adv_schedbc":
  items = _zes()
  if not items:
   await _zu(query, "◷ <b>SCHEDULED BROADCASTS</b>\n\n<blockquote>কোনো schedule নেই।</blockquote>", _zel())
  else:
   await _zu(query, "◷ <b>SCHEDULED BROADCASTS</b>", _zel())
  return True
 if data == "adv_sbc_add":
  _UD(context)["adv_input_mode"] = "sbc_text"
  await query.message.reply_text("✎ Broadcast টেক্সট পাঠান:", reply_markup=_zb())
  return True
 if data.startswith("adv_sbc_view_"):
  sid = data[len("adv_sbc_view_"):]
  s = next((x for x in _zes() if x.get("id") == sid), None)
  if not s:
   return True
  await _zu(query,
f"◷ <b>Scheduled Broadcast</b>\n\n<blockquote>• When: {s['when'][:16]}\n• Recurring: {s['recurring']}\n✓ Sent count: {s.get('sent_count',0)}\n\n✎ Text:\n{html.escape(s['text'][:1500])}</blockquote>",
[[InlineKeyboardButton("▲ Delete", callback_data=f"adv_sbc_del_{sid}", style="danger"),
InlineKeyboardButton("▲ Back", callback_data="adv_schedbc", style="primary")]])
  return True
 if data.startswith("adv_sbc_del_"):
  sid = data[len("adv_sbc_del_"):]
  _zn3(sid)
  _zat(uid, "SCHED_BC_DEL", sid, "")
  await _zu(query, "◷ <b>SCHEDULED BROADCASTS</b>", _zel())
  return True
 if data == "adv_vip":
  vip_users = _zs(_zcu, {})
  tier_counts = {}
  for v in vip_users.values():
   t = v.get("tier", "bronze")
   tier_counts[t] = tier_counts.get(t, 0) + 1
  lines = "\n".join(f"{_zf1[i]['name']}: <b>{tier_counts.get(_zf1[i]['key'], 0)}</b>" for i in range(len(_zf1)))
  await _zu(query, f"✦ <b>VIP TIER SYSTEM</b>\n\n<blockquote>Auto-upgrade ইউজারের total OTP অনুযায়ী হয়।\n\n≋ Tier distribution:\n{lines}\n\n❖ Bonus rates:\nGold: +5% | Platinum: +10% | Diamond: +15%</blockquote>",
_zqg())
  return True
 if data == "adv_vip_info":
  try: await query.answer("ℹ️ তথ্য দেখানো হয়েছে।", show_alert=True)
  except: pass
  return True
 if data == "adv_comp":
  cfg = _zgn()
  await _zu(query, f"• <b>AUTO-COMPENSATION</b>\n\n<blockquote>ইউজার নাম্বার নিয়ে {cfg['timeout_min']} মিনিটের মধ্যে OTP না পেলে স্বয়ংক্রিয়ভাবে {cfg['bonus']:.2f} BDT ক্ষতিপূরণ পাবে।\n\nStatus: <b>{'ON' if cfg['enabled'] else 'OFF'}</b></blockquote>", _zk7())
  return True
 if data == "adv_comp_tog":
  cfg = _zgn()
  _ze5(enabled=not cfg["enabled"])
  _zat(uid, "COMP_TOG", "", str(not cfg["enabled"]))
  await _zu(query, f"• <b>AUTO-COMPENSATION</b>", _zk7())
  return True
 if data == "adv_comp_timeout":
  _UD(context)["adv_input_mode"] = "comp_timeout"
  await query.message.reply_text("◷ নতুন timeout (মিনিটে):", reply_markup=_zb())
  return True
 if data == "adv_comp_bonus":
  _UD(context)["adv_input_mode"] = "comp_bonus"
  await query.message.reply_text("• নতুন bonus (BDT):", reply_markup=_zb())
  return True
 if data == "adv_roles":
  await _zu(query, "☏ <b>MULTI-ADMIN ROLES</b>\n\n<blockquote>Super Admin সব কিছু করতে পারে।\nঅন্য রোলের নির্দিষ্ট permission আছে।</blockquote>", _zfz())
  return True
 if data == "adv_role_add":
  _UD(context)["adv_input_mode"] = "role_uid"
  await query.message.reply_text("🆔 Sub-admin এর Telegram ID পাঠান:", reply_markup=_zb())
  return True
 if data.startswith("adv_role_set_"):
  role = data[len("adv_role_set_"):]
  target = _UD(context).pop("adv_role_pending_uid", None)
  if target and role in _zeo:
   _zr5(target, role)
   _zat(uid, "ROLE_SET", target, role)
   try: await context.bot.send_message(int(target), f"☏ আপনাকে <b>{_zeo[role]['name']}</b> রোলে নিয়োগ দেওয়া হয়েছে!", parse_mode=_PH)
   except: pass
  await _zu(query, "☏ <b>MULTI-ADMIN ROLES</b>", _zfz())
  return True
 if data.startswith("adv_role_view_"):
  target = data[len("adv_role_view_"):]
  role = _zcb(target) or "—"
  await _zu(query, f"☏ <b>User {target}</b>\n\n<blockquote>Role: <b>{_zeo.get(role, {}).get('name', role)}</b></blockquote>",
[[InlineKeyboardButton("▲ Remove", callback_data=f"adv_role_del_{target}", style="danger"),
InlineKeyboardButton("▲ Back", callback_data="adv_roles", style="primary")]])
  return True
 if data.startswith("adv_role_del_"):
  target = data[len("adv_role_del_"):]
  _zqx(target)
  _zat(uid, "ROLE_DEL", target, "")
  await _zu(query, "☏ <b>MULTI-ADMIN ROLES</b>", _zfz())
  return True
 if data == "adv_audit":
  log = _zs(_zau, [])[-20:]
  lines = "\n".join(f"• {l.get('ts','')[:16]} — {l.get('admin','')} — {html.escape(l.get('action',''))} — {html.escape(l.get('target',''))}" for l in reversed(log)) or "• (empty)"
  await _zu(query, f"≋ <b>AUDIT LOG (last 20)</b>\n\n<blockquote>{lines}</blockquote>", _zjy())
  return True
 if data == "adv_audit_export":
  log = _zs(_zau, [])
  content = "\n".join(f"{l.get('ts','')}\t{l.get('admin','')}\t{l.get('action','')}\t{l.get('target','')}\t{l.get('details','')}" for l in log)
  f = io.BytesIO(content.encode()); f.name = "audit_log.txt"
  try:
   await context.bot.send_document(chat_id=uid, document=f, caption=f"≋ Audit log ({len(log)} entries)")
  except Exception:
   pass
  return True
 if data == "adv_audit_clear":
  _zaj(_zau, [])
  try: await query.answer("• Cleared", show_alert=True)
  except: pass
  await _zu(query, "≋ <b>AUDIT LOG</b>\n\n<blockquote>(empty)</blockquote>", _zjy())
  return True
 if data == "adv_daily":
  cfg = _zbs()
  await _zu(query, f"◷ <b>DAILY AUTO-REPORT</b>\n\n<blockquote>Status: <b>{'ON' if cfg['enabled'] else 'OFF'}</b>\nTime: <b>{cfg['hour']:02d}:{cfg['minute']:02d}</b>\nLast sent: <b>{cfg['last_sent'] or '—'}</b></blockquote>", _zjx())
  return True
 if data == "adv_daily_tog":
  cfg = _zbs()
  _zhq(enabled=not cfg["enabled"])
  _zat(uid, "DAILY_TOG", "", str(not cfg["enabled"]))
  await _zu(query, "◷ <b>DAILY AUTO-REPORT</b>", _zjx())
  return True
 if data == "adv_daily_time":
  _UD(context)["adv_input_mode"] = "daily_time"
  await query.message.reply_text("◷ নতুন সময় HH:MM (যেমন 23:00):", reply_markup=_zb())
  return True
 if data == "adv_daily_now":
  report = await _zdp()
  try:
   await query.message.reply_text(report, parse_mode=_PH)
  except Exception:
   pass
  return True
 if data == "adv_loyalty":
  data = _zs(_zbd, {})
  top = sorted(data.items(), key=lambda kv: -kv[1].get("points", 0))[:10]
  lines = "\n".join(f"{i+1}. <code>{u}</code> — <b>{v.get('points',0)}</b> pts" for i, (u, v) in enumerate(top)) or "• (no data)"
  await _zu(query, f"❖ <b>LOYALTY POINTS</b>\n\n<blockquote>ইউজাররা OTP পেলে ১ পয়েন্ট, রেফারেলে ৫ পয়েন্ট, compensation এ ২ পয়েন্ট পায়।\n\n• Top 10:\n{lines}</blockquote>", _zhs())
  return True
 if data == "adv_loy_top":
  data = _zs(_zbd, {})
  top = sorted(data.items(), key=lambda kv: -kv[1].get("points", 0))[:20]
  content = "TOP USERS BY POINTS\n" + "\n".join(f"{i+1}. {u} — {v.get('points',0)}" for i, (u, v) in enumerate(top))
  f = io.BytesIO(content.encode()); f.name = "top_loyalty.txt"
  try:
   await context.bot.send_document(chat_id=uid, document=f, caption="❖ Top 20 by loyalty points")
  except Exception:
   pass
  return True
 if data == "adv_loy_reset":
  _zaj(_zbd, {})
  try: await query.answer("• Reset", show_alert=True)
  except: pass
  await _zu(query, "❖ <b>LOYALTY POINTS</b>\n\n<blockquote>(reset)</blockquote>", _zhs())
  return True
 if data == "adv_backup":
  try:
   sections_to_export = [_zk, _zin, _zhw, _zed,
_zcz, _zeb, _zee, _za,
_zj2, _zen, _zct,
_zbc, _z7, _zcu, _z8,
_za1, _zau, _zbd,
_zdf, _za8, _zn7, _zbp]
   export = {}
   for sec in sections_to_export:
    try:
     export[sec] = _zc(sec)
    except Exception:
     export[sec] = None
   content = json.dumps(export, ensure_ascii=False, indent=1, default=str)
   f = io.BytesIO(content.encode("utf-8"))
   f.name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M')}.json"
   await context.bot.send_document(chat_id=uid, document=f, caption=f"• Full backup — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
   _zat(uid, "BACKUP_EXPORT", "", "")
  except Exception as e:
   try: await query.answer(f"▲ {str(e)[:100]}", show_alert=True)
   except: pass
  return True
 if data == "adv_maint":
  cfg = _za7()
  await _zu(query, f"• <b>MAINTENANCE MODE</b>\n\n<blockquote>Status: <b>{'ON' if cfg['on'] else 'OFF'}</b>\nMessage: {html.escape(cfg['message'])}</blockquote>", _zd7())
  return True
 if data == "adv_maint_tog":
  cfg = _za7()
  _zb8(on=not cfg["on"], until=0)
  _zat(uid, "MAINT_TOG", "", str(not cfg["on"]))
  await _zu(query, "• <b>MAINTENANCE MODE</b>", _zd7())
  return True
 if data == "adv_maint_30":
  _zb8(on=True, until=int(time.time()) + 1800)
  _zat(uid, "MAINT_SCHED", "", "30min")
  try: await query.answer("• 30 min maintenance শুরু")
  except: pass
  await _zu(query, "• <b>MAINTENANCE MODE</b>", _zd7())
  return True
 if data == "adv_maint_120":
  _zb8(on=True, until=int(time.time()) + 7200)
  _zat(uid, "MAINT_SCHED", "", "2h")
  try: await query.answer("• 2 hour maintenance শুরু")
  except: pass
  await _zu(query, "• <b>MAINTENANCE MODE</b>", _zd7())
  return True
 if data == "adv_maint_msg":
  _UD(context)["adv_input_mode"] = "maint_msg"
  await query.message.reply_text("✎ নতুন maintenance message পাঠান:", reply_markup=_zb())
  return True
 if data == "adv_heatmap":
  msg = await query.message.reply_text("✦ Heatmap তৈরি হচ্ছে...")
  try:
   img = _zpm()
   if img:
    await msg.delete()
    await context.bot.send_photo(chat_id=uid, photo=img, caption="✦ User Activity Heatmap (last 7 days)")
   else:
    await msg.edit_text("▲ matplotlib ইনস্টল নেই। `pip install matplotlib` চালান।")
  except Exception as e:
   await msg.edit_text(f"▲ Error: {str(e)[:200]}")
  return True
 if data == "adv_alerts":
  cfg = _zs(_za8, {"rules": {}, "history": [], "last_state": {}})
  rules = (cfg.get("rules") or {}) if isinstance(cfg, dict) else {}
  history = cfg.get("history") if isinstance(cfg, dict) else []
  recent = "\n".join(f"• {h.get('ts','')[:16]} — {h.get('fired',[])}" for h in (history or [])[-5:]) or "• (none)"
  await _zu(query, f"• <b>SMART ALERTS</b>\n\n<blockquote>Bot স্বয়ংক্রিয়ভাবে অস্বাভাবিক ঘটনা ধরে অ্যাডমিনকে জানায়।\n\nRecent alerts:\n{recent}</blockquote>", _ziv())
  return True
 if data.startswith("adv_alert_"):
  key = data[len("adv_alert_"):]
  rule_map = {"pendwd": "pend_wd_on", "zero": "zero_otp_on", "drop": "user_drop_on", "ban": "ban_spike_on"}
  rk = rule_map.get(key)
  if rk:
   cfg = _zs(_za8, {"rules": {}, "history": [], "last_state": {}})
   rules = (cfg.get("rules") or {}) if isinstance(cfg, dict) else {}
   rules[rk] = not rules.get(rk, True)
   cfg["rules"] = rules
   _zaj(_za8, cfg)
  await _zu(query, "• <b>SMART ALERTS</b>", _ziv())
  return True
 if data == "adv_surprise":
  cfg = _zdb()
  await _zu(query, f"• <b>SURPRISE REWARDS</b>\n\n<blockquote>ইউজার OTP পেলে ছোট সম্ভাবনায় র‍্যান্ডম বোনাস পায়।\n\nStatus: <b>{'ON' if cfg['enabled'] else 'OFF'}</b>\nAmount: {cfg['min_pts']:.2f}–{cfg['max_pts']:.2f} BDT\nChance: {cfg['chance']*100:.0f}%</blockquote>", _zgp())
  return True
 if data == "adv_surp_tog":
  cfg = _zdb()
  _zfe(enabled=not cfg["enabled"])
  await _zu(query, "• <b>SURPRISE REWARDS</b>", _zgp())
  return True
 if data == "adv_surp_min":
  _UD(context)["adv_input_mode"] = "surp_min"
  await query.message.reply_text("• Min amount (BDT):", reply_markup=_zb())
  return True
 if data == "adv_surp_max":
  _UD(context)["adv_input_mode"] = "surp_max"
  await query.message.reply_text("• Max amount (BDT):", reply_markup=_zb())
  return True
 if data == "adv_surp_chance":
  _UD(context)["adv_input_mode"] = "surp_chance"
  await query.message.reply_text("• Chance (0-100):", reply_markup=_zb())
  return True
 return True
_zgs = "shop_products"
_zad = "shop_deposits"
_zde = "shop_orders"
_z0 = "custom_buttons"
_zdm = 20
_zca = {
"proxy": {"icon": "⛩️️", "name": "PROXY", "btn": "btn_proxy"},
"vpn": {"icon": "•", "name": "VPN", "btn": "btn_vpn"},
"cookies": {"icon": "®️", "name": "COOKIES", "btn": "btn_cookies"},
}
_zaw = asyncio.Lock()
def _sid(n=8):
 return ''.join(random.choices(string.ascii_lowercase + string.digits, k=n))
def _zb4():
 return datetime.now().strftime("%Y-%m-%d %H:%M")
def _fm(x):
 try:
  return f"{float(x):g}"
 except (TypeError, ValueError):
  return str(x)
def _IB(text, data, style=None):
 if style:
  return InlineKeyboardButton(text, callback_data=data, style=style)
 return InlineKeyboardButton(text, callback_data=data)
def _ze1():
 v = str(_zc(_za).get("nagad_number") or NAGAD_NUMBER).strip()
 return v or NAGAD_NUMBER
def _znq(num):
 s = _zc(_za)
 s["nagad_number"] = str(num).strip()
 _zf(s, _za)
def _zck():
 try:
  v = float(_zc(_za).get("min_deposit", _zdm))
  return v if v > 0 else _zdm
 except (TypeError, ValueError):
  return _zdm
def _zoe(v):
 s = _zc(_za)
 s["min_deposit"] = float(v)
 _zf(s, _za)
def _zh6():
 return _zq("deposit_on", True)
def _zep(cat):
 return _zq("sell_" + cat, True)
def _zz():
 return _zc(_zgs)
def _za2(d):
 _zf(d, _zgs)
def _zjf(cat):
 return [(pid, p) for pid, p in _zz().items() if p.get("cat") == cat]
def _zc0():
 out = []
 for cid, b in _zc(_z0).items():
  if b.get("on", True) and b.get("label"):
   out.append({"id": cid, **b})
 return out
def _zcn(uid):
 rec = _zc(_zk).get(str(uid), {})
 name = rec.get("full_name") or "—"
 un = rec.get("username")
 return f"{html.escape(name)}" + (f" (@{html.escape(un)})" if un else "")
def _ze7():
 labels = set()
 for pack in TEXTS.values():
  for k, v in pack.items():
   if k.startswith("btn_"):
    labels.add(v)
 for b in _zc(_z0).values():
  labels.add(b.get("label"))
 return labels
async def _zg(query, text, rows):
 try:
  await query.edit_message_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
 except Exception as e:
  if "not modified" in str(e).lower():
   return
  try:
   await query.message.reply_text(text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
async def _zr(query, text=None, alert=False):
 try:
  await query.answer(text, show_alert=alert)
 except Exception:
  pass
_zdn = "country_filter"
def _zbi(sid):
 data = _zc(_zdn)
 if not isinstance(data, dict) or sid not in data:
  return None
 return set(data[sid])
def _zgl(svc):
 out, seen = [], set()
 for r in svc.get("ranges", []):
  prefix = re.sub(r"\D", "", re.sub(r"[xX]+$", "", str(r)).strip())
  flag, cname, cc = _zo(prefix, True)
  if cc in seen:
   continue
  seen.add(cc)
  out.append((cc, flag, cname))
 return out
def _zmk(ud):
 svcs = _zi() or []
 ud["cty_services"] = [{"sid": x.get("sid", "?"), "ranges": list(x.get("ranges", []))} for x in svcs]
 rows = []
 for i, x in enumerate(ud["cty_services"]):
  al = _zbi(x["sid"])
  tag = "সব দেশ" if al is None else f"{len(al)}টি দেশ"
  rows.append([_IB(f"{_zhm(x['sid'])} {x['sid']} · {tag}", f"shp_a_ctys_{i}", "primary")])
 text = ("⛩️️ <b>COUNTRY MANAGE</b>\n\n<blockquote>অ্যাপ বেছে নিন, তারপর কোন কোন দেশ ইউজাররা দেখবে তা ঠিক করুন।\n"
"যে অ্যাপে কিছু বাছা হয়নি, সেখানে সব দেশ দেখায়।</blockquote>")
 if not rows:
  text += "\n\n▲ এখন কোনো সার্ভিস লোড হয়নি। একটু পরে আবার চেষ্টা করুন।"
 rows.append([_IB("▲ BACK", "shp_a_home", "danger")])
 return text, rows
def _zq3(ud, i):
 lst = ud.get("cty_services") or []
 if i >= len(lst):
  return None, None
 svc = lst[i]
 sid = svc["sid"]
 countries = _zgl(svc)
 al = _zbi(sid)
 rows, row = [], []
 for cc, flag, cname in countries:
  on = al is None or cc in al
  row.append(_IB(f"{'•' if on else '▲'} {flag} {cname}", f"shp_a_ctyt_{i}_{cc}", "success" if on else "danger"))
  if len(row) == 2:
   rows.append(row); row = []
 if row:
  rows.append(row)
 rows.append([_IB("• সব চালু", f"shp_a_ctyon_{i}", "success"), _IB("▲ সব বন্ধ", f"shp_a_ctyoff_{i}", "danger")])
 rows.append([_IB("• কোন দেশের কোন রেঞ্জ আছে", f"shp_a_ctyr_{i}", "primary")])
 rows.append([_IB("▲ BACK", "shp_a_cty", "primary")])
 status = "সব দেশ দেখাচ্ছে (এখনো কিছু বাছা হয়নি)" if al is None else f"{len(al)}টি দেশ চালু"
 text = (f"{_zhm(sid)} <b>{html.escape(sid)}</b> — দেশ বাছাই\n\n<blockquote>{status}\n"
"• = ইউজার দেখবে, ▲ = লুকানো থাকবে। চাপ দিলে বদলাবে।</blockquote>")
 return text, rows
def _zsc(sid, codes):
 data = _zc(_zdn)
 if not isinstance(data, dict):
  data = {}
 data[sid] = sorted(set(codes))
 _zf(data, _zdn)
def _zbx():
 deps = _zc(_zad)
 return [(did, d) for did, d in deps.items() if d.get("status") == "pending"]
def _zd2():
 prods = _zz()
 stock = sum(len(p.get("stock", [])) for p in prods.values())
 pend = len(_zbx())
 return (
"• <b>SYSTEM SETTINGS · SHOP</b>\n\n"
f"<blockquote>• Products: <b>{len(prods)}</b> · Stock: <b>{stock}</b>\n"
f"• Pending deposits: <b>{pend}</b>\n"
f"✎ Nagad: <code>{html.escape(_ze1())}</code>\n\n"
"একই ধরনের অপশন এক গ্রুপে রাখা হয়েছে।</blockquote>"
)
def _zd3():
 pend = len(_zbx())
 cs = len(_zls())
 return [
_zid("shop"),
[_IB("• Products (Proxy)", "shp_grp_prod", "primary")],
[_IB(f"• Deposits ({pend} pending)", "shp_grp_dep", "danger" if pend else "success")],
[_IB("▦ Orders & Extra", "shp_grp_extra", "primary")],
[_IB("▦ COOKIE FILES", "shp_a_cbf", "success")],
[_IB("▲ CLOSE", "close_admin_menu", "danger")],
]
def _zlo():
 cs = len(_zls())
 return [
[_IB("⛩️️ PROXY SELL", "shp_a_cat_proxy", "primary")],
[_IB("← Back", "shp_a_home", "danger")],
]
def _zme():
 pend = len(_zbx())
 return [
[_IB("• DEPOSIT SETTINGS", "shp_a_dset", "success")],
[_IB(f"• DEPOSIT APPROVE ({pend})", "shp_a_dep", "danger" if pend else "success")],
[_IB("← Back", "shp_a_home", "danger")],
]
def _zko():
 return [
[_IB("• ORDERS", "shp_a_ord", "primary")],
[_IB("• CUSTOM BUTTONS", "shp_a_cb", "success")],
[_IB("← Back", "shp_a_home", "danger")],
]
async def _zob(update, context):
 await _RT(update,_zd2(), parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_zd3()))
def _zo2(cat):
 c = _zca[cat]
 on = _zep(cat)
 items = _zjf(cat)
 lines = []
 for _pid, p in items:
  mark = "•" if p.get("on", True) else "▲"
  lines.append(f"{mark} <b>{html.escape(p['name'])}</b> — {_fm(p['price'])} BDT | • {len(p.get('stock', []))} | • {p.get('sold', 0)}")
 body = "\n".join(lines) if lines else "No products yet. Tap • ADD PRODUCT."
 text = f"{c['icon']} <b>{c['name']} SELL</b>\n\n<blockquote>{body}</blockquote>"
 rows = [[_IB(f"{'•' if on else '▲'} SELLING: {'ON' if on else 'OFF'}", f"shp_a_cattog_{cat}", "success" if on else "danger")]]
 for pid, p in items:
  rows.append([_IB(f"⛩️️️ {p['name']} · {_fm(p['price'])} BDT · •{len(p.get('stock', []))}", f"shp_a_p_{pid}", "primary")])
 rows.append([_IB("• ADD PRODUCT", f"shp_a_padd_{cat}", "success")])
 rows.append([_IB("▲ BACK", "shp_a_home", "danger")])
 return text, rows
def _zb3(pid):
 p = _zz().get(pid)
 if not p:
  return None, None
 on = p.get("on", True)
 text = (
f"{_zca[p['cat']]['icon']} <b>{html.escape(p['name'])}</b>\n\n"
f"<blockquote>• Price: <b>{_fm(p['price'])} BDT</b>\n"
f"• Stock: <b>{len(p.get('stock', []))}</b>\n"
f"• Sold: <b>{p.get('sold', 0)}</b>\n"
f"Status: <b>{'ON' if on else 'OFF'}</b></blockquote>"
)
 rows = [
[_IB("• ADD STOCK", f"shp_a_pstock_{pid}", "success"), _IB("• SET PRICE", f"shp_a_pprice_{pid}", "primary")],
[_IB("✎ RENAME", f"shp_a_pname_{pid}", "primary"), _IB(f"{'•' if on else '▲'} {'ON' if on else 'OFF'}", f"shp_a_ptog_{pid}", "success" if on else "danger")],
[_IB("▲ CLEAR STOCK", f"shp_a_pclr_{pid}", "danger"), _IB("▲ DELETE", f"shp_a_pdel_{pid}", "danger")],
[_IB("▲ BACK", f"shp_a_cat_{p['cat']}", "danger")],
]
 return text, rows
def _zn8():
 cbs = _zc(_z0)
 lines = [f"{'•' if b.get('on', True) else '▲'} {html.escape(b.get('label', ''))}" for b in cbs.values()]
 body = "\n".join(lines) if lines else "No custom buttons yet."
 text = (
"• <b>CUSTOM BUTTONS</b>\n\n"
f"<blockquote>{body}</blockquote>\n"
"<i>Each custom button appears in the users' main menu. When tapped it shows your text (and an optional link button).</i>"
)
 rows = []
 for cid, b in cbs.items():
  on = b.get("on", True)
  rows.append([
_IB(f"{'•' if on else '▲'} {b.get('label', '')}", f"shp_a_cbt_{cid}", "success" if on else "danger"),
_IB("▲", f"shp_a_cbd_{cid}", "danger"),
])
 rows.append([_IB("• ADD CUSTOM BUTTON", "shp_a_cbadd", "success")])
 rows.append([_IB("▲ BACK", "shp_a_home", "danger")])
 return text, rows
def _zkd():
 on = _zh6()
 text = (
"• <b>DEPOSIT SETTINGS</b>\n\n"
f"<blockquote>✎ Nagad number: <code>{html.escape(_ze1())}</code>\n"
f"• Minimum deposit: <b>{_fm(_zck())} BDT</b>\n"
f"Status: <b>{'ON' if on else 'OFF'}</b></blockquote>"
)
 rows = [
[_IB("✎ CHANGE NAGAD NUMBER", "shp_a_dnum", "primary")],
[_IB(f"• MIN DEPOSIT: {_fm(_zck())} BDT ✎", "shp_a_dmin", "primary")],
[_IB(f"{'•' if on else '▲'} DEPOSIT: {'ON' if on else 'OFF'}", "shp_a_dtog", "success" if on else "danger")],
[_IB("▲ BACK", "shp_a_home", "danger")],
]
 return text, rows
def _zg4():
 pend = _zbx()[:10]
 if not pend:
  return "• <b>DEPOSIT APPROVE</b>\n\n<blockquote>No pending deposit requests.</blockquote>", [[_IB("▲ BACK", "shp_a_home", "danger")]]
 lines = []
 rows = []
 for did, d in pend:
  lines.append(
f"🆔 <code>{did}</code>\n"
f"• {_zcn(d['uid'])} — <code>{d['uid']}</code>\n"
f"• <b>{_fm(d['amount'])} BDT</b> | TrxID: <code>{html.escape(d['trx'])}</code>\n• {d['time']}"
)
  rows.append([
_IB(f"• APPROVE {_fm(d['amount'])}", f"shp_a_dok_{did}", "success"),
_IB("▲ REJECT", f"shp_a_dno_{did}", "danger"),
])
 rows.append([_IB("• REFRESH", "shp_a_dep", "primary"), _IB("▲ BACK", "shp_a_home", "danger")])
 text = "• <b>DEPOSIT APPROVE</b> (pending)\n\n" + "\n\n".join(f"<blockquote>{l}</blockquote>" for l in lines)
 return text, rows
async def _zo0(context, did, approve, admin_id):
 async with _zaw:
  deps = _zc(_zad)
  d = deps.get(did)
  if not d:
   return None, "Deposit not found."
  if d.get("status") != "pending":
   return d, f"Already {d.get('status')}."
  d["status"] = "approved" if approve else "rejected"
  d["by"] = str(admin_id)
  d["decided"] = _zb4()
  _zf(deps, _zad)
  if approve:
   try:
    d["new_balance"] = await _zw(d["uid"], float(d["amount"]))
   except Exception as e:
    d["status"] = "pending"
    _zf(deps, _zad)
    return d, f"Balance update failed: {e}"
   _zf(deps, _zad)
 try:
  if approve:
   await context.bot.send_message(
int(d["uid"]),
f"• <b>DEPOSIT APPROVED</b>\n\n<blockquote>• Added: <b>{_fm(d['amount'])} BDT</b>\n"
f"• New balance: <b>{_zh(d.get('new_balance', 0))} BDT</b></blockquote>",
parse_mode=_PH)
  else:
   await context.bot.send_message(
int(d["uid"]),
f"▲ <b>DEPOSIT REJECTED</b>\n\n<blockquote>• Amount: {_fm(d['amount'])} BDT\nTrxID: <code>{html.escape(d['trx'])}</code>\n"
f"Contact support if this is a mistake.</blockquote>",
parse_mode=_PH)
 except Exception:
  pass
 return d, None
def _zrt():
 users = _zc(_zk)
 total = sum(float(v.get("balance", 0)) for v in users.values())
 text = (
"• <b>USER MANAGE</b>\n\n"
f"<blockquote>• Users: <b>{len(users)}</b>\n• Total balance: <b>{total:.2f} BDT</b>\n"
f"▲ Banned: <b>{len(_zak())}</b></blockquote>"
)
 rows = [
[_IB("⌕ FIND USER (status · balance · ban)", "shp_a_umfind", "primary")],
[_IB("➤ BROADCAST", "ss_um_bc", "success")],
[_IB("• ALL USERS (ID + BALANCE)", "ss_um_all", "primary"), _IB("✕ BAN LIST", "ss_um_ban", "danger")],
[_IB("▲ BACK", "ss_home", "danger")],
]
 return text, rows
def _zm7(target):
 target = str(target)
 users = _zc(_zk)
 if target not in users:
  return None, None
 rec = users[target]
 banned = _zj(target)
 stats = _zc5(target)
 deps = [d for d in _zc(_zad).values() if str(d.get("uid")) == target and d.get("status") == "approved"]
 orders = [o for o in _zc(_zde).values() if str(o.get("uid")) == target]
 text = (
"• <b>USER</b>\n\n"
f"<blockquote>®️️ {_zcn(target)}\n• ID: <code>{target}</code>\n"
f"• Balance: <b>{_zh(rec.get('balance', 0))} BDT</b>\n"
f"• Deposited: <b>{_fm(sum(float(d['amount']) for d in deps))} BDT</b> ({len(deps)})\n"
f"• Orders: <b>{len(orders)}</b>\n"
f"Today: <b>{stats['today_numbers']}</b> numbers / <b>{stats['today_otps']}</b> OTP\n"
f"7 days: <b>{stats['last7d_numbers']}</b> / <b>{stats['last7d_otps']}</b>\n"
f"All time: <b>{stats['total_numbers']}</b> / <b>{stats['total_otps']}</b>\n"
f"Status: <b>{'▲ BANNED' if banned else '• ACTIVE'}</b></blockquote>"
)
 rows = [
[_IB("• ADD BALANCE", f"shp_a_uadd_{target}", "success"), _IB("▲ REMOVE BALANCE", f"shp_a_urem_{target}", "danger")],
[_IB("• UNBAN" if banned else "▲ BAN", f"shp_a_uban_{target}", "primary" if banned else "danger")],
[_IB("≋ CHECK ALL DATA", f"full_logs_{target}", "primary")],
[_IB("▲ BACK", "shp_a_um", "danger")],
]
 return text, rows
def _zq0():
 orders = sorted(_zc(_zde).values(), key=lambda o: o.get("time", ""), reverse=True)[:15]
 if not orders:
  return "• <b>ORDERS</b>\n\n<blockquote>No orders yet.</blockquote>"
 lines = [
f"{_zca.get(o.get('cat'), {}).get('icon', '•')} <b>{html.escape(o.get('name', ''))}</b> — {_fm(o.get('price', 0))} BDT\n"
f"• <code>{o.get('uid')}</code> | • {o.get('time')}"
for o in orders
]
 return "• <b>ORDERS</b> (last 15)\n\n" + "\n\n".join(f"<blockquote>{l}</blockquote>" for l in lines)
def _zll(cat):
 c = _zca[cat]
 if not _zep(cat):
  return f"{c['icon']} <b>{c['name']}</b>\n\n<blockquote>Selling is paused right now. Please try again later.</blockquote>", []
 items = [(pid, p) for pid, p in _zjf(cat) if p.get("on", True)]
 if not items:
  return f"{c['icon']} <b>{c['name']}</b>\n\n<blockquote>No product available right now.</blockquote>", []
 text = f"{c['icon']} <b>BUY {c['name']}</b>\n\n<blockquote>Select a product below ✎</blockquote>"
 rows = []
 for pid, p in items:
  n = len(p.get("stock", []))
  if n > 0:
   rows.append([_IB(f"{p['name']} — {_fm(p['price'])} BDT [{n} left]", f"shp_u_p_{pid}", "success")])
  else:
   rows.append([_IB(f"▲ {p['name']} (sold out)", "shp_u_oos", "danger")])
 return text, rows
def _zkw(cat):
 text, rows = _zll(cat)
 if cat == "cookies" and _zq("cookie_sell_on", True):
  rows = list(rows) + [[_IB("• কুকিজ বিক্রি করুন", "shp_u_csell", "primary")]]
 return text, rows
async def _zpc(update, context, cat):
 text, rows = _zkw(cat)
 await _RT(update,text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows) if rows else None)
async def _zph(uid, pid):
 async with _zaw:
  prods = _zz()
  p = prods.get(pid)
  if not p or not p.get("on", True):
   return None, "▲ This product is not available."
  if not _zep(p["cat"]):
   return None, "▲ Selling is paused right now."
  if not p.get("stock"):
   return None, "▲ SOLD OUT."
  price = float(p["price"])
  newbal = await _zdq(uid, price)
  if newbal is None:
   return None, "LOW"
  item = p["stock"].pop(0)
  p["sold"] = p.get("sold", 0) + 1
  _za2(prods)
  orders = _zc(_zde)
  oid = _sid()
  orders[oid] = {"uid": str(uid), "pid": pid, "name": p["name"], "cat": p["cat"],
"price": price, "item": item, "time": _zb4()}
  _zf(orders, _zde)
  return {"id": oid, "name": p["name"], "cat": p["cat"], "price": price, "item": item, "balance": newbal}, None
async def _zga(message, context):
 if not _zh6():
  await message.reply_text("• <b>DEPOSIT</b>\n\n<blockquote>Deposit is closed right now. Please try again later.</blockquote>", parse_mode=_PH)
  return
 _UD(context)["shop_mode"] = {"k": "dep_amount"}
 await message.reply_text(
"• <b>DEPOSIT</b>\n\n"
f"<blockquote>• Minimum: <b>{_fm(_zck())} BDT</b>\n"
"Send the amount (BDT) you want to add:</blockquote>",
parse_mode=_PH, reply_markup=_zb()
)
def _zjv(amount):
 num = _ze1()
 text = (
"• <b>DEPOSIT — NAGAD</b>\n\n"
f"<blockquote>✎ Nagad (Personal): <code>{html.escape(num)}</code>\n"
f"• Amount: <b>{_fm(amount)} BDT</b></blockquote>\n\n"
"1️⃣ Open your Nagad app → <b>Send Money</b> to the number above.\n"
f"2️⃣ Send exactly <b>{_fm(amount)} BDT</b>.\n"
"3️⃣ Copy the <b>TrxID</b> from the confirmation and send it here ✎"
)
 markup = None
 if CopyTextButton is not None:
  markup = InlineKeyboardMarkup([[InlineKeyboardButton(f"• COPY {num}", copy_text=CopyTextButton(text=num), style="primary")]])
 return text, markup
async def _zo1(update, context, uid, amount, trx):
 async with _zaw:
  deps = _zc(_zad)
  if any(str(d.get("trx", "")).upper() == trx.upper() and d.get("status") != "rejected" for d in deps.values()):
   return None
  did = _sid()
  deps[did] = {"uid": str(uid), "amount": float(amount), "trx": trx, "status": "pending", "time": _zb4()}
  _zf(deps, _zad)
 note = (
"• <b>NEW DEPOSIT REQUEST</b>\n\n"
f"<blockquote>🆔 <code>{did}</code>\n• {_zcn(uid)} — <code>{uid}</code>\n"
f"• Amount: <b>{_fm(amount)} BDT</b>\n• TrxID: <code>{html.escape(trx)}</code>\n• {deps[did]['time']}</blockquote>"
)
 markup = InlineKeyboardMarkup([[
_IB(f"• APPROVE {_fm(amount)}", f"shp_a_dok_{did}", "success"),
_IB("▲ REJECT", f"shp_a_dno_{did}", "danger"),
]])
 for adm in ADMINS:
  try:
   await context.bot.send_message(adm, note, parse_mode=_PH, reply_markup=markup)
  except Exception:
   pass
 return did
def _num(text):
 try:
  v = float(text.strip().replace(",", ""))
  return v if v > 0 else None
 except (TypeError, ValueError):
  return None
async def _znp(update, context, text):
 uid = update.effective_user.id
 admin = is_admin(uid)
 ud = _UD(context)
 mode = ud.get("shop_mode")
 if not admin and _zj(uid):
  return False
 if await _znt(update, context, text):
  return True
 if mode and text in _ze7():
  ud["shop_mode"] = None
  mode = None
 if mode and text == "▲ CANCEL":
  ud["shop_mode"] = None
  await _RT(update,"▲ CANCELLED", reply_markup=_zd() if admin and ud.get("admin_mode") else _ze(uid))
  return True
 if mode:
  k = mode.get("k")
  back_kb = _zd() if admin else _ze(uid)
  if k == "csub":
   await _zk3(update, context, text)
   return True
  if k == "csub_price" and admin:
   amt = _num(text)
   if amt is None or amt <= 0:
    await _RT(update,"▲ সঠিক সংখ্যা লিখুন, যেমন 50")
    return True
   ud["shop_mode"] = None
   err = await _zk4(context, mode["sid"], True, amt, uid)
   if err:
    await _RT(update,f"▲ {err}", reply_markup=back_kb)
    return True
   t, rows = _zml(mode["sid"])
   await _RT(update,"• Approved, টাকা যোগ হয়েছে।", reply_markup=back_kb)
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "dep_amount":
   amt = _num(text)
   if amt is None:
    await _RT(update,"▲ Send a valid amount, e.g. 100")
    return True
   if amt < _zck():
    await _RT(update,f"▲ Minimum deposit is {_fm(_zck())} BDT.")
    return True
   ud["shop_mode"] = {"k": "dep_trx", "amount": amt}
   msg, markup = _zjv(amt)
   await _RT(update,msg, parse_mode=_PH, reply_markup=markup)
   return True
  if k == "dep_trx":
   trx = text.strip()
   if not re.fullmatch(r"[A-Za-z0-9]{6,20}", trx):
    await _RT(update,"▲ Invalid TrxID. Send only the TrxID (letters/numbers).")
    return True
   did = await _zo1(update, context, uid, mode["amount"], trx)
   ud["shop_mode"] = None
   if not did:
    await _RT(update,"▲ This TrxID was already submitted.", reply_markup=_ze(uid))
    return True
   await _RT(update,
"• <b>DEPOSIT REQUEST SENT</b>\n\n"
f"<blockquote>• {_fm(mode['amount'])} BDT | TrxID: <code>{html.escape(trx)}</code>\n"
"An admin will verify and add your balance soon.</blockquote>",
parse_mode=_PH, reply_markup=_ze(uid))
   return True
  if not admin:
   ud["shop_mode"] = None
   return False
  if k == "padd_name":
   ud["shop_mode"] = {"k": "padd_price", "cat": mode["cat"], "name": text.strip()[:60]}
   await _RT(update,"• Send the PRICE (BDT) for this product:")
   return True
  if k == "padd_price":
   price = _num(text)
   if price is None:
    await _RT(update,"▲ Send a valid price, e.g. 50")
    return True
   async with _zaw:
    prods = _zz()
    pid = _sid()
    prods[pid] = {"cat": mode["cat"], "name": mode["name"], "price": price, "stock": [], "on": True, "sold": 0}
    _za2(prods)
   ud["shop_mode"] = None
   await _RT(update,"• Product created. Now add stock ✎", reply_markup=back_kb)
   t, rows = _zb3(pid)
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "pstock":
   lines = [l.strip() for l in text.splitlines() if l.strip()]
   async with _zaw:
    prods = _zz()
    if mode["pid"] in prods:
     prods[mode["pid"]].setdefault("stock", []).extend(lines)
     _za2(prods)
   ud["shop_mode"] = None
   await _RT(update,f"• {len(lines)} item(s) added to stock.", reply_markup=back_kb)
   t, rows = _zb3(mode["pid"])
   if t:
    await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "pprice":
   price = _num(text)
   if price is None:
    await _RT(update,"▲ Send a valid price, e.g. 50")
    return True
   async with _zaw:
    prods = _zz()
    if mode["pid"] in prods:
     prods[mode["pid"]]["price"] = price
     _za2(prods)
   ud["shop_mode"] = None
   await _RT(update,"• Price updated.", reply_markup=back_kb)
   t, rows = _zb3(mode["pid"])
   if t:
    await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "pname":
   async with _zaw:
    prods = _zz()
    if mode["pid"] in prods:
     prods[mode["pid"]]["name"] = text.strip()[:60]
     _za2(prods)
   ud["shop_mode"] = None
   await _RT(update,"• Name updated.", reply_markup=back_kb)
   t, rows = _zb3(mode["pid"])
   if t:
    await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "cb_label":
   label = text.strip()[:40]
   if label in _ze7():
    await _RT(update,"▲ A button with this name already exists. Send another name:")
    return True
   ud["shop_mode"] = {"k": "cb_text", "label": label}
   await _RT(update,"✎ Send the TEXT users will see when they tap this button:")
   return True
  if k == "cb_text":
   ud["shop_mode"] = {"k": "cb_url", "label": mode["label"], "text": text}
   await _RT(update,"• Send a LINK (https://...) for a link button, or send <code>-</code> to skip:", parse_mode=_PH)
   return True
  if k == "cb_url":
   url = text.strip()
   if url == "-":
    url = ""
   elif not url.lower().startswith(("http://", "https://", "tg://")):
    await _RT(update,"▲ Link must start with https:// — or send - to skip.")
    return True
   async with _zaw:
    cbs = _zc(_z0)
    cbs[_sid(6)] = {"label": mode["label"], "text": mode["text"], "url": url, "on": True}
    _zf(cbs, _z0)
   ud["shop_mode"] = None
   await _RT(update,"• Custom button added. Users get it on their next /start or menu refresh.", reply_markup=_ze(uid) if not ud.get("admin_mode") else back_kb)
   t, rows = _zn8()
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "dnum":
   num = text.strip()
   if not re.fullmatch(r"\+?\d{10,15}", num):
    await _RT(update,"▲ Send a valid number, e.g. 01XXXXXXXXX")
    return True
   _znq(num)
   ud["shop_mode"] = None
   await _RT(update,f"• Nagad number updated: {num}", reply_markup=back_kb)
   t, rows = _zkd()
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "dmin":
   v = _num(text)
   if v is None:
    await _RT(update,"▲ Send a valid amount, e.g. 20")
    return True
   _zoe(v)
   ud["shop_mode"] = None
   await _RT(update,f"• Minimum deposit: {_fm(v)} BDT", reply_markup=back_kb)
   t, rows = _zkd()
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k == "um_find":
   target = text.strip()
   if not target.isdigit():
    await _RT(update,"▲ Send a numeric Telegram ID.")
    return True
   t, rows = _zm7(target)
   ud["shop_mode"] = None
   if not t:
    await _RT(update,"▲ User not found.", reply_markup=back_kb)
    return True
   await _RT(update,"✎", reply_markup=back_kb)
   await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  if k in ("um_add", "um_rem"):
   amt = _num(text)
   if amt is None:
    await _RT(update,"▲ Send a valid amount, e.g. 50")
    return True
   target = mode["target"]
   ud["shop_mode"] = None
   if k == "um_add":
    newbal = await _zw(target, amt)
    verb = "added to"
   else:
    newbal = await _zdq(target, amt)
    verb = "removed from"
    if newbal is None:
     await _RT(update,"▲ User balance is lower than that amount.", reply_markup=back_kb)
     return True
   await _RT(update,f"• {_fm(amt)} BDT {verb} {target}. New balance: {_zh(newbal)} BDT", reply_markup=back_kb)
   t, rows = _zm7(target)
   if t:
    await _RT(update,t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
   return True
  ud["shop_mode"] = None
  return False
 if admin and text == "• SHOP PANEL" and ud.get("admin_mode") == "main":
  await _zob(update, context)
  return True
 if _zaa(text, "btn_cookies") and _zp("btn_cookies"):
  ud["mode"] = None
  await _zc4(update, context)
  return True
 if _zaa(text, "btn_proxy_vpn") or _zaa(text, "btn_proxy"):
  ud["mode"] = None
  if not _zp("btn_proxy"):
   await _RT(update,"▲ Currently unavailable.")
   return True
  await _zpc(update, context, "proxy")
  return True
 if _zaa(text, "btn_deposit") and _zp("btn_deposit"):
  ud["mode"] = None
  await _zga(update.message, context)
  return True
 for b in _zc0():
  if text == b["label"]:
   ud["mode"] = None
   markup = InlineKeyboardMarkup([[InlineKeyboardButton(b["label"], url=b["url"], style="primary")]]) if b.get("url") else None
   await _RT(update,b.get("text") or b["label"], reply_markup=markup)
   return True
 return False
_zaf = "cookie_subs"
def _zls():
 return [(k, v) for k, v in _zc(_zaf).items() if v.get("status") == "pending"]
def _zse(text):
 return [ln.strip() for ln in str(text).splitlines() if ln.strip()]
def _zml(sid):
 v = _zc(_zaf).get(sid)
 if not v:
  return None, None
 prev = html.escape(v["text"][:600]) + ("…" if len(v["text"]) > 600 else "")
 text = (f"®️ <b>COOKIE REQUEST</b>\n\n<blockquote>• {_zcn(v['uid'])} — <code>{v['uid']}</code>\n"
f"• Items: <b>{len(v['items'])}</b> | • {v['time']}\nStatus: <b>{v['status']}</b></blockquote>\n\n<code>{prev}</code>")
 rows = []
 if v["status"] == "pending":
  rows.append([_IB("• APPROVE", f"shp_a_csok_{sid}", "success"), _IB("▲ REJECT", f"shp_a_csno_{sid}", "danger")])
 elif v["status"] == "approved" and not v.get("stocked"):
  for pid, p in _zjf("cookies"):
   rows.append([_IB(f"• STOCK → {p['name']}", f"shp_a_csst_{sid}_{pid}", "primary")])
 rows.append([_IB("▲ BACK", "shp_a_csl", "danger")])
 return text, rows
def _zrw():
 pend = _zls()
 rows = [[_IB(f"• {_zcn(v['uid'])} · {len(v['items'])} item", f"shp_a_csv_{k}", "primary")] for k, v in pend[:20]]
 on = _zq("cookie_sell_on", True)
 rows.append([_IB(f"{'•' if on else '▲'} USER SELL: {'ON' if on else 'OFF'}", "shp_a_cstog", "success" if on else "danger")])
 rows.append([_IB("▦ COOKIE FILES", "shp_a_cbf", "success")])
 rows.append([_IB("▲ BACK", "shp_a_home", "danger")])
 return f"• <b>COOKIE REQUESTS</b>\n\n<blockquote>Pending: <b>{len(pend)}</b></blockquote>", rows
_za4 = "cookie_batches"
_zcy = 20
def _zmn(uid):
 rec = _zc(_zk).get(str(uid), {})
 return str(rec.get("full_name") or rec.get("username") or uid)
def _zrx(name):
 n = re.sub(r'[\\/:*?"<>|\s]+', "_", str(name)).strip("_")
 return (n[:30] or "user")
async def _zsw(uid, items, sid):
 """User-র কুকিজ ২০টা করে ফাইলে জমা করে। যে ফাইলগুলো পূর্ণ হলো তাদের id ফেরত দেয়।"""
 closed_ids = []
 async with _zaw:
  data = _zc(_za4)
  uid_s = str(uid)
  name = _zmn(uid)
  mine = [(k, b) for k, b in data.items() if b.get("uid") == uid_s]
  open_id = next((k for k, b in mine if not b.get("closed")), None)
  count = len(mine)
  for it in items:
   if open_id is None:
    count += 1
    open_id = _sid()
    while open_id in data:
     open_id = _sid()
    data[open_id] = {"uid": uid_s, "name": name, "no": count, "items": [], "closed": False, "created": _zb4()}
   b = data[open_id]
   b["name"] = name
   b["items"].append({"cookie": it, "time": _zb4(), "sid": sid})
   if len(b["items"]) >= _zcy:
    b["closed"] = True
    b["closed_at"] = _zb4()
    closed_ids.append(open_id)
    open_id = None
  _zf(data, _za4)
 return closed_ids
def _zq6(uid):
 mine = [b for b in _zc(_za4).values() if b.get("uid") == str(uid)]
 cur = next((b for b in mine if not b.get("closed")), None)
 if cur:
  return cur["no"], len(cur["items"])
 return len(mine) + 1, 0
def _zk5(bid):
 data = _zc(_za4)
 b = data.get(bid)
 if not b:
  return None, None
 subs = _zc(_zaf)
 base = f"{_zrx(b.get('name'))}_{b.get('uid')}_file{b.get('no')}"
 head = ["No", "User Name", "User ID", "Cookie", "Submitted", "Status"]
 rows = []
 for i, it in enumerate(b.get("items", []), 1):
  rows.append([i, b.get("name"), b.get("uid"), it.get("cookie", ""), it.get("time", ""), (subs.get(it.get("sid"), {}) or {}).get("status", "pending")])
 try:
  from openpyxl import Workbook
  from openpyxl.styles import Font, PatternFill
  wb = Workbook()
  ws = wb.active
  ws.title = _zrx(b.get("name"))[:30]
  ws.append(head)
  for c in ws[1]:
   c.font = Font(bold=True, color="FFFFFF")
   c.fill = PatternFill("solid", fgColor="1F6FEB")
  for r in rows:
   ws.append(r)
   for c in ws[ws.max_row]:
    if isinstance(c.value, str):
     c.data_type = "s"
  for col, w in zip("ABCDEF", (6, 22, 14, 90, 18, 12)):
   ws.column_dimensions[col].width = w
  ws.freeze_panes = "A2"
  bio = io.BytesIO()
  wb.save(bio)
  return base + ".xlsx", bio.getvalue()
 except Exception as e:
  print(f"[cookie_batch] xlsx failed, using csv: {e}")
  sio = io.StringIO()
  w = csv.writer(sio)
  w.writerow(head)
  for r in rows:
   w.writerow(r)
  return base + ".csv", sio.getvalue().encode("utf-8-sig")
def _zrm():
 data = _zc(_za4)
 items = sorted(data.items(), key=lambda kv: kv[1].get("created", ""), reverse=True)
 done = sum(1 for _, b in items if b.get("closed"))
 rows = []
 for k, b in items[:20]:
  n = len(b.get("items", []))
  rows.append([_IB(f"{'•' if b.get('closed') else '◷'} {str(b.get('name'))[:18]} · #{b.get('no')} · {n}/{_zcy}", f"shp_a_cbd_{k}", "success" if b.get("closed") else "primary")])
 if done:
  rows.append([_IB(f"• সব পূর্ণ ফাইল ZIP ({done})", "shp_a_cbzip", "primary")])
 rows.append([_IB("← Back", "shp_a_home", "danger")])
 text = (f"▦ <b>COOKIE FILES</b>\n\n<blockquote>মোট ফাইল: <b>{len(items)}</b> · পূর্ণ (২০/২০): <b>{done}</b>\n"
"ফাইলে ট্যাপ করলে Google Sheet-এ খোলার মতো Excel ফাইল পাবেন।</blockquote>")
 return text, rows
async def _zmo(bot, chat_id, bids, caption=None):
 for bid in bids:
  fname, content = _zk5(bid)
  if not fname:
   continue
  try:
   await bot.send_document(chat_id, document=io.BytesIO(content), filename=fname, caption=caption)
  except Exception as e:
   print(f"[cookie_batch] send failed: {e}")
async def _zk3(update, context, text):
 uid = update.effective_user.id
 text = (text or "").strip()
 if not text:
  await _RT(update,"▲ খালি লেখা পাঠানো যাবে না।")
  return
 if len(text) > 200000:
  await _RT(update,"▲ অনেক বড়। ছোট করে পাঠান।")
  return
 subs = _zc(_zaf)
 sid = _sid()
 subs[sid] = {"uid": str(uid), "text": text, "items": _zse(text), "status": "pending", "time": _zb4()}
 _zf(subs, _zaf)
 _UD(context)["shop_mode"] = None
 _closed = []
 try:
  _closed = await _zsw(uid, subs[sid]["items"], sid)
 except Exception as e:
  print(f"[cookie_batch] add error: {e}")
 _no, _cnt = _zq6(uid)
 await _RT(update,f"• <b>জমা হয়েছে!</b>\n\n<blockquote>অ্যাডমিন দেখে ঠিক থাকলে টাকা আপনার ব্যালেন্সে যোগ করে দেবেন।\n▦ আপনার ফাইল #{_no}: <b>{_cnt}/{_zcy}</b></blockquote>",
parse_mode=_PH, reply_markup=_ze(uid))
 t, rows = _zml(sid)
 for adm in ADMINS:
  try:
   await context.bot.send_message(adm, t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
 if _closed:
  for adm in ADMINS:
   await _zmo(context.bot, adm, _closed, caption=f"▦ {_zmn(uid)} এর {_zcy}টা কুকিজের ফাইল পূর্ণ হয়েছে •")
async def _zk4(context, sid, approve, price=0.0, admin_id=0):
 async with _zaw:
  subs = _zc(_zaf)
  v = subs.get(sid)
  if not v:
   return "Not found."
  if v.get("status") != "pending":
   return f"Already {v.get('status')}."
  if approve:
   try:
    newbal = await _zw(v["uid"], float(price))
   except Exception as e:
    return f"Balance update failed: {e}"
   v.update(status="approved", price=float(price), by=str(admin_id), decided=_zb4())
  else:
   v.update(status="rejected", by=str(admin_id), decided=_zb4())
  _zf(subs, _zaf)
 try:
  if approve:
   await context.bot.send_message(int(v["uid"]), f"• <b>কুকিজ গৃহীত হয়েছে</b>\n\n<blockquote>• যোগ হয়েছে: <b>{_fm(price)} BDT</b>\n• নতুন ব্যালেন্স: <b>{_zh(newbal)} BDT</b></blockquote>", parse_mode=_PH)
  else:
   await context.bot.send_message(int(v["uid"]), "▲ <b>আপনার কুকিজ গৃহীত হয়নি।</b>", parse_mode=_PH)
 except Exception:
  pass
 return None
async def _zkf(update, context):
 query = update.callback_query
 data = query.data or ""
 if not data.startswith("shp_"):
  return False
 uid = query.from_user.id
 admin = is_admin(uid)
 ud = _UD(context)
 if data == "shp_u_csell":
  if not _zq("cookie_sell_on", True):
   await _zr(query, "▲ এখন বন্ধ আছে", True)
   return True
  ud["shop_mode"] = {"k": "csub"}
  await query.message.reply_text(
"®️ <b>কুকিজ বিক্রি করুন</b>\n\n<blockquote>কুকিজ লিখে পাঠান (প্রতি লাইনে একটা) অথবা .txt ফাইল পাঠান।</blockquote>",
parse_mode=_PH, reply_markup=_zb())
  return True
 if data == "shp_u_oos":
  await _zr(query, "▲ Sold out", True)
  return True
 if data.startswith("shp_u_list_"):
  cat = data[len("shp_u_list_"):]
  if cat in _zca:
   text, rows = _zkw(cat)
   await _zg(query, text, rows)
  return True
 if data.startswith("shp_u_p_"):
  pid = data[len("shp_u_p_"):]
  p = _zz().get(pid)
  if not p or not p.get("on", True):
   await _zr(query, "▲ Not available", True)
   return True
  bal = _zbr(uid).get("balance", 0)
  enough = bal >= float(p["price"])
  text = (
f"{_zca[p['cat']]['icon']} <b>{html.escape(p['name'])}</b>\n\n"
f"<blockquote>• Price: <b>{_fm(p['price'])} BDT</b>\n• Stock: <b>{len(p.get('stock', []))}</b>\n"
f"• Your balance: <b>{_zh(bal)} BDT</b></blockquote>"
)
  rows = []
  if enough:
   rows.append([_IB("• কিনুন", f"shp_u_ask_{pid}", "success")])
  else:
   text += "\n\n▲ <b>Not enough balance.</b>"
   rows.append([_IB("• DEPOSIT", "shp_u_dep", "danger")])
  rows.append([_IB("▲ BACK", f"shp_u_list_{p['cat']}", "primary")])
  await _zg(query, text, rows)
  return True
 if data.startswith("shp_u_ask_"):
  pid = data[len("shp_u_ask_"):]
  p = _zz().get(pid)
  if not p or not p.get("on", True):
   await _zr(query, "▲ Not available", True)
   return True
  text = (
f"▲ <b>আপনি কি নিশ্চিত?</b>\n\n"
f"<blockquote>{_zca[p['cat']]['icon']} <b>{html.escape(p['name'])}</b>\n"
f"• {_fm(p['price'])} BDT আপনার ব্যালেন্স থেকে কাটা হবে।</blockquote>\n\n"
"• চাপলেই কেনা হয়ে যাবে, ফেরত পাওয়া যাবে না।"
)
  await _zg(query, text, [
[_IB("• হ্যাঁ, কিনুন", f"shp_u_buy_{pid}", "success"), _IB("▲ বাতিল", f"shp_u_p_{pid}", "danger")]])
  return True
 if data.startswith("shp_u_buy_"):
  pid = data[len("shp_u_buy_"):]
  order, err = await _zph(uid, pid)
  if err == "LOW":
   await _zr(query, "▲ Not enough balance. Please deposit first.", True)
   return True
  if err:
   await _zr(query, err, True)
   return True
  c = _zca[order["cat"]]
  text = (
f"• <b>PURCHASE SUCCESSFUL</b>\n\n"
f"<blockquote>{c['icon']} <b>{html.escape(order['name'])}</b>\n• Paid: {_fm(order['price'])} BDT\n"
f"• Balance: {_zh(order['balance'])} BDT</blockquote>\n\n"
f"• <b>Your {c['name']}:</b>\n<code>{html.escape(order['item'])}</code>"
)
  await _zg(query, text, [[_IB("▲ BACK", f"shp_u_list_{order['cat']}", "primary")]])
  for adm in ADMINS:
   try:
    await context.bot.send_message(
adm, f"• <b>NEW ORDER</b>\n<blockquote>{c['icon']} {html.escape(order['name'])} — {_fm(order['price'])} BDT\n"
f"• {_zcn(uid)} — <code>{uid}</code></blockquote>", parse_mode=_PH)
   except Exception:
    pass
  return True
 if data == "shp_u_dep":
  await _zga(query.message, context)
  return True
 if not admin:
  await _zr(query, "▲ Admin only", True)
  return True
 if data == "shp_grp_prod":
  await _zg(query, "• <b>PRODUCTS</b>\n\n<blockquote>Proxy প্রোডাক্ট।</blockquote>", _zlo())
  return True
 if data == "shp_grp_dep":
  pend = len(_zbx())
  await _zg(query, f"• <b>DEPOSITS</b>\n\n<blockquote>Pending: <b>{pend}</b></blockquote>", _zme())
  return True
 if data == "shp_grp_extra":
  await _zg(query, "▦ <b>ORDERS & EXTRA</b>\n\n<blockquote>Orders, Custom Buttons, Country ও Fresh Number।</blockquote>", _zko())
  return True
 if data == "shp_a_home":
  await _zg(query, _zd2(), _zd3())
  return True
 if data == "shp_a_cbf":
  t, rows = _zrm()
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_cbd_"):
  bid = data[len("shp_a_cbd_"):]
  await _zr(query, "▦ ফাইল পাঠানো হচ্ছে…")
  await _zmo(context.bot, uid, [bid])
  return True
 if data == "shp_a_cbzip":
  import zipfile
  await _zr(query, "• ZIP বানানো হচ্ছে…")
  zb = io.BytesIO()
  with zipfile.ZipFile(zb, "w", zipfile.ZIP_DEFLATED) as zf:
   for k, b in _zc(_za4).items():
    if b.get("closed"):
     fn, ct = _zk5(k)
     if fn:
      zf.writestr(fn, ct)
  await context.bot.send_document(uid, document=io.BytesIO(zb.getvalue()), filename="cookie_files_completed.zip", caption="• সব পূর্ণ কুকিজ ফাইল")
  return True
 if data == "shp_a_csl":
  t, rows = _zrw()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_cstog":
  _zl("cookie_sell_on", not _zq("cookie_sell_on", True))
  t, rows = _zrw()
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_csv_"):
  t, rows = _zml(data[len("shp_a_csv_"):])
  if t:
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_csok_"):
  sid = data[len("shp_a_csok_"):]
  ud["shop_mode"] = {"k": "csub_price", "sid": sid}
  await query.message.reply_text("• মোট কত টাকা দেবেন? (সংখ্যা লিখুন)", reply_markup=_zb())
  return True
 if data.startswith("shp_a_csno_"):
  err = await _zk4(context, data[len("shp_a_csno_"):], False, 0, uid)
  await _zr(query, err or "▲ Rejected", bool(err))
  t, rows = _zml(data[len("shp_a_csno_"):])
  if t:
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_csst_"):
  _, _, _, sid, pid = data.split("_", 4)
  async with _zaw:
   subs = _zc(_zaf)
   v = subs.get(sid)
   prods = _zz()
   if not v or v.get("status") != "approved" or v.get("stocked") or pid not in prods:
    await _zr(query, "▲ করা যায়নি", True)
    return True
   prods[pid].setdefault("stock", []).extend(v["items"])
   v["stocked"] = True
   _za2(prods)
   _zf(subs, _zaf)
  await _zr(query, f"• {len(v['items'])} item স্টকে যোগ হয়েছে", True)
  t, rows = _zml(sid)
  await _zg(query, t, rows)
  return True
 if data == "shp_a_fresh":
  _zl("fresh_filter", not _zbf())
  await _zr(query, "🆕 ফ্রেশ নাম্বার: " + ("ON" if _zbf() else "OFF"))
  await _zg(query, _zd2(), _zd3())
  return True
 if data == "shp_a_cty":
  t, rows = _zmk(ud)
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_ctys_"):
  t, rows = _zq3(ud, int(data[len("shp_a_ctys_"):]))
  if t:
   await _zg(query, t, rows)
  else:
   await _zr(query, "আবার COUNTRY MANAGE খুলুন", True)
  return True
 if data.startswith("shp_a_ctyr_"):
  i = int(data[len("shp_a_ctyr_"):])
  lst = ud.get("cty_services") or []
  if i >= len(lst):
   await _zr(query, "আবার COUNTRY MANAGE খুলুন", True)
   return True
  svc = lst[i]
  groups = {}
  for r in svc["ranges"]:
   pre = re.sub(r"\D", "", re.sub(r"[xX]+$", "", str(r)).strip())
   flag, cname, cc = _zo(pre, True)
   groups.setdefault((flag, cname, cc), []).append(str(r))
  lines = []
  for (flag, cname, cc), rs in groups.items():
   lines.append(f"{flag} <b>{html.escape(cname)}</b> ({cc}) — {len(rs)}টি\n" + " , ".join(f"<code>{html.escape(x)}</code>" for x in rs[:15])
+ (f" … +{len(rs)-15}" if len(rs) > 15 else ""))
  body = "\n\n".join(lines) or "কোনো রেঞ্জ নেই"
  text = f"• <b>{html.escape(svc['sid'])}</b> — দেশ ও রেঞ্জ\n\n{body}"
  if len(text) > 3900:
   text = text[:3900] + "…"
  await _zg(query, text, [[_IB("▲ BACK", f"shp_a_ctys_{i}", "primary")]])
  return True
 if data.startswith(("shp_a_ctyt_", "shp_a_ctyon_", "shp_a_ctyoff_")):
  parts = data.split("_")
  kind, i = parts[2], int(parts[3])
  lst = ud.get("cty_services") or []
  if i >= len(lst):
   await _zr(query, "আবার COUNTRY MANAGE খুলুন", True)
   return True
  sid = lst[i]["sid"]
  all_cc = [c for c, _f, _n in _zgl(lst[i])]
  cur = _zbi(sid)
  cur = set(all_cc) if cur is None else set(cur)
  if kind == "ctyt":
   cc = "_".join(parts[4:])
   cur ^= {cc}
  elif kind == "ctyon":
   cur = set(all_cc)
  else:
   cur = set()
  _zsc(sid, cur)
  t, rows = _zq3(ud, i)
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_cat_"):
  cat = data[len("shp_a_cat_"):]
  if cat in _zca:
   t, rows = _zo2(cat)
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_cattog_"):
  cat = data[len("shp_a_cattog_"):]
  if cat in _zca:
   _zl("sell_" + cat, not _zep(cat))
   t, rows = _zo2(cat)
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_padd_"):
  cat = data[len("shp_a_padd_"):]
  if cat in _zca:
   ud["shop_mode"] = {"k": "padd_name", "cat": cat}
   await query.message.reply_text(f"✎ Send the {_zca[cat]['name']} product NAME (e.g. USA Proxy 1GB):", reply_markup=_zb())
  return True
 if data.startswith("shp_a_p_"):
  t, rows = _zb3(data[len("shp_a_p_"):])
  if t:
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_pstock_"):
  pid = data[len("shp_a_pstock_"):]
  ud["shop_mode"] = {"k": "pstock", "pid": pid}
  await query.message.reply_text(
"• Send the stock now — <b>one item per line</b> (e.g. one proxy / one VPN account per line).\nEach line is delivered to one buyer.",
parse_mode=_PH, reply_markup=_zb())
  return True
 if data.startswith("shp_a_pprice_"):
  ud["shop_mode"] = {"k": "pprice", "pid": data[len("shp_a_pprice_"):]}
  await query.message.reply_text("• Send the new PRICE (BDT):", reply_markup=_zb())
  return True
 if data.startswith("shp_a_pname_"):
  ud["shop_mode"] = {"k": "pname", "pid": data[len("shp_a_pname_"):]}
  await query.message.reply_text("✎ Send the new NAME:", reply_markup=_zb())
  return True
 if data.startswith("shp_a_ptog_"):
  pid = data[len("shp_a_ptog_"):]
  async with _zaw:
   prods = _zz()
   if pid in prods:
    prods[pid]["on"] = not prods[pid].get("on", True)
    _za2(prods)
  t, rows = _zb3(pid)
  if t:
   await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_pclr_"):
  pid = data[len("shp_a_pclr_"):]
  async with _zaw:
   prods = _zz()
   if pid in prods:
    prods[pid]["stock"] = []
    _za2(prods)
  t, rows = _zb3(pid)
  if t:
   await _zg(query, t, rows)
  await _zr(query, "▲ Stock cleared")
  return True
 if data.startswith("shp_a_pdel_"):
  pid = data[len("shp_a_pdel_"):]
  p = _zz().get(pid)
  if not p:
   return True
  await _zg(
query, f"▲ Delete <b>{html.escape(p['name'])}</b> and its {len(p.get('stock', []))} stock item(s)?",
[[_IB("• YES, DELETE", f"shp_a_pdelok_{pid}", "danger"), _IB("▲ NO", f"shp_a_p_{pid}", "primary")]])
  return True
 if data.startswith("shp_a_pdelok_"):
  pid = data[len("shp_a_pdelok_"):]
  cat = None
  async with _zaw:
   prods = _zz()
   if pid in prods:
    cat = prods[pid]["cat"]
    del prods[pid]
    _za2(prods)
  if cat:
   t, rows = _zo2(cat)
   await _zg(query, t, rows)
  return True
 if data == "shp_a_cb":
  t, rows = _zn8()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_cbadd":
  ud["shop_mode"] = {"k": "cb_label"}
  await query.message.reply_text("• Send the BUTTON NAME (shown in the users' main menu, e.g. • OFFERS):", reply_markup=_zb())
  return True
 if data.startswith("shp_a_cbt_"):
  cid = data[len("shp_a_cbt_"):]
  async with _zaw:
   cbs = _zc(_z0)
   if cid in cbs:
    cbs[cid]["on"] = not cbs[cid].get("on", True)
    _zf(cbs, _z0)
  t, rows = _zn8()
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_cbd_"):
  cid = data[len("shp_a_cbd_"):]
  async with _zaw:
   cbs = _zc(_z0)
   cbs.pop(cid, None)
   _zf(cbs, _z0)
  t, rows = _zn8()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_dset":
  t, rows = _zkd()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_dnum":
  ud["shop_mode"] = {"k": "dnum"}
  await query.message.reply_text("✎ Send the new NAGAD number:", reply_markup=_zb())
  return True
 if data == "shp_a_dmin":
  ud["shop_mode"] = {"k": "dmin"}
  await query.message.reply_text("• Send the new MINIMUM deposit (BDT):", reply_markup=_zb())
  return True
 if data == "shp_a_dtog":
  _zl("deposit_on", not _zh6())
  t, rows = _zkd()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_dep":
  t, rows = _zg4()
  await _zg(query, t, rows)
  return True
 if data.startswith("shp_a_dok_") or data.startswith("shp_a_dno_"):
  approve = data.startswith("shp_a_dok_")
  did = data[len("shp_a_dok_"):]
  d, err = await _zo0(context, did, approve, uid)
  from_list = bool(query.message and query.message.text and query.message.text.startswith("• DEPOSIT APPROVE"))
  if err:
   await _zr(query, err, True)
   if from_list:
    t, rows = _zg4()
    await _zg(query, t, rows)
   elif d:
    try:
     await query.edit_message_reply_markup(reply_markup=None)
    except Exception:
     pass
   return True
  await _zr(query, "• Approved" if approve else "▲ Rejected")
  if from_list:
   t, rows = _zg4()
   await _zg(query, t, rows)
  else:
   await _zg(
query,
f"{'• <b>DEPOSIT APPROVED</b>' if approve else '▲ <b>DEPOSIT REJECTED</b>'}\n\n"
f"<blockquote>🆔 <code>{did}</code>\n• {_zcn(d['uid'])} — <code>{d['uid']}</code>\n"
f"• {_fm(d['amount'])} BDT | TrxID: <code>{html.escape(d['trx'])}</code></blockquote>", [])
  return True
 if data == "shp_a_um":
  t, rows = _zrt()
  await _zg(query, t, rows)
  return True
 if data == "shp_a_umfind":
  ud["shop_mode"] = {"k": "um_find"}
  await query.message.reply_text("✎ Send the user's TELEGRAM ID:", reply_markup=_zb())
  return True
 if data == "shp_a_umtop":
  users = _zc(_zk)
  top = sorted(users.items(), key=lambda kv: float(kv[1].get("balance", 0)), reverse=True)[:10]
  lines = [f"{i}. <code>{u}</code> — {html.escape(v.get('full_name') or '—')} — <b>{float(v.get('balance', 0)):.2f}</b> BDT"
for i, (u, v) in enumerate(top, 1)]
  await _zg(query, "• <b>TOP BALANCES</b>\n\n<blockquote>" + ("\n".join(lines) or "No users") + "</blockquote>",
[[_IB("▲ BACK", "shp_a_um", "danger")]])
  return True
 if data == "shp_a_umold":
  ud["admin_mode"] = "main"
  ud["user_management_mode"] = "main"
  await query.message.reply_text("• User Management:", reply_markup=_z3())
  return True
 if data.startswith("shp_a_uadd_") or data.startswith("shp_a_urem_"):
  add = data.startswith("shp_a_uadd_")
  target = data[len("shp_a_uadd_"):]
  ud["shop_mode"] = {"k": "um_add" if add else "um_rem", "target": target}
  await query.message.reply_text(f"{'•' if add else '▲'} Send the amount (BDT) for user {target}:", reply_markup=_zb())
  return True
 if data.startswith("shp_a_uban_"):
  target = data[len("shp_a_uban_"):]
  if _zj(target):
   _zpr(target)
  else:
   _zp8(target)
  t, rows = _zm7(target)
  if t:
   await _zg(query, t, rows)
  return True
 if data == "shp_a_ord":
  await _zg(query, _zq0(), [[_IB("▲ BACK", "shp_a_home", "danger")]])
  return True
 return True
import unicodedata as _ud
_zmt = "sell_cfg"
_zf2 = "sell_stock"
_zx = "sell_tasks"
_zjb = asyncio.Lock()
_zy = {
"ig": {"name": "Instagram", "icon": "•", "menu": "ইন্সটাগ্রাম কাজ", "title": "ইন্সটাগ্রাম কাজের ধরন নির্বাচন করুন:",
"btn": "ইন্সটাগ্রাম 2FA", "submit": "2FA জমা দিন", "price": 5.0, "direct": False, "style": "primary"},
"fb": {"name": "Facebook", "icon": "•", "menu": "ফেসবুক কাজ", "title": "ফেসবুক কাজের ধরন নির্বাচন করুন:",
"btn": "FB কুকিজ", "submit": "UID জমা দিন", "price": 5.0, "direct": False, "style": "primary"},
"gm": {"name": "Gmail", "icon": "•", "menu": "জিমেইল টাস্ক", "title": "",
"btn": "জিমেইল", "submit": "সাবমিট", "price": 22.0, "direct": True, "style": "success"},
}
_zhy = ("ig", "fb", "gm")
_zr4 = "বাতিল করুন"
L_BACK = "ফিরে যান"
_zsj = "টাস্ক গাইড"
_zra = "টাস্ক বাতিল"
_zr3 = "ভিডিও গাইড (জিমেইল)"
_zez = 60
_zec = 60
def _sn(s):
 return "".join(ch for ch in str(s or "") if _ud.category(ch)[0] in "LMN").lower()
def _zmg(rows):
 return ReplyKeyboardMarkup([[KeyboardButton(text=t, style=s) for t, s in r] for r in rows], resize_keyboard=True)
def _zd4():
 d = _zc(_zmt)
 return d if isinstance(d, dict) else {}
def _zer(d):
 _zf(d, _zmt)
def _zab(sid):
 c = (_zd4().get("svc") or {}).get(sid) or {}
 base = _zy[sid]
 try:
  price = float(c.get("price", base["price"]))
 except (TypeError, ValueError):
  price = base["price"]
 return {"on": bool(c.get("on", True)), "price": price, "pw": str(c.get("pw") or ""),
"pw_list": [p for p in (c.get("pw_list") or []) if p], "batch": int(c.get("batch", 20) or 20),
"guide": str(c.get("guide") or "")}
def _zbz(sid, **kw):
 d = _zd4()
 d.setdefault("svc", {}).setdefault(sid, {}).update(kw)
 _zer(d)
def _zl1(key, default):
 try:
  return int(_zd4().get(key, default))
 except (TypeError, ValueError):
  return default
def _znj():
 a = string.ascii_letters
 core = [secrets.choice(string.ascii_uppercase), secrets.choice(string.ascii_lowercase), secrets.choice(string.digits), secrets.choice("@#$!")]
 core += [secrets.choice(a + string.digits) for _ in range(6)]
 random.SystemRandom().shuffle(core)
 return "".join(core)
def _zl0(sid):
 c = _zab(sid)
 if c["pw_list"]:
  return c["pw_list"][datetime.now().toordinal() % len(c["pw_list"])]
 if c["pw"]:
  return c["pw"]
 d = _zd4()
 auto = d.setdefault("pw_auto", {})
 today = datetime.now().strftime("%Y-%m-%d")
 cur = auto.get(sid)
 if not cur or cur[0] != today:
  cur = [today, _znj()]
  auto[sid] = cur
  _zer(d)
 return cur[1]
def sell_stock(sid):
 v = _zc(_zf2).get(sid, [])
 return v if isinstance(v, list) else []
def _zdc(sid, rows):
 d = _zc(_zf2)
 d[sid] = rows
 _zf(d, _zf2)
def _zov(f):
 return "|".join(str(v).strip().lower() for _, v in sorted(f.items()))
def _zpj(v):
 v = str(v or "").strip().lower()
 if v.startswith(("fb", "face")) or "ফেসবুক" in v:
  return "fb"
 if v.startswith(("ig", "insta")) or "ইন্সটা" in v or "ইনস্টা" in v:
  return "ig"
 if v.startswith(("gm", "gma", "goo", "mail")) or "জিমেইল" in v:
  return "gm"
 return ""
def _zpi(link):
 m = re.search(r"/spreadsheets/d/([A-Za-z0-9_-]+)", link or "")
 if not m:
  return None
 g = re.search(r"[#&?]gid=(\d+)", link)
 return f"https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=csv&gid={g.group(1) if g else 0}"
async def _zrf(link):
 import csv
 url = _zpi(link)
 if not url:
  raise ValueError("এটা Google Sheet এর লিংক নয়।")
 async with httpx.AsyncClient(timeout=30, follow_redirects=True) as c:
  r = await c.get(url)
 if r.status_code != 200 or "<html" in r.text[:300].lower():
  raise ValueError("শিট পড়া যায়নি। Share → 'Anyone with the link' → Viewer করে দিন।")
 return [row for row in csv.reader(io.StringIO(r.text)) if any(x.strip() for x in row)]
def _zrg(rows):
 if not rows:
  return []
 head = [h.strip().lower() for h in rows[0]]
 idx, body = {}, rows
 if any(re.search(r"first|last|mail|user|name|service|সার্ভিস", h) for h in head):
  body = rows[1:]
  for i, h in enumerate(head):
   if "first" in h or h in ("name", "fname"):
    idx.setdefault("first", i)
   elif "last" in h or h == "lname":
    idx.setdefault("last", i)
   elif "mail" in h:
    idx.setdefault("email", i)
   elif "user" in h:
    idx.setdefault("user", i)
   elif "service" in h or "type" in h or "সার্ভিস" in h:
    idx.setdefault("svc", i)
 out = []
 for row in body:
  rec = {}
  if idx:
   for k, i in idx.items():
    if i < len(row) and row[i].strip():
     rec[k] = row[i].strip()
  else:
   cells = [c.strip() for c in row if c.strip()]
   for c in cells:
    if "@" in c:
     rec["email"] = c
   oth = [c for c in cells if "@" not in c]
   if oth:
    rec["first"] = oth[0]
   if len(oth) > 1:
    rec["last"] = oth[1]
  if rec.get("first") or rec.get("email"):
   out.append(rec)
 return out
def _zjp(sid, recs, limit):
 rows = sell_stock(sid)
 seen = {_zov(r.get("f", {})) for r in rows}
 seen |= {_zov(t.get("fields", {})) for t in _zc(_zx).values() if t.get("svc") == sid}
 added = 0
 for rec in recs:
  if added >= limit:
   break
  f = {k: v for k, v in rec.items() if k != "svc"}
  if sid == "gm" and not f.get("email"):
   continue
  k = _zov(f)
  if k in seen:
   continue
  seen.add(k)
  rows.append({"f": f})
  added += 1
 _zdc(sid, rows)
 return added
async def _zns(link, sid=None):
 recs = _zrg(await _zrf(link))
 if sid:
  return {sid: _zjp(sid, recs, _zab(sid)["batch"])}
 has_svc = any(r.get("svc") for r in recs)
 res, pos = {}, 0
 for s in ("fb", "ig", "gm"):
  b = _zab(s)["batch"]
  if has_svc:
   part = [r for r in recs if _zpj(r.get("svc")) == s]
  else:
   part = recs[pos:pos + b]
   pos += b
  res[s] = _zjp(s, part, b)
 return res
def _zky():
 return _zl1("expire_min", _zec) * 60
def _znu(uid, sid):
 now = time.time()
 for tid, t in _zc(_zx).items():
  if t.get("uid") == str(uid) and t.get("svc") == sid and t.get("status") == "assigned" and now - t.get("t0", 0) < _zky():
   return tid, t
 return None
async def _zrc(uid, sid):
 async with _zjb:
  got = _znu(uid, sid)
  if got:
   return got[0], got[1], None
  c = _zab(sid)
  if not c["on"]:
   return None, None, "▲ এই সার্ভিস এখন বন্ধ আছে।"
  rows = sell_stock(sid)
  if not rows:
   return None, None, "▲ এখন কোনো টাস্ক নেই। একটু পরে আবার চেষ্টা করুন।"
  row = rows.pop(0)
  _zdc(sid, rows)
  tid = _sid()
  t = {"uid": str(uid), "svc": sid, "fields": row.get("f", {}), "pw": _zl0(sid), "price": c["price"],
"status": "assigned", "t0": time.time(), "time": _zb4()}
  tasks = _zc(_zx)
  tasks[tid] = t
  _zf(tasks, _zx)
  return tid, t, None
def _zpd(t):
 f, sid = t["fields"], t["svc"]
 e = lambda v: html.escape(str(v))
 if sid == "gm":
  out = f"☏ নিচের তথ্য দিয়ে একাউন্ট খুলুন ও আয় করুন ৳{_fm(t['price'])}\n\n"
  out += f"• First Name : <code>{e(f.get('first', '-'))}</code>\n"
  out += f"• Last Name : <code>{e(f.get('last') or '×')}</code>\n"
  out += f"☏ Email : <code>{e(f.get('email', '-'))}</code>\n"
  out += f"⚿ Password : <code>{e(t['pw'])}</code>\n\n"
  out += "উপরের তথ্য হুবহু ব্যবহার করতে হবে। নাহলে এই টাকার কোনো পেমেন্ট দেওয়া হবে না ▲"
  return out
 out = f"• First name: <code>{e(f.get('first', '-'))}</code>\n• Last name: <code>{e(f.get('last', '-'))}</code>\n"
 if f.get("user"):
  out += f"♟︎ Username: <code>{e(f['user'])}</code>\n"
 if f.get("email"):
  out += f"☏ Email: <code>{e(f['email'])}</code>\n"
 out += f"⚿ Password: <code>{e(t['pw'])}</code>\n\n"
 out += f"• উপরের ক্রেডেনশিয়াল দিয়ে একাউন্ট খুলুন। (৳{_fm(t['price'])})\n\nনিচের বাটন ব্যবহার করে এগিয়ে যান বা কাজের নিয়ম দেখুন।"
 return out
def _zqa(sid):
 s = _zy[sid]
 if sid == "gm":
  return _zmg([[(s["submit"], "success")], [("✕ " + _zra, "danger"), ("☏ " + _zr3, "primary")]])
 return _zmg([[(s["submit"], "success")], [("☏ " + _zsj, "primary")], [("→ " + L_BACK, "danger")]])
def _zof(tid, t, sub, tasks):
 el = time.time() - t.get("t0", 0)
 if el > _zky():
  return False, "টাস্কের সময় শেষ হয়ে গেছে।"
 if el < _zl1("min_secs", _zez):
  return False, "খুব দ্রুত জমা দিয়েছেন — একাউন্ট তৈরি না করেই জমা দেওয়া হয়েছে মনে হচ্ছে।"
 live = ("checking", "pending", "approved")
 if t["svc"] == "fb":
  uidv = sub.get("uid", "")
  if len(set(uidv)) < 4:
   return False, "UID সঠিক নয়।"
  if any(o.get("svc") == "fb" and k != tid and o.get("status") in live and (o.get("sub") or {}).get("uid") == uidv for k, o in tasks.items()):
   return False, "এই UID আগেই জমা হয়েছে।"
 elif t["svc"] == "ig":
  u, key = sub.get("user", "").lower(), sub.get("key", "")
  try:
   pyotp.TOTP(key).now()
  except Exception:
   return False, "2FA কী সঠিক নয়।"
  for k, o in tasks.items():
   if o.get("svc") == "ig" and k != tid and o.get("status") in live:
    os_ = o.get("sub") or {}
    if os_.get("user", "").lower() == u or os_.get("key") == key:
     return False, "এই ইউজারনেম/2FA কী আগেই জমা হয়েছে।"
 return True, ""
def _zqw(v):
 v = str(v)
 if len(set(v)) <= 2:
  return True
 d = [ord(c) for c in v]
 if all(d[i + 1] - d[i] == 1 for i in range(len(d) - 1)) or all(d[i] - d[i + 1] == 1 for i in range(len(d) - 1)):
  return True
 if v.isdigit() and (all((d[i + 1] - d[i]) % 10 == 1 for i in range(len(d) - 1)) or all((d[i] - d[i + 1]) % 10 == 1 for i in range(len(d) - 1))):
  return True
 h = len(v) // 2
 return len(v) % 2 == 0 and v[:h] == v[h:]
def _zdt(t, sub):
 sid, f = t["svc"], t.get("fields", {})
 given = {str(v).strip().lower() for v in list(f.values()) + [t.get("pw", "")] if str(v).strip()}
 if sid == "fb":
  uid = sub.get("uid", "")
  if not re.fullmatch(r"[1-9]\d{9,19}", uid):
   return False, "UID ফরম্যাট ঠিক নেই (০ দিয়ে শুরু হবে না, ১০–২০ ডিজিট)।"
  if _zqw(uid):
   return False, "UID নকল/অর্থহীন মনে হচ্ছে।"
  if uid in given:
   return False, "টাস্কের তথ্যই UID হিসেবে দেওয়া হয়েছে।"
 elif sid == "ig":
  u, key = sub.get("user", ""), sub.get("key", "")
  if not re.fullmatch(r"[A-Za-z0-9._]{1,30}", u) or u.startswith(".") or u.endswith(".") or ".." in u:
   return False, "ইউজারনেম সঠিক নয়।"
  if f.get("user") and u.lower() != f["user"].lower():
   return False, "টাস্কে দেওয়া ইউজারনেম ব্যবহার করা হয়নি।"
  if not re.fullmatch(r"[A-Z2-7]{16,64}", key):
   return False, "2FA কী সঠিক নয়।"
  if len(set(key)) < 8 or _zqw(key):
   return False, "2FA কী নকল মনে হচ্ছে।"
  if key.lower() in given or u.lower() == key.lower():
   return False, "টাস্কের তথ্য 2FA কী হিসেবে দেওয়া হয়েছে।"
 elif sid == "gm":
  if not f.get("email"):
   return False, "টাস্কে ইমেইল নেই।"
 return True, ""
async def _zp2(t, sub):
 if not (_zd4().get("ai") or {}).get("on", True):
  return True, "", "skipped"
 ok, reason = _zdt(t, sub)
 return ok, reason, "ai"
def _zoh(tid):
 t = _zc(_zx).get(tid)
 if not t:
  return None, None
 s = _zy[t["svc"]]
 sub = t.get("sub") or {}
 subtxt = "\n".join(f"{k}: <code>{html.escape(str(v))}</code>" for k, v in sub.items()) or "—"
 giv = "\n".join(f"{k}: {html.escape(str(v))}" for k, v in t["fields"].items())
 ai = {"ai": "✓ AI OK", "skipped": "— AI বন্ধ", "error": "▲ ম্যানুয়াল"}.get(t.get("ai_mode", ""), "—")
 text = (f"{s['icon']} <b>{s['name']} TASK</b> · <code>{tid}</code>\n\n<blockquote>• {_zcn(t['uid'])} — <code>{t['uid']}</code>\n"
f"• {_fm(t['price'])} BDT · • {t.get('time', '')}\nStatus: <b>{t['status']}</b> · {ai}</blockquote>\n\n"
f"<b>দেওয়া তথ্য</b>\n{giv}\nPassword: <code>{html.escape(t['pw'])}</code>\n\n<b>জমা</b>\n{subtxt}")
 if t.get("reason"):
  text += f"\n\n✎ {html.escape(t['reason'])}"
 rows = []
 if t["status"] == "pending":
  rows.append([_IB(f"✓ APPROVE {_fm(t['price'])}", f"sell_ok_{tid}", "success"), _IB("✕ REJECT", f"sell_no_{tid}", "danger")])
 rows.append([_IB("← Pending", "sell_pend", "primary")])
 return text, rows
async def _zlp(context, tid):
 text, rows = _zoh(tid)
 for adm in ADMINS:
  try:
   await context.bot.send_message(adm, text, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
async def _zh2(update, context, tid, sub):
 uid = update.effective_user.id
 mk = _ze(uid)
 async with _zjb:
  tasks = _zc(_zx)
  t = tasks.get(tid)
  if not t or t.get("status") != "assigned":
   await _RT(update,"▲ টাস্কটি আর সক্রিয় নেই।", reply_markup=mk)
   _UD(context)["sell_st"] = None
   return
  ok, reason = _zof(tid, t, sub, tasks)
  t["sub"] = sub
  if ok:
   t["status"] = "checking"
  else:
   t.update(status="rejected", reason=reason, decided=_zb4(), by="auto")
  _zf(tasks, _zx)
 if not ok:
  _UD(context)["sell_st"] = None
  await _RT(update,f"▲ <b>টাস্ক রিজেক্ট</b>\n\n<blockquote>{html.escape(reason)}</blockquote>", parse_mode=_PH, reply_markup=mk)
  return
 ai_ok, ai_reason, ai_mode = await _zp2(t, sub)
 async with _zjb:
  tasks = _zc(_zx)
  t = tasks[tid]
  t["ai_mode"] = ai_mode
  if ai_ok:
   t["status"] = "pending"
  else:
   t.update(status="rejected", reason="AI: " + (ai_reason or "কাজে ভুল পাওয়া গেছে"), decided=_zb4(), by="ai")
  _zf(tasks, _zx)
 _UD(context)["sell_st"] = None
 if not ai_ok:
  await _RT(update,f"▲ <b>টাস্ক রিজেক্ট</b>\n\n<blockquote>{html.escape(t['reason'])}</blockquote>", parse_mode=_PH, reply_markup=mk)
  return
 await _RT(update,"• <b>জমা হয়েছে!</b>\n\n<blockquote>অ্যাডমিন অনুমোদন করলে টাকা আপনার ব্যালেন্সে যোগ হবে।</blockquote>",
parse_mode=_PH, reply_markup=mk)
 await _zlp(context, tid)
async def _zog(context, tid, approve, admin_id):
 async with _zjb:
  tasks = _zc(_zx)
  t = tasks.get(tid)
  if not t:
   return "Not found."
  if t.get("status") != "pending":
   return f"Already {t.get('status')}."
  newbal = None
  if approve:
   try:
    newbal = await _zw(t["uid"], float(t["price"]))
   except Exception as e:
    return f"Balance update failed: {e}"
   t.update(status="approved", by=str(admin_id), decided=_zb4())
  else:
   t.update(status="rejected", reason="অ্যাডমিন রিজেক্ট করেছেন", by=str(admin_id), decided=_zb4())
  _zf(tasks, _zx)
 try:
  if approve:
   await context.bot.send_message(int(t["uid"]), f"• <b>টাস্ক অনুমোদিত</b>\n\n<blockquote>• যোগ হয়েছে: <b>{_fm(t['price'])} BDT</b>\n• নতুন ব্যালেন্স: <b>{_zh(newbal)} BDT</b></blockquote>", parse_mode=_PH)
  else:
   await context.bot.send_message(int(t["uid"]), "▲ <b>আপনার টাস্ক রিজেক্ট হয়েছে।</b>", parse_mode=_PH)
 except Exception:
  pass
 return None
async def _zc4(update, context):
 ud = _UD(context)
 ud["sell_st"] = {"lvl": "menu"}
 ud["mode"] = None
 rows = [[(f"{_zy[s]['icon']} {_zy[s]['menu']}", _zy[s]["style"])] for s in _zhy if _zab(s)["on"]]
 if not rows:
  ud["sell_st"] = None
  await _RT(update,"▲ এখন কোনো কাজ চালু নেই।", reply_markup=_ze(update.effective_user.id))
  return
 rows.append([("✕ " + _zr4, "danger")])
 await _RT(update,"নির্বাচন করুন:", reply_markup=_zmg(rows))
async def _zpe(update, context, sid):
 s, c = _zy[sid], _zab(sid)
 _UD(context)["sell_st"] = {"lvl": "type", "svc": sid}
 await _RT(update,s["title"], reply_markup=_zmg([[(f"{s['icon']} {s['btn']} {c['price']:.2f}", "success")], [("→ " + L_BACK, "danger")]]))
async def _zgu(update, context, sid):
 tid, t, err = await _zrc(update.effective_user.id, sid)
 if err:
  await _RT(update,err)
  return
 _UD(context)["sell_st"] = {"lvl": "task", "svc": sid, "tid": tid}
 await _RT(update,_zpd(t), parse_mode=_PH, reply_markup=_zqa(sid))
async def _zfh(update, context, st, text):
 sid, tid = st["svc"], st["tid"]
 if sid == "fb":
  v = text.strip()
  if not re.fullmatch(r"\d{10,20}", v):
   await _RT(update,"▲ UID সঠিক নয়। শুধু সংখ্যা (১০–২০ ডিজিট) পাঠান।")
   return
  st["await"] = False
  await _zh2(update, context, tid, {"uid": v})
 elif sid == "ig":
  tok = text.replace(",", " ").split()
  if len(tok) < 2:
   await _RT(update,"▲ প্রথমে ইউজারনেম, তারপর 2FA কী পাঠান (দুটো আলাদা লাইনে বা স্পেস দিয়ে)।")
   return
  user, key = tok[0].lstrip("@"), "".join(tok[1:]).replace("-", "").upper()
  if not re.fullmatch(r"[A-Z2-7]{16,64}", key):
   await _RT(update,"▲ 2FA কী সঠিক নয় (A–Z ও 2–7, কমপক্ষে ১৬ অক্ষর)।")
   return
  st["await"] = False
  await _zh2(update, context, tid, {"user": user, "key": key})
async def _znt(update, context, text):
 uid = update.effective_user.id
 ud = _UD(context)
 if is_admin(uid) and ud.get("sell_in"):
  if await _zm9(update, context, text):
   return True
 if _zaa(text, "btn_cookies") and _zp("btn_cookies"):
  await _zc4(update, context)
  return True
 st = ud.get("sell_st")
 if not st:
  return False
 if text in _ze7():
  ud["sell_st"] = None
  return False
 n = _sn(text)
 if st.get("await"):
  if n == _sn(L_BACK):
   st["await"] = False
   await _zgu(update, context, st["svc"])
   return True
  await _zfh(update, context, st, text)
  return True
 if n == _sn(_zr4):
  ud["sell_st"] = None
  await _RT(update,"✕ বাতিল করা হয়েছে।", reply_markup=_ze(uid))
  return True
 lvl = st.get("lvl")
 if lvl == "menu":
  for sid in _zhy:
   if n == _sn(_zy[sid]["menu"]):
    if _zy[sid]["direct"]:
     await _zgu(update, context, sid)
    else:
     await _zpe(update, context, sid)
    return True
  return False
 sid = st.get("svc")
 if lvl == "type":
  if n == _sn(L_BACK):
   await _zc4(update, context)
   return True
  c = _zab(sid)
  if n == _sn(f"{_zy[sid]['btn']} {c['price']:.2f}"):
   await _zgu(update, context, sid)
   return True
  return False
 if lvl == "task":
  s = _zy[sid]
  if n == _sn(s["submit"]):
   if sid == "gm":
    await _zh2(update, context, st["tid"], {"done": "yes"})
   else:
    st["await"] = True
    ask = ("আপনার তৈরি করা একাউন্টের <b>UID</b> পাঠান:" if sid == "fb" else
"আপনার একাউন্টের <b>ইউজারনেম</b> এবং <b>2FA কী</b> পাঠান:\n\n<code>username\nKEYKEYKEYKEYKEYK</code>")
    await _RT(update,ask, parse_mode=_PH, reply_markup=_zmg([[("→ " + L_BACK, "danger")]]))
   return True
  if n in (_sn(_zsj), _sn(_zr3)):
   g = _zab(sid)["guide"]
   await _RT(update,g if g else "ℹ️ গাইড এখনো যোগ করা হয়নি।")
   return True
  if n == _sn(_zra):
   async with _zjb:
    tasks = _zc(_zx)
    t = tasks.get(st["tid"])
    if t and t.get("status") == "assigned":
     t.update(status="cancelled", decided=_zb4())
     _zf(tasks, _zx)
     rows = sell_stock(sid)
     rows.append({"f": t["fields"]})
     _zdc(sid, rows)
   await _zc4(update, context)
   return True
  if n == _sn(L_BACK):
   await _zc4(update, context)
   return True
 return False
def _zic():
 return [(k, v) for k, v in _zc(_zx).items() if v.get("status") == "pending"]
def sell_home():
 pend = _zic()
 lines = []
 for s in _zhy:
  c = _zab(s)
  lines.append(f"{_zy[s]['icon']} <b>{_zy[s]['name']}</b> {'•' if c['on'] else '•'} · ৳{_fm(c['price'])} · stock <b>{len(sell_stock(s))}</b>")
 ai = (_zd4().get("ai") or {})
 text = ("• <b>SELL SHOP PANEL</b>\n\n<blockquote>" + "\n".join(lines) + f"\n\n✓ Pending: <b>{len(pend)}</b>\n"
f"• AI check (অফলাইন): <b>{'ON' if ai.get('on', True) else 'OFF'}</b></blockquote>")
 rows = [_zid("sell")]
 rows.append([_IB(f"{_zy[s]['icon']} {_zy[s]['name']} {'• ON' if _zab(s)['on'] else '• OFF'}", f"sell_tgh_{s}",
"success" if _zab(s)["on"] else "danger") for s in _zhy])
 for s in _zhy:
  rows.append([_IB(f"{_zy[s]['icon']} {_zy[s]['name']} সেটিংস", f"sell_s_{s}", "primary")])
 rows += [[_IB("• তিনটা একসাথে ইম্পোর্ট (Sheet)", "sell_in_all_x", "success")],
[_IB(f"✓ Pending / Approve ({len(pend)})", "sell_pend", "danger" if pend else "success")],
[_IB("• AI Check", "sell_ai", "primary"), _IB("◷ Rules", "sell_rules", "primary")],
[_IB("▲ CLOSE", "close_admin_menu", "danger")]]
 return text, rows
def _zae(sid):
 s, c = _zy[sid], _zab(sid)
 mode = "• লিস্ট (প্রতিদিন ঘুরবে)" if c["pw_list"] else ("⚿ ফিক্সড" if c["pw"] else "• অটো (প্রতিদিন নতুন)")
 text = (f"{s['icon']} <b>{s['name']} SETTINGS</b>\n\n<blockquote>Status: <b>{'ON' if c['on'] else 'OFF'}</b>\n"
f"• Price: <b>{_fm(c['price'])}</b> BDT\n• Stock: <b>{len(sell_stock(sid))}</b> · Batch: <b>{c['batch']}</b>\n"
f"⚿ আজকের Password: <code>{html.escape(_zl0(sid))}</code>\nPassword mode: {mode}"
f"{' (' + str(len(c['pw_list'])) + 'টি)' if c['pw_list'] else ''}</blockquote>")
 rows = [[_IB(f"{'• ON' if c['on'] else '• OFF'} (চাপলে বদলাবে)", f"sell_tg_{sid}", "success" if c["on"] else "danger")],
[_IB("⚿ Password দিন", f"sell_in_pw_{sid}", "primary"), _IB("• Random", f"sell_rnd_{sid}", "primary")],
[_IB("• প্রতিদিনের Password লিস্ট", f"sell_in_pwl_{sid}", "primary")],
[_IB("• Price", f"sell_in_price_{sid}", "primary"), _IB("• Batch size", f"sell_in_batch_{sid}", "primary")],
[_IB("• Google Sheet লিংক দিন", f"sell_in_link_{sid}", "success")],
[_IB("☏ গাইড (টেক্সট/লিংক)", f"sell_in_guide_{sid}", "primary")],
[_IB("✖︎ Stock মুছুন", f"sell_clr_{sid}", "danger")],
[_IB("← Back", "sell_home", "danger")]]
 return text, rows
def _zir():
 pend = _zic()
 rows = [[_IB(f"{_zy[v['svc']]['icon']} {_fm(v['price'])} · {v['uid']}", f"sell_v_{k}", "primary")] for k, v in pend[:20]]
 if pend:
  rows.append([_IB(f"✓ সব Approve ({len(pend)})", "sell_okall", "success")])
 rows.append([_IB("← Back", "sell_home", "danger")])
 return f"✓ <b>PENDING TASKS</b>\n\n<blockquote>Pending: <b>{len(pend)}</b></blockquote>", rows
def _zkv():
 on = (_zd4().get("ai") or {}).get("on", True)
 text = ("• <b>AI CHECK (অফলাইন)</b>\n\n<blockquote>জমা দেওয়া কাজ বটের নিয়ম অনুযায়ী নিজেই যাচাই হয়, কোনো API/ইন্টারনেট লাগে না।\n"
"ভুল পেলে সাথে সাথে রিজেক্ট হয়ে ইউজারকে কারণ জানানো হয়।\n\n"
"• Facebook: UID ফরম্যাট, নকল সংখ্যা, টাস্কের তথ্য কপি\n"
"• Instagram: ইউজারনেম নিয়ম, দেওয়া ইউজারনেম মিল, 2FA কী ফরম্যাট ও নকল\n"
"• Gmail: টাস্কের ইমেইল আছে কিনা + সময় ও ডুপ্লিকেট রুল\n\n"
f"Status: <b>{'ON' if on else 'OFF'}</b></blockquote>")
 rows = [[_IB(f"{'• ON' if on else '• OFF'}", "sell_aitg", "success" if on else "danger")],
[_IB("• Test", "sell_aitest", "success")],
[_IB("← Back", "sell_home", "danger")]]
 return text, rows
def _zhc():
 text = ("◷ <b>RULES</b>\n\n<blockquote>"
f"✦ সর্বনিম্ন সময়: <b>{_zl1('min_secs', _zez)}</b> সেকেন্ড (এর আগে জমা দিলে অটো রিজেক্ট)\n"
f"◷ টাস্কের সময়সীমা: <b>{_zl1('expire_min', _zec)}</b> মিনিট</blockquote>")
 rows = [[_IB("✦ Min সেকেন্ড", "sell_in_minsec_x", "primary"), _IB("◷ সময়সীমা", "sell_in_expire_x", "primary")],
[_IB("← Back", "sell_home", "danger")]]
 return text, rows
_zmq = {
"pw": "⚿ আজকের <b>Password</b> পাঠান (কমপক্ষে ৪ অক্ষর):",
"pwl": "• প্রতিদিনের Password লিস্ট পাঠান — <b>প্রতি লাইনে একটা</b>। বট প্রতিদিন পরের টা ব্যবহার করবে:",
"price": "• প্রতি টাস্কের দাম (BDT) পাঠান, যেমন 5:",
"batch": "• একবারে কতটা ইম্পোর্ট হবে (ডিফল্ট 20) — সংখ্যা পাঠান:",
"link": "• <b>Google Sheet লিংক</b> পাঠান (Anyone with the link → Viewer)।\nকলাম: First name, Last name, Email (Gmail এর জন্য)।",
"guide": "☏ গাইডের টেক্সট বা লিংক পাঠান:",
"all": ("• <b>Google Sheet লিংক</b> পাঠান।\n\nশিটে <code>service</code> কলাম থাকলে (fb / ig / gm) সেই অনুযায়ী ভাগ হবে; না থাকলে "
"প্রথম ২০টা → Facebook, পরের ২০টা → Instagram, তার পরের ২০টা → Gmail আলাদাভাবে সেভ হবে।"),
"minsec": "✦ সর্বনিম্ন সেকেন্ড পাঠান (0 = বন্ধ):",
"expire": "◷ টাস্কের সময়সীমা (মিনিট) পাঠান:",
}
async def _zm9(update, context, text):
 ud = _UD(context)
 si = ud.get("sell_in")
 k, sid = si["k"], si.get("svc")
 msg = update.message
 back = _zd()
 if text == "▲ CANCEL":
  ud["sell_in"] = None
  await msg.reply_text("▲ Cancelled.", reply_markup=back)
  return True
 done, screen = None, None
 try:
  if k == "pw":
   v = text.strip()
   if len(v) < 4:
    await msg.reply_text("▲ কমপক্ষে ৪ অক্ষর দিন।")
    return True
   _zbz(sid, pw=v, pw_list=[])
   done, screen = "• Password সেট হয়েছে।", _zae(sid)
  elif k == "pwl":
   lst = [x.strip() for x in text.splitlines() if len(x.strip()) >= 4]
   if not lst:
    await msg.reply_text("▲ কমপক্ষে একটা Password দিন (৪+ অক্ষর, প্রতি লাইনে একটা)।")
    return True
   _zbz(sid, pw_list=lst)
   done, screen = f"• {len(lst)}টি Password সেভ হয়েছে। প্রতিদিন একটা করে ঘুরবে।", _zae(sid)
  elif k == "price":
   v = _num(text)
   if v is None:
    await msg.reply_text("▲ সঠিক সংখ্যা দিন, যেমন 5")
    return True
   _zbz(sid, price=v)
   done, screen = "• Price সেট হয়েছে।", _zae(sid)
  elif k == "batch":
   if not text.strip().isdigit() or not (1 <= int(text) <= 1000):
    await msg.reply_text("▲ ১ থেকে ১০০০ এর মধ্যে সংখ্যা দিন।")
    return True
   _zbz(sid, batch=int(text))
   done, screen = "• Batch size সেট হয়েছে।", _zae(sid)
  elif k == "guide":
   _zbz(sid, guide=text.strip())
   done, screen = "• গাইড সেভ হয়েছে।", _zae(sid)
  elif k in ("link", "all"):
   await msg.reply_text("◷ শিট পড়ছি...")
   try:
    res = await _zns(text.strip(), sid if k == "link" else None)
   except Exception as e:
    await msg.reply_text(f"▲ {e}")
    return True
   summ = "\n".join(f"{_zy[s]['icon']} {_zy[s]['name']}: +{n} (stock {len(sell_stock(s))})" for s, n in res.items())
   done = "• ইম্পোর্ট শেষ:\n" + summ
   screen = _zae(sid) if k == "link" else sell_home()
  elif k in ("minsec", "expire"):
   if not text.strip().isdigit():
    await msg.reply_text("▲ সংখ্যা দিন।")
    return True
   d = _zd4()
   d["min_secs" if k == "minsec" else "expire_min"] = max(0 if k == "minsec" else 1, int(text))
   _zer(d)
   done, screen = "• সেভ হয়েছে।", _zhc()
 except Exception as e:
  ud["sell_in"] = None
  await msg.reply_text(f"▲ Error: {e}", reply_markup=back)
  return True
 ud["sell_in"] = None
 await msg.reply_text(done or "OK", reply_markup=back)
 if screen:
  await msg.reply_text(screen[0], parse_mode=_PH, reply_markup=InlineKeyboardMarkup(screen[1]))
 return True
async def _zkg(update, context):
 q = update.callback_query
 data = q.data or ""
 if not data.startswith("sell_"):
  return False
 uid = q.from_user.id
 if not is_admin(uid):
  await _zr(q, "Admins only.", True)
  return True
 ud = _UD(context)
 if data == "sell_home":
  await _zg(q, *sell_home())
 elif data.startswith("sell_s_"):
  sid = data[7:]
  if sid in _zy:
   await _zg(q, *_zae(sid))
 elif data.startswith("sell_tgh_"):
  sid = data[9:]
  if sid in _zy:
   _zbz(sid, on=not _zab(sid)["on"])
   await _zg(q, *sell_home())
 elif data.startswith("sell_tg_"):
  sid = data[8:]
  if sid in _zy:
   _zbz(sid, on=not _zab(sid)["on"])
   await _zg(q, *_zae(sid))
 elif data.startswith("sell_rnd_"):
  sid = data[9:]
  if sid in _zy:
   _zbz(sid, pw=_znj(), pw_list=[])
   await _zg(q, *_zae(sid))
 elif data.startswith("sell_clr_"):
  sid = data[9:]
  if sid in _zy:
   await _zg(q, f"✖︎ <b>{_zy[sid]['name']}</b> এর {len(sell_stock(sid))}টি stock মুছবেন?",
[[_IB("✓ হ্যাঁ, মুছুন", f"sell_clrok_{sid}", "danger"), _IB("← না", f"sell_s_{sid}", "primary")]])
 elif data.startswith("sell_clrok_"):
  sid = data[11:]
  if sid in _zy:
   _zdc(sid, [])
   await _zg(q, *_zae(sid))
 elif data.startswith("sell_in_"):
  parts = data.split("_", 3)
  if len(parts) == 4 and parts[2] in _zmq:
   ud["sell_in"] = {"k": parts[2], "svc": parts[3] if parts[3] in _zy else None}
   await q.message.reply_text(_zmq[parts[2]], parse_mode=_PH, reply_markup=_zb())
 elif data == "sell_pend":
  await _zg(q, *_zir())
 elif data.startswith("sell_v_"):
  text, rows = _zoh(data[7:])
  if text:
   await _zg(q, text, rows)
 elif data.startswith("sell_ok_") or data.startswith("sell_no_"):
  approve = data.startswith("sell_ok_")
  tid = data[8:]
  err = await _zog(context, tid, approve, uid)
  if err:
   await _zr(q, f"▲ {err}", True)
  text, rows = _zoh(tid)
  if text:
   await _zg(q, text, rows)
 elif data == "sell_okall":
  n = 0
  for tid, _ in _zic():
   if await _zog(context, tid, True, uid) is None:
    n += 1
  await _zr(q, f"✓ {n}টি Approve হয়েছে", True)
  await _zg(q, *_zir())
 elif data == "sell_ai":
  await _zg(q, *_zkv())
 elif data == "sell_aitg":
  d = _zd4()
  ai = d.setdefault("ai", {})
  ai["on"] = not ai.get("on", True)
  _zer(d)
  await _zg(q, *_zkv())
 elif data == "sell_aitest":
  t = {"svc": "fb", "fields": {"first": "Test", "last": "User"}, "pw": "x"}
  r1 = _zdt(t, {"uid": "100012345678901"})
  r2 = _zdt(t, {"uid": "111111111111111"})
  await _zr(q, f"✓ সঠিক UID → {'পাস' if r1[0] else 'রিজেক্ট'}\n▲ নকল UID → {'পাস' if r2[0] else 'রিজেক্ট: ' + r2[1]}", True)
 elif data == "sell_rules":
  await _zg(q, *_zhc())
 return True
async def _zkz(update, context, uid):
 if _UD(context).get("broadcast_mode") and is_admin(uid):
  _UD(context)["broadcast_mode"] = False
  user_db = _zc(_zk)
  all_uids = list(user_db.keys())
  if not all_uids:
   await _RT(update,"▲ No users found to send to!")
   return
  success_ids, fail_ids = [], []
  status_msg = await _RT(update,f"• <b>Broadcast started...</b>\n✎ Target: {len(all_uids)} users.", parse_mode=_PH)
  def format_broadcast_caption(caption_text):
   if not caption_text:
    return "<blockquote>▲ <b>ADMIN NOTICE :</b></blockquote>"
   formatted = re.sub(r'(\d{3,}[xX]{3,})', r'<code>\1</code>', str(caption_text))
   return f"<blockquote>▲ <b>ADMIN NOTICE :</b></blockquote>\n\n{formatted}"
  for user_id_str in all_uids:
   try:
    target_id = int(user_id_str)
    if update.message.text:
     await context.bot.send_message(
chat_id=target_id,
text=format_broadcast_caption(update.message.text),
parse_mode=_PH
)
    elif update.message.photo:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_photo(
chat_id=target_id,
photo=update.message.photo[-1].file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.video:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_video(
chat_id=target_id,
video=update.message.video.file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.document:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_document(
chat_id=target_id,
document=update.message.document.file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.audio:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_audio(
chat_id=target_id,
audio=update.message.audio.file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.voice:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_voice(
chat_id=target_id,
voice=update.message.voice.file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.animation:
     caption = format_broadcast_caption(update.message.caption) if update.message.caption else None
     await context.bot.send_animation(
chat_id=target_id,
animation=update.message.animation.file_id,
caption=caption,
parse_mode=_PH if caption else None
)
    elif update.message.sticker:
     await context.bot.send_sticker(
chat_id=target_id,
sticker=update.message.sticker.file_id
)
    else:
     try:
      await context.bot.copy_message(
chat_id=target_id,
from_chat_id=update.message.chat_id,
message_id=update.message.message_id
)
     except:
      await context.bot.send_message(
chat_id=target_id,
text="▲ <b>ADMIN NOTICE :</b>\n\nYou have a new message, but it could not be displayed.",
parse_mode=_PH
)
    success_ids.append(user_id_str)
   except Exception as e:
    print(f"Broadcast fail to {user_id_str}: {e}")
    fail_ids.append(user_id_str)
   await asyncio.sleep(0.05)
  report_text = (
f"• <b>ADMIN NOTICE COMPLETE !</b>\n\n"
f"• <b>BROADCAST REPORT:</b>\n\n"
f"<blockquote>• SUCCESSFULLY SENT: {len(success_ids)} USERS !</blockquote>\n"
f"<blockquote>▲ FAILED TO SEND: {len(fail_ids)} USERS !</blockquote>"
)
  try:
   await context.bot.copy_message(chat_id=_zj5, from_chat_id=update.message.chat_id, message_id=update.message.message_id)
  except Exception as e:
   print(f"[broadcast] channel copy failed: {e}")
  await status_msg.delete()
  await context.bot.send_message(chat_id=uid, text=report_text, parse_mode=_PH, reply_markup=_ze(uid))
  random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
  if success_ids:
   s_file = io.BytesIO(("\n".join(success_ids)).encode()); s_file.name = f"SUCCESS_{random_suffix}.txt"
   await context.bot.send_document(chat_id=uid, document=s_file, caption="• Success User List")
  if fail_ids:
   f_file = io.BytesIO(("\n".join(fail_ids)).encode()); f_file.name = f"FAILED_{random_suffix}.txt"
   await context.bot.send_document(chat_id=uid, document=f_file, caption="▲ Failed User List")
  return True
 return False
async def _zgy(update, context):
 if not update.message:
  return
 uid = update.effective_user.id
 if is_admin(uid) and _UD(context).get("admin_input") and (update.message.text or "").strip():
  global FORCE_JOIN_CHATS, OTP_GROUP_ID, OTP_GROUP_LINK
  mode = _UD(context).get("admin_input")
  raw = (update.message.text or "").strip()
  if raw.lower() in ("cancel", "/cancel", "✕ cancel"):
   _UD(context).pop("admin_input", None)
   await _RT(update, "▲ বাতিল করা হয়েছে।")
   return
  try:
   if mode == "force_join_add":
    label, chat, url = "JOIN", raw, ""
    if "|" in raw:
     parts = [p.strip() for p in raw.split("|", 1)]
     label, chat = parts[0] or "JOIN", parts[1]
    chat = chat.strip()
    if chat.startswith("https://t.me/"):
     url = chat
     chat = "@" + chat.rstrip("/").split("/")[-1]
    elif chat.startswith("t.me/"):
     url = "https://" + chat
     chat = "@" + chat.rstrip("/").split("/")[-1]
    elif chat.startswith("@"):
     url = "https://t.me/" + chat[1:]
    elif chat.lstrip("-").isdigit():
     url = ""
    else:
     if not chat.startswith("@"):
      chat = "@" + chat
     url = "https://t.me/" + chat[1:]
    if any(str(c.get("chat","")).lower() == chat.lower() for c in FORCE_JOIN_CHATS):
     await _RT(update, f"▲ Already exists: <code>{html.escape(chat)}</code>", parse_mode=_PH)
     return
    entry = {"label": f"➤ {label}" if not label.startswith(("➤","☏","•")) else label, "url": url or f"https://t.me/{chat.lstrip('@')}", "chat": chat}
    FORCE_JOIN_CHATS.append(entry)
    _save_force_join()
    _UD(context).pop("admin_input", None)
    await _RT(update, f"✓ Force Join added:\n<code>{html.escape(chat)}</code>", parse_mode=_PH)
    return
   if mode == "otp_set_link":
    link = raw
    if link.startswith("t.me/"):
     link = "https://" + link
    if not link.startswith("http"):
     link = "https://t.me/" + link.lstrip("@")
    OTP_GROUP_LINK = link
    _save_otp_group()
    _UD(context).pop("admin_input", None)
    await _RT(update, f"✓ OTP Group Link set:\n<code>{html.escape(link)}</code>", parse_mode=_PH)
    return
   if mode == "otp_set_id":
    otp_id = int(raw.replace(" ", ""))
    OTP_GROUP_ID = otp_id
    _save_otp_group()
    _UD(context).pop("admin_input", None)
    await _RT(update, f"✓ OTP Group ID set: <code>{otp_id}</code>", parse_mode=_PH)
    return
  except Exception as e:
   await _RT(update, f"▲ Error: {html.escape(str(e)[:120])}", parse_mode=_PH)
   return
 if is_admin(uid) and update.message.photo and (_UD(context).get("await_morning_pic") or _UD(context).get("await_greet_pic") or (update.message.caption or "").strip().lower().startswith("/morning_pic")):
  _s = _zc(_za)
  slot = _UD(context).pop("await_greet_pic", None) or "morning"
  key = {"morning": "morning_photo_id", "afternoon": "afternoon_photo_id", "night": "night_photo_id"}.get(slot, "morning_photo_id")
  _s[key] = update.message.photo[-1].file_id
  if slot == "morning":
   _s["morning_photo_id"] = update.message.photo[-1].file_id
  _zf(_s, _za)
  _UD(context).pop("await_morning_pic", None)
  await _RT(update,f"• {slot} নোটিসের ছবি সেভ হয়েছে।")
  return

 if is_admin(uid) and _UD(context).get("await_svc_icon"):
  sid = _UD(context).pop("await_svc_icon", "")
  raw = (update.message.text or "").strip()
  if raw.lower() == "cancel":
   await _RT(update, "বাতিল।")
   return
  if raw == "-":
   _zicon_set(sid, "")
   await _RT(update, f"• {sid} আইকন রিসেট। এখন: {_zicon_resolve(sid)}")
   return
  # take first grapheme/emoji-ish token
  icon = raw.split()[0][:8] if raw else ""
  _zicon_set(sid, icon)
  await _RT(update, f"✅ {sid} → {icon}")
  return

 if is_admin(uid) and _UD(context).get("await_morning_pic") and (update.message.text or "").strip().lower() == "cancel":
  _UD(context).pop("await_morning_pic", None)
  await _RT(update,"▲ বাতিল করা হয়েছে।")
  return
 if is_admin(uid) and _UD(context).get("edit_tpl") and update.message.text:
  if await _zqu(update, context):
   return
 await remember_user_name(update.effective_user)
 _zol(update)
 text = (update.message.text or "").strip()
 if is_admin(uid) and await _zom(update, context, text):
  return
 if not text:
  if is_admin(uid) and _UD(context).get("broadcast_mode"):
   await _zkz(update, context, uid)
  return
 if not is_admin(uid) and _zcb(uid) is None:
  try:
   maint = _za7()
   if maint["on"]:
    await _RT(update,maint["message"], reply_markup=_ze(uid))
    return
  except Exception:
   pass
 if text in ("▲ BACK TO ADMIN", "▲ BACK TO MAIN") and is_admin(uid):
  _UD(context).pop("pnl_mode", None)
  _UD(context)["admin_ban_mode"] = False
  _UD(context)["admin_unban_mode"] = False
  _UD(context)["add_balance_mode"] = False
  _UD(context)["remove_balance_mode"] = False
  _UD(context)["pending_add_user"] = None
  _UD(context)["pending_remove_user"] = None
  _UD(context)["otp_rate_mode"] = False
  _UD(context)["addnum_mode"] = None
  _UD(context)["editbot_mode"] = None
  _UD(context)["ref_input"] = None
  _UD(context)["min_withdraw_mode"] = False
  _UD(context)["min_withdraw_target"] = None
  _UD(context)["mode"] = None
  _UD(context)["broadcast_mode"] = False
  _UD(context)["shop_mode"] = None
  _UD(context)["sell_in"] = None
  _UD(context)["sell_st"] = None
  _UD(context).pop("subbot_create", None)
  _UD(context).pop("subbot_upload", None)
  _UD(context).pop("subbot_replace", None)
  _UD(context).pop("subbot_link_token", None)
  if text == "▲ BACK TO ADMIN":
   _UD(context)["user_management_mode"] = None
   _UD(context)["system_config_mode"] = None
   _UD(context)["admin_mode"] = "main"
   await _zi9(update, uid)
  else:
   _UD(context)["admin_mode"] = None
   await _RT(update,"▲ Back to main menu.", reply_markup=_ze(uid))
  return
 if text == "➤ ADVANCED" and _UD(context).get("admin_mode") == "main" and (is_admin(uid) or _zcb(uid)):
  await _zp0(update, context)
  return
 if (is_admin(uid) or _zcb(uid)) and _UD(context).get("adv_input_mode"):
  if text == "▲ CANCEL":
   _UD(context).pop("adv_input_mode", None)
   _UD(context).pop("adv_sbc_pending_text", None)
   _UD(context).pop("adv_sbc_pending_when", None)
   _UD(context).pop("adv_role_pending_uid", None)
   _UD(context).pop("adv_ticket_pending_tid", None)
   await _RT(update,"▲ Cancelled.", reply_markup=_zd())
   return
  await _zm2(update, context, text)
  return
 if is_admin(uid) and isinstance(_UD(context).get("subbot_create"), dict):
  if text == "▲ CANCEL":
   _UD(context).pop("subbot_create", None)
   await _RT(update,"▲ Sub-bot create cancelled.", reply_markup=_zd())
   return
  if await _zf5(update, context, text):
   return
 if is_admin(uid) and _UD(context).get("subbot_link_token"):
  if text == "▲ CANCEL":
   _UD(context).pop("subbot_link_token", None)
   await _RT(update,"▲ Link cancelled.", reply_markup=_zd())
   return
  if await _zgv(update, context, text):
   return
 if await _znp(update, context, text):
  return
 if _UD(context).get("withdraw_mode") == "select_method":
  await _zg7(update, context)
  return
 if _UD(context).get("withdraw_mode") == "amount":
  await _zg8(update, context)
  return
 if _UD(context).get("withdraw_mode") == "number":
  await _zg6(update, context)
  return
 if _UD(context).get("add_balance_mode") and is_admin(uid):
  if _UD(context).get("pending_add_user"):
   await _zf6(update, context)
  else:
   await _zhf(update, context)
  return
 if _UD(context).get("remove_balance_mode") and is_admin(uid):
  if _UD(context).get("pending_remove_user"):
   await _ze0(update, context)
  else:
   await _zfi(update, context)
  return
 if _UD(context).get("ref_input") and is_admin(uid):
  await _zm1(update, context)
  return
 if _UD(context).get("editbot_mode") and is_admin(uid):
  await _znv(update, context, text)
  return
 if _UD(context).get("addnum_mode") and is_admin(uid):
  await _zld(update, context, text)
  return
 if _UD(context).get("otp_rate_mode") and is_admin(uid):
  await _zh4(update, context)
  return
 if _UD(context).get("min_withdraw_mode") and is_admin(uid):
  await _zfj(update, context)
  return
 if _UD(context).get("pnl_mode") and is_admin(uid):
  await _zok(update, context)
  return
 if _UD(context).get("svc_rename_mode") and is_admin(uid):
  _rsid = _UD(context).get("svc_rename_mode")
  if text.strip().upper() in ("CANCEL", "▲ CANCEL"):
   _UD(context)["svc_rename_mode"] = None
   await _RT(update,"▲ বাতিল করা হয়েছে।", reply_markup=_zd())
   return
  _UD(context)["svc_rename_mode"] = None
  if text.strip() == "-":
   _zhb(_rsid, "")
   _msg = f"• <b>{html.escape(str(_rsid))}</b> আগের নামে ফিরে গেছে।"
  else:
   _zhb(_rsid, text)
   _msg = f"• <b>{html.escape(str(_rsid))}</b> → <b>{html.escape(_zpv(_rsid))}</b>\nনতুন নাম সব ইউজার দেখবে (/start দিয়ে মেনু রিফ্রেশ করলে)।"
  await _RT(update,_msg, parse_mode=_PH, reply_markup=_zd())
  return
 if _UD(context).get("admin_ban_mode") and is_admin(uid):
  await _znw(update, context)
  return
 if _UD(context).get("admin_unban_mode") and is_admin(uid):
  await _zl3(update, context)
  return
 if _UD(context).get("mode") == "msvc_add_name" and is_admin(uid):
  name = text.strip()[:40]
  _UD(context)["mode"] = None
  if not name:
   await _RT(update, "নাম খালি রাখা যাবে না।", parse_mode=_PH)
   return
  svcs = _msvc_load()
  if any(str(x["sid"]).strip().lower() == name.lower() for x in svcs):
   await _RT(update, f"▲ <b>{html.escape(name)}</b> নামে সার্ভিস আগেই আছে। অন্য নাম দিন।", parse_mode=_PH)
   _UD(context)["mode"] = "msvc_add_name"
   return
  svcs.append({"sid": name, "ranges": [], "enabled": True})
  _msvc_commit(svcs)
  _ni = len(svcs) - 1
  await _RT(update, _msvc_cty_text(svcs[_ni], 0),
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_msvc_cty_kb(_ni, svcs[_ni], 0)))
  return
 if _UD(context).get("mode") == "msvc_rate" and is_admin(uid):
  ctx = _UD(context).get("msvc_rate_ctx")
  _UD(context)["mode"] = None
  m = re.match(r"\s*(\d+(?:[.,]\d+)?)\s*(?:[|,]\s*(.+))?$", text.strip(), re.S)
  svcs = _zmanual_services()
  if not (m and ctx and 0 <= ctx[0] < len(svcs)):
   await _RT(update, "▲ ভুল ফরম্যাট। উদাহরণ: <code>1.2</code> বা <code>1.2 | Benin Premium</code>", parse_mode=_PH)
   return
  idx, page, cc = ctx
  rate = float(m.group(1).replace(",", "."))
  nm = (m.group(2) or "").strip()
  _zsr_set(svcs[idx]["sid"], cc, rate=rate, name=("" if nm == "-" else nm) if m.group(2) else None)
  _t, _r = _msvc_rate_screen(idx, page)
  await _RT(update, _t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_r))
  return
 if _UD(context).get("mode") == "msvc_rename" and is_admin(uid):
  idx = _UD(context).get("msvc_idx", -1)
  _UD(context)["mode"] = None
  name = text.strip()[:40]
  svcs = _msvc_load()
  if name and 0 <= idx < len(svcs):
   if any(i != idx and str(x["sid"]).strip().lower() == name.lower() for i, x in enumerate(svcs)):
    await _RT(update, f"▲ <b>{html.escape(name)}</b> নামে সার্ভিস আগেই আছে।", parse_mode=_PH)
    return
   _zsr_move(svcs[idx]["sid"], name)
   svcs[idx]["sid"] = name
   _msvc_commit(svcs)
   await _RT(update, _msvc_cty_text(svcs[idx], 0), parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_msvc_cty_kb(idx, svcs[idx], 0)))
  else:
   await _RT(update, "নাম খালি রাখা যাবে না।", parse_mode=_PH)
  return
 if _UD(context).get("mode") == "msvc_add_ranges" and is_admin(uid):
  idx = _UD(context).get("msvc_idx", -1)
  _UD(context)["mode"] = None
  codes = _msvc_parse_codes(text)
  svcs = _msvc_load()
  if codes and 0 <= idx < len(svcs):
   cur = [str(r).upper() for r in (svcs[idx].get("ranges") or [])]
   for c in codes:
    if c not in cur:
     cur.append(c)
   svcs[idx]["ranges"] = cur
   _msvc_commit(svcs)
   await _RT(update, _msvc_cty_text(svcs[idx], 0), parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(_msvc_cty_kb(idx, svcs[idx], 0)))
  else:
   await _RT(update, "কোনো কোড পাওয়া যায়নি। উদাহরণ: <code>234 255 88017</code>", parse_mode=_PH)
  return
 if _UD(context).get("mode") == "msvc_set_ranges" and is_admin(uid):
  idx = _UD(context).get("msvc_idx", -1)
  _UD(context)["mode"] = None
  parts = re.split(r"[\s,;|]+", text.strip())
  ranges = []
  for p in parts:
   digits = re.sub(r"\D", "", p)
   if digits:
    ranges.append(digits + "XXX" if not p.upper().endswith("X") else p.upper())
  svcs = _zmanual_services()
  if 0 <= idx < len(svcs) and ranges:
   svcs[idx]["ranges"] = ranges
   _zsave_manual_services(svcs)
   _zcx["services"] = _zv4_services()
   await _RT(update,
f"✓ <b>{html.escape(svcs[idx]['sid'])}</b> → {len(ranges)} countries\n"
f"<code>{html.escape(', '.join(ranges[:20]))}</code>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✆ Services", callback_data="ss_tab_svc", style="success")]]))
  else:
   await _RT(update, "কোনো কান্ট্রি কোড পাওয়া যায়নি। উদাহরণ: <code>880 91 92</code>", parse_mode=_PH)
  return
 if _UD(context).get("mode") == "custom_range":
  _UD(context)["mode"] = None
  range_text = text.strip().upper()
  if not re.search(r'\d', range_text):
   await _RT(update,
"▲ <b>INVALID RANGE!</b>\n\n"
"<blockquote>Correct example: <code>234XXX</code></blockquote>",
parse_mode=_PH,
reply_markup=_ze(uid)
)
   return
  await _zdv.put({
'type': 'process_numbers',
'update': update,
'context': context,
'range_text': range_text,
'count': 1
})
  return
 if not is_admin(uid) and _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 if text == "▲ CANCEL":
  _UD(context).clear()
  await _RT(update,"▲ CANCELLED", reply_markup=_ze(uid))
  return
 if _zaa(text, "btn_profile") and _zp("btn_profile"):
  user_data = _zbr(uid)
  stats = _zc5(uid)
  user = update.effective_user
  full_name = html.escape(user.full_name)
  username = html.escape(user.username or tr(uid, "no_username"))
  profile_text = (
f"{tr(uid, 'profile_title')}\n\n"
f"<blockquote>®️️ {tr(uid, 'profile_name')}: <b>{full_name}</b></blockquote>\n"
f"<blockquote>🆔 {tr(uid, 'profile_username')}: @{username}</blockquote>\n"
f"<blockquote>• {tr(uid, 'profile_id')}: <code>{uid}</code></blockquote>\n\n"
f"<blockquote>• {tr(uid, 'profile_balance')}: <b>{_zh(user_data.get('balance', 0))} BDT</b></blockquote>\n\n"
f"• <b>{tr(uid, 'profile_today')}</b>\n"
f"<blockquote>✎ {tr(uid, 'profile_numbers')}: {stats['today_numbers']}\n• {tr(uid, 'profile_otps')}: {stats['today_otps']}</blockquote>\n\n"
f"▲ <b>{tr(uid, 'profile_7d')}</b>\n"
f"<blockquote>✎ {tr(uid, 'profile_numbers')}: {stats['last7d_numbers']}\n• {tr(uid, 'profile_otps')}: {stats['last7d_otps']}</blockquote>\n\n"
f"⛩️️ <b>{tr(uid, 'profile_all')}</b>\n"
f"<blockquote>✎ {tr(uid, 'profile_numbers')}: {stats['total_numbers']}\n• {tr(uid, 'profile_otps')}: {stats['total_otps']}</blockquote>"
)
  await _RT(update,
profile_text, parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton(tr(uid, "btn_language"), callback_data="lang_menu", style="primary")
]])
)
  return
 if _zaa(text, "btn_balance"):
  balance = _zbr(uid)['balance']
  await _RT(update,
f"{tr(uid, 'balance_title')}\n\n"
f"<blockquote>• {tr(uid, 'balance_total')}: <b>{_zh(balance)} BDT</b></blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton(tr(uid, "btn_withdraw"), callback_data="withdraw_start", style="primary")
]])
)
  return
 if _zaa(text, "btn_withdraw"):
  balance = _zbr(uid)['balance']
  min_withdraw = _zb6()
  if balance < min_withdraw:
   await _RT(update,
f"<blockquote>৳ BALANCE: {_zh(balance)} BDT\n৳ MIN WITHDRAW: {min_withdraw:.0f} BDT</blockquote>",
parse_mode=_PH,
reply_markup=_ze(uid)
)
   return
  _UD(context)["withdraw_mode"] = "select_method"
  await _RT(update,"৳ SELECT YOUR PAYMENT METHOD!", reply_markup=_zbu())
  return
 if _zaa(text, "btn_refer") and _zp("btn_refer"):
  await _zl2(update, context)
  return
 if _zaa(text, "btn_search_otp") and _zp("btn_search_otp"):
  _UD(context)["mode"] = "search_otp"
  await _RT(update,tr(uid, "search_otp_prompt"), parse_mode="Markdown",
reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("← Cancel", callback_data="pe_cancel", style="danger")]]))
  return
 if _UD(context).get("mode") == "search_otp":
  _UD(context)["mode"] = None
  await _zdv.put({'type': 'search_otp', 'update': update, 'context': context, 'target_num': _zn(text)})
  return
 if _zaa(text, "btn_2fa") and _zp("btn_2fa"):
  await _zqs(update, context)
  return
 if _zaa(text, "btn_get_number"):
  await _zgb(update, context)
  return
 if _UD(context).get("mode") == "get_2fa":
  await _zoj(update, context)
  return
 if _zaa(text, "btn_leaderboard") and _zp("btn_leaderboard"):
  await _zfl(update, context)
  return
 if _zaa(text, "btn_traffic") and _zp("btn_traffic"):
  await _zoa(update, context)
  return
 if _zaa(text, "btn_support") and _zp("btn_support"):
  support_text = tr(uid, "support_text")
  keyboard = InlineKeyboardMarkup(_rows(
[_zb2(tr(uid, "btn_support_inline"), SUPPORT_LINK, style="primary")],
[_zb2(tr(uid, "btn_active_range"), _zn6, style="success")]
))
  await _RT(update,support_text, reply_markup=keyboard, parse_mode="Markdown")
  return
 if _zaa(text, "btn_admin_panel") and is_admin(uid):
  _UD(context)["admin_mode"] = "main"
  await _zi9(update, uid, restore_main=False)
  return
 if text == "▲ BACK TO MAIN" and _UD(context).get("admin_mode"):
  _UD(context)["admin_mode"] = None
  await _RT(update,"▲ Back to main menu.", reply_markup=_ze(uid))
  return
 if text == "▲ BACK TO ADMIN":
  _UD(context)["user_management_mode"] = None
  _UD(context)["system_config_mode"] = None
  _UD(context)["admin_mode"] = "main"
  await _zi9(update, uid)
  return
 if text == "• USER MANAGEMENT" and _UD(context).get("admin_mode") == "main" and is_admin(uid):
  _UD(context)["user_management_mode"] = "main"
  await _RT(update,"• User Management:", reply_markup=_z3())
  return
 if text == "• PAYMENT SETUP" and _UD(context).get("admin_mode") == "main" and is_admin(uid):
  await _zfd(update, context)
  return
 if text == "• TODAY ALL STATUS" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  t_n, t_o, s_n, s_o, tot_n, tot_o = _zdy()
  msg = (
f"• <b>SYSTEM STATUS</b>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
f"• <b>TODAY</b>\n✎ NUMBERS: {t_n}\n• OTPS: {t_o}\n\n"
f"▲ <b>LAST 7 DAYS</b>\n✎ NUMBERS: {s_n}\n• OTPS: {s_o}\n\n"
f"⛩️️ <b>ALL TIME</b>\n✎ NUMBERS: {tot_n}\n• OTPS: {tot_o}"
)
  await _RT(update,msg, parse_mode=_PH)
  return
 if text == "• USER STATUS CHECK" and is_admin(uid):
  _UD(context)["mode"] = "input_user_id"
  await _RT(update,"✎ ENTER TELEGRAM ID:", reply_markup=_zb())
  return
 if _UD(context).get("mode") == "input_user_id" and is_admin(uid):
  target_uid = text.strip()
  if not target_uid.isdigit():
   await _RT(update,"▲ INVALID ID!")
   return
  _UD(context)["mode"] = None
  stats = _zc5(target_uid)
  msg = (
f"• <b>USER STATUS</b> — <code>{target_uid}</code>\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
f"• TODAY: ✎ {stats['today_numbers']} | • {stats['today_otps']}\n"
f"▲ 7 DAYS: ✎ {stats['last7d_numbers']} | • {stats['last7d_otps']}\n"
f"⛩️️ ALL TIME: ✎ {stats['total_numbers']} | • {stats['total_otps']}"
)
  await _RT(update,
msg, parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("• CHECK ALL DATA", callback_data=f"full_logs_{target_uid}", style="primary")
]])
)
  return
 if text == "🆔 ALL USER ID" and _UD(context).get("user_management_mode") == "main" and is_admin(uid):
  users = _zl6()
  if users:
   content = "\n".join(f"{i}. {u}" for i, u in enumerate(users, 1))
   f = io.BytesIO(content.encode()); f.name = f"ALL_USERS_{len(users)}.txt"
   await update.message.reply_document(document=f, caption=f"• Total Users: {len(users)}", reply_markup=_z3())
  else:
   await _RT(update,"No users found.", reply_markup=_z3())
  return
 if text == "• ALL USER BALANCE" and _UD(context).get("user_management_mode") == "main" and is_admin(uid):
  user_db = _zc(_zk)
  if user_db:
   total_bal = sum(v.get("balance", 0) for v in user_db.values())
   lines = [f"{i}. {uid_}: {v.get('balance', 0):.2f} BDT" for i, (uid_, v) in enumerate(user_db.items(), 1)]
   content = f"• TOTAL BALANCE: {total_bal:.2f} BDT\n\n" + "\n".join(lines)
   f = io.BytesIO(content.encode()); f.name = f"BALANCES_{total_bal:.0f}.txt"
   await update.message.reply_document(document=f, caption=f"• Total Balance: {total_bal:.2f} BDT", reply_markup=_z3())
  else:
   await _RT(update,"No data.", reply_markup=_z3())
  return
 if text == "• BAN USER LIST" and is_admin(uid):
  await _ziz(update, context)
  return
 if text == "▲ BAN USER" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zkn(update, context)
  return
 if text == "• UNBAN USER" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zi2(update, context)
  return
 if text == "• ADD BALANCE" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zh8(update, context)
  return
 if text == "▲ REMOVE BALANCE" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zf8(update, context)
  return
 if text == "• OTP RATE" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zkl(update, context)
  return
 if text == "⛩️️ MANAGE SERVICES" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zgt(update, context)
  return
 if text == "• MANAGE BUTTONS" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zha(update, context)
  return
 if text == "• REFER CONTROL" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zds(update, context)
  return
 if text == "✎ NUMBER MANAGE" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zh1(update, context)
  return
 if text == "✎ EDIT BOT" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zkm(update, context)
  return
 if text == "• ADD NUMBERS" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zh7(update, context)
  return
 if text == "⛩️ SUB-BOT HOSTING" and _UD(context).get("system_config_mode") == "main" and is_admin(uid):
  await _zg9(update, context)
  return
 if text == "▲ BROADCAST" and is_admin(uid):
  _UD(context)["broadcast_mode"] = True
  await _RT(update,
"▲ <b>ADMIN BROADCAST SYSTEM (PRO)</b>\n\n"
"✎ Whatever you send now (Text, Photo, Video, Document, Voice, Audio, Animation, Sticker) will go out to all users with a professional header.\n\n"
"• If it contains a range (e.g. 237XXX), it will automatically become click-to-copy.",
parse_mode=_PH,
reply_markup=_zb()
)
  return
 if await _zkz(update, context, uid):
  return
 await _ziq(update, uid)
async def _zm5(update, context):
 uid = update.effective_user.id
 if not is_admin(uid):
  return
 cmd = (update.message.text or "").split()[0].lstrip("/").split("@")[0].lower()
 if cmd == "cc_off":
  _ze9(True)
 elif cmd == "cc_on":
  _ze9(False)
 state = "• সরানো (HIDDEN)" if _za6() else "• দেখানো (SHOWN)"
 await _RT(update,
f"• <b>COUNTRY CODE</b>: {state}\n\n"
"<blockquote>/cc_off — সবার জন্য স্থায়ীভাবে কান্ট্রি কোড সরান\n"
"/cc_on — আবার ফিরিয়ে আনুন\n"
"/cc_status — বর্তমান অবস্থা</blockquote>", parse_mode=_PH)
async def _zl7(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 await _zgb(update, context)
async def _zmy(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 _UD(context)["mode"] = "search_otp"
 await _RT(update,"✎ **ENTER THE NUMBER TO SEARCH OTP:**", parse_mode="Markdown")
async def _zos(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 balance = _zbr(uid)['balance']
 await _RT(update,f"• BALANCE: `{_zh(balance)} BDT`", parse_mode="Markdown", reply_markup=_ze(uid))
async def _zoi(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 user_data = _zbr(uid)
 stats = _zc5(uid)
 user = update.effective_user
 username = user.username or tr(uid, "no_username")
 profile_text = (
f"{tr(uid, 'profile_title')}\n━━━━━━━━━━━━━━━━━━━━━━\n\n"
f"®️️ {tr(uid, 'profile_name')}: `{user.full_name}`\n"
f"🆔 {tr(uid, 'profile_username')}: @{username}\n"
f"• {tr(uid, 'profile_id')}: `{uid}`\n\n"
f"• {tr(uid, 'profile_balance')}: {_zh(user_data.get('balance', 0))} BDT\n\n"
f"• {tr(uid, 'profile_today')}: ✎ {stats['today_numbers']} | • {stats['today_otps']}\n"
f"▲ {tr(uid, 'profile_7d')}: ✎ {stats['last7d_numbers']} | • {stats['last7d_otps']}\n"
f"⛩️️ {tr(uid, 'profile_all')}: ✎ {stats['total_numbers']} | • {stats['total_otps']}"
)
 await _RT(update,
profile_text, parse_mode="Markdown",
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton(tr(uid, "btn_language"), callback_data="lang_menu", style="primary")
]])
)
async def _zlb(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 await _zl2(update, context)
async def _zgw(update, context):
 uid = update.effective_user.id
 if _zj(uid):
  await _RT(update,tr(uid, "banned"), reply_markup=_ze(uid))
  return
 await _zfl(update, context)
_FJ_OK = {}
_zpz = {}
async def _zlr(bot, uid, strict=True):
 missing = []
 for c in FORCE_JOIN_CHATS:
  try:
   m = await bot.get_chat_member(c["chat"], uid)
   st = str(getattr(m, "status", ""))
   joined = st in ("member", "administrator", "creator", "owner") or (st == "restricted" and getattr(m, "is_member", True))
   if not joined:
    missing.append(c)
  except Exception as e:
   print(f"[force_join] cannot check {c['chat']}: {e}")
   if "timed out" in str(e).lower():
    continue
   if strict:
    missing.append(c)
   if time.time() - _zpz.get(c["chat"], 0) > 900:
    _zpz[c["chat"]] = time.time()
    for aid in ADMINS:
     try:
      await bot.send_message(aid, f"▲ FORCE JOIN ERROR\n\n{c['chat']} চেক করা যাচ্ছে না: {str(e)[:150]}\n\nবটকে ওই চ্যানেল/গ্রুপের অ্যাডমিন করুন।")
     except Exception:
      pass
 return missing
def _zne(missing):
 rows = [[InlineKeyboardButton(c["label"], url=c["url"], style="primary")] for c in missing]
 rows.append([InlineKeyboardButton("• ভেরিফাই", callback_data="fj_check", style="success")])
 return InlineKeyboardMarkup(rows)
async def _zdz(update, context):
 if not FORCE_JOIN_ENABLED or not FORCE_JOIN_CHATS:
  return False
 user = update.effective_user
 if not user:
  return False
 if _FJ_OK.get(user.id, 0) > time.time():
  return False
 missing = await _zlr(context.bot, user.id, strict=not is_admin(user.id))
 if not missing:
  _FJ_OK[user.id] = time.time() + 15
  return False
 try:
  await context.bot.send_message(
user.id,
"══════════ « ⛩️️️ অ্যাক্সেস প্রয়োজন » ══════════\n\n"
"বটটি ব্যবহার করতে নিচের সব চ্যানেলে জয়েন করুন:\n\n"
"জয়েন করতে বাটনে চাপ দিন, তারপর Verify চাপুন।",
parse_mode=_PH, reply_markup=_zne(missing))
 except Exception as e:
  print(f"[force_join] prompt error: {e}")
 return True
async def _zgj(uid):
 try:
  uid_s = str(uid)
  async with _zcm:
   data = _zc(_zk)
   if uid_s in data:
    return False
   data[uid_s] = {"user_id": uid_s, "balance": 0.0, "total_numbers": 0, "referral_count": 0, "auto_added": True}
   _zf(data)
  return True
 except Exception as e:
  print(f"[auto_register] error: {e}")
  return False
async def group_capture(update, context):
 try:
  chat = update.effective_chat
  user = update.effective_user
  if not chat or not user or user.is_bot:
   return
  uname = ("@" + (chat.username or "")).lower() if chat.username else ""
  allowed = {str(c.get("chat","")).lower() for c in (FORCE_JOIN_CHATS or [])}
  if uname and uname in allowed:
   pass
  elif chat.id == OTP_GROUP_ID or str(chat.id) in allowed:
   pass
  else:
   return
  if is_admin(user.id):
   return
  await _zgj(user.id)
 except Exception as e:
  print(f"[group_capture] error: {e}")
async def _znz(update, context):
 try:
  cmu = update.chat_member
  if not cmu or not FORCE_JOIN_ENABLED:
   return
  chat = cmu.chat
  uname = ("@" + chat.username).lower() if chat.username else ""
  if not any(str(c["chat"]).lower() == uname or str(c["chat"]) == str(chat.id) for c in FORCE_JOIN_CHATS):
   return
  new = cmu.new_chat_member
  st = str(getattr(new, "status", ""))
  if st in ("member", "administrator", "creator") and not getattr(new.user, "is_bot", False) and not is_admin(new.user.id):
   await _zgj(new.user.id)
   return
  left = st in ("left", "kicked") or (st == "restricted" and not getattr(new, "is_member", True))
  if not left:
   return
  uid = new.user.id
  _FJ_OK.pop(uid, None)
  if not _zhz(uid):
   return
  missing = await _zlr(context.bot, uid, strict=not is_admin(uid))
  if missing:
   await context.bot.send_message(
uid,
"══════════ « ⛩️️️ অ্যাক্সেস প্রয়োজন » ══════════\n\n"
"আপনি চ্যানেল/গ্রুপ থেকে বের হয়ে গেছেন। বটটি ব্যবহার করতে আবার জয়েন করে Verify চাপুন।",
parse_mode=_PH, reply_markup=_zne(missing))
 except Exception as e:
  print(f"[force_join] member update error: {e}")
async def _zst(update, context):
 chat = update.effective_chat
 if not chat or chat.type != "private":
  return
 if update.callback_query:
  if (update.callback_query.data or "") == "fj_check":
   return
 elif update.message:
  if (update.message.text or "").startswith("/start"):
   return
 else:
  return
 if await _zdz(update, context):
  if update.callback_query:
   try:
    await update.callback_query.answer("▲ আগে চ্যানেল ও গ্রুপে জয়েন করুন", show_alert=True)
   except Exception:
    pass
  raise ApplicationHandlerStop
async def start(update, context):
 uid = update.effective_user.id
 uid_str = str(uid)
 async with _zcm:
  existing_data = _zc(_zk)
  is_new_user = uid_str not in existing_data or bool(existing_data[uid_str].get("auto_added"))
  if is_new_user:
   existing_data[uid_str] = {"user_id": uid_str, "balance": 0.0, "total_numbers": 0, "referral_count": 0}
   _zf(existing_data)
 await remember_user_name(update.effective_user)
 args = context.args
 if args:
  param = args[0]
  if _zfm(param):
   print(f"[referral] user={uid} param={param} new_user={is_new_user} referrer_found={param in existing_data}")
  if _znx(param):
   if await _zdz(update, context):
    return
   await _zdv.put({'type': 'auto_number', 'update': update, 'context': context, 'range_text': param})
   return
  elif _zfm(param) and is_new_user:
   try:
    referrer_id = int(param)
    if referrer_id != uid and str(referrer_id) in existing_data:
     current_count = _zdx(referrer_id)
     new_count = current_count + 1
     _zi8(referrer_id, new_count)
     _rd = _zas()
     _rd.setdefault(str(referrer_id), {"referral_count": new_count}).setdefault("referred", []).append(
{"id": str(uid), "time": datetime.now().isoformat()})
     _zdu(_rd)
     bonus = _zbg()
     await _zw(referrer_id, bonus)
     _zfb(referrer_id, bonus)
     async with _zcm:
      _ud = _zc(_zk)
      if uid_str in _ud:
       _ud[uid_str]["referred_by"] = str(referrer_id)
       _zf(_ud)
     _zdi(referrer_id, "REFERRAL_JOINED", {"referred_user": uid})
     try:
      await context.bot.send_message(
referrer_id,
f"• <b>NEW REFERRAL!</b>\n\n<blockquote>• ID: <code>{uid}</code>\n• REWARD: {_zh(bonus)} BDT\n• TOTAL REFERS: {new_count}</blockquote>",
parse_mode=_PH
)
     except:
      pass
   except Exception as e:
    print(f"Referral error: {e}")
 if await _zdz(update, context):
  return
 _UD(context).clear()
 await _ziq(update, uid)
async def _zoq(update, context):
 query = update.callback_query
 try:
  await _zjw(update, context)
 finally:
  try:
   await query.answer()
  except Exception:
   pass
async def _zjw(update, context):
 query = update.callback_query
 uid = query.from_user.id
 data = query.data
 try:
  _zhv.pop((query.message.chat_id, query.message.message_id), None)
 except Exception:
  pass
 if data.startswith("ss_") or data.startswith("msvc_"):
  await _zrb(update, context, data)
  return
 if data.startswith("pnl_"):
  await _zqp(update, context, data)
  return
 if data in ("pe_close", "pe_cancel"):
  if data == "pe_cancel":
   _UD(context)["mode"] = None
  try:
   await query.message.delete()
  except Exception:
   try:
    await query.message.edit_reply_markup(reply_markup=None)
   except Exception:
    pass
  return
 if data == "fj_check":
  _FJ_OK.pop(uid, None)
  missing = await _zlr(context.bot, uid, strict=not is_admin(uid))
  if missing:
   await query.answer("▲ এখনো সব জায়গায় জয়েন করেননি!", show_alert=True)
   try:
    await query.message.edit_reply_markup(reply_markup=_zne(missing))
   except Exception:
    pass
   return
  _FJ_OK[uid] = time.time() + 15
  try:
   await query.message.delete()
  except Exception:
   pass
  await context.bot.send_message(uid, tr(uid, "menu_prompt"), parse_mode="Markdown", reply_markup=_ze(uid))
  return
 if not is_admin(uid) and _zj(uid):
  await query.edit_message_text(tr(uid, "banned"))
  return
 if data == "noop_svc":
  return
 if data.startswith("sell_") and await _zkg(update, context):
  return
 if await _zkf(update, context):
  return
 if await _zlk(update, context):
  return
 if data == "close_admin_menu":
  try:
   await query.message.delete()
  except Exception:
   try:
    await query.message.edit_reply_markup(reply_markup=None)
   except Exception:
    pass
  return
 if data == "subbot_panel" and is_admin(uid):
  await _zg9(update, context)
  return
 if data == "subbot_create" and is_admin(uid):
  _UD(context)["subbot_create"] = {"step": 0, "cfg": {}}
  _UD(context).pop("subbot_upload", None)
  _UD(context).pop("subbot_replace", None)
  _UD(context).pop("subbot_link_token", None)
  await query.message.reply_text(
"• <b>CREATE READY SUB-BOT</b>\n\n"
"কোনো ফাইল আপলোড লাগবে না।\n"
"নিচের ধাপগুলোতে Token, Admin ID, Channel, OTP Group, Support দিন।\n"
"শেষে মেইন বট নিজে থেকে সম্পূর্ণ সঠিক .py বানিয়ে চালাবে।",
parse_mode=_PH,
reply_markup=_zb(),
)
  await _zey(update, context)
  await query.answer()
  return
 if data == "subbot_upload" and is_admin(uid):
  _UD(context)["subbot_upload"] = True
  _UD(context).pop("subbot_create", None)
  _UD(context).pop("subbot_link_token", None)
  await query.message.reply_text(
"➤ <b>UPLOAD SUB-BOT (.py)</b> — advanced\n\n"
"Ready template চাইলে BACK গিয়ে <b>CREATE READY SUB-BOT</b> ব্যবহার করুন।\n"
"নিজের কাস্টম .py পাঠাতে চাইলে এখন ফাইল পাঠান।",
parse_mode=_PH,
reply_markup=_zb()
)
  await query.answer()
  return
 if data == "subbot_link_token" and is_admin(uid):
  _UD(context)["subbot_link_token"] = True
  _UD(context).pop("subbot_create", None)
  _UD(context).pop("subbot_upload", None)
  _UD(context).pop("subbot_replace", None)
  await query.message.reply_text(
"⚿ <b>LINK BOT BY TOKEN</b>\n\n"
"অন্য বটের <b>Bot Token</b> পাঠান (@BotFather থেকে)।\n\n"
"টোকেন দিলে সেই বট এই সিস্টেমের সাথে সরাসরি লিংক হয়ে যাবে এবং\n"
"Central API দিয়ে নাম্বার / OTP ডেটা আদান-প্রদান করতে পারবে।\n\n"
"শুধু টোকেন পাঠান — বাকি সেটিংস অটো সেট হবে।",
parse_mode=_PH,
reply_markup=_zb()
)
  await query.answer()
  return
 if data == "subbot_list" and is_admin(uid):
  await _zip(update, context)
  return
 if data == "subbot_apikeys" and is_admin(uid):
  keys = _zaq()
  if not keys:
   kid = secrets.token_hex(4)
   keys[kid] = {"key": secrets.token_hex(24), "enabled": True, "created": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")}
   _zbe(keys)
  lines = ["• <b>CENTRAL API KEYS</b>\n", f"Endpoint base: <code>http://HOST:{CENTRAL_API_PORT}</code>", f"OTP rate: <b>{_zao}</b>\n"]
  for kid, m in keys.items():
   lines.append(f"• <code>{kid}</code> key=<code>{m.get('key')}</code> {'•' if m.get('enabled', True) else '▲'}")
  lines.append("\nUse header <code>X-API-Key</code> or <code>?key=</code>")
  rows = [
[InlineKeyboardButton("• NEW KEY", callback_data="subbot_newkey", style="success")],
[InlineKeyboardButton("▲ BACK", callback_data="subbot_panel", style="danger")],
]
  await query.edit_message_text("\n".join(lines), parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  return
 if data == "subbot_newkey" and is_admin(uid):
  keys = _zaq()
  kid = secrets.token_hex(4)
  keys[kid] = {"key": secrets.token_hex(24), "enabled": True, "created": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")}
  _zbe(keys)
  lines = ["• <b>CENTRAL API KEYS</b>\n", f"Endpoint base: <code>http://HOST:{CENTRAL_API_PORT}</code>", f"OTP rate: <b>{_zao}</b>\n"]
  for k_id, m in keys.items():
   lines.append(f"• <code>{k_id}</code> key=<code>{m.get('key')}</code> {'•' if m.get('enabled', True) else '▲'}")
  lines.append("\nUse header <code>X-API-Key</code> or <code>?key=</code>")
  rows = [
[InlineKeyboardButton("• NEW KEY", callback_data="subbot_newkey", style="success")],
[InlineKeyboardButton("▲ BACK", callback_data="subbot_panel", style="danger")],
]
  try:
   await query.edit_message_text("\n".join(lines), parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
  await query.answer("New key created", show_alert=True)
  return
 if data.startswith("subbot_act_") and is_admin(uid):
  sid = data.replace("subbot_act_", "")
  await _zdg(update, context, sid)
  return
 if data.startswith("subbot_start_") and is_admin(uid):
  sid = data.replace("subbot_start_", "")
  ok, msg = _zch(sid)
  await query.answer(msg, show_alert=True)
  await _zdg(update, context, sid)
  return
 if data.startswith("subbot_stop_") and is_admin(uid):
  sid = data.replace("subbot_stop_", "")
  ok, msg = _zh0(sid)
  await query.answer(msg, show_alert=True)
  await _zdg(update, context, sid)
  return
 if data.startswith("subbot_del_") and is_admin(uid):
  sid = data.replace("subbot_del_", "")
  ok, msg = _zp7(sid)
  await query.answer(msg, show_alert=True)
  await _zip(update, context)
  return
 if data.startswith("subbot_view_") and is_admin(uid):
  sid = data.replace("subbot_view_", "")
  bots = _zac()
  meta = bots.get(sid)
  if not meta:
   await query.answer("Not found", show_alert=True)
   return
  path = _zcq(meta.get("filename", ""))
  if not path.is_file():
   await query.answer("File missing on disk", show_alert=True)
   return
  try:
   with open(path, "rb") as f:
    await context.bot.send_document(
chat_id=uid,
document=f,
filename=meta.get("filename") or f"{sid}.py",
caption=f"• <b>{html.escape(meta.get('name') or sid)}</b>\n<code>{sid}</code>",
parse_mode=_PH,
)
   await query.answer("Code sent")
  except Exception as e:
   await query.answer(f"Failed: {str(e)[:80]}", show_alert=True)
  return
 if data.startswith("subbot_replace_") and is_admin(uid):
  sid = data.replace("subbot_replace_", "")
  bots = _zac()
  meta = bots.get(sid)
  if not meta:
   await query.answer("Not found", show_alert=True)
   return
  _UD(context)["subbot_replace"] = sid
  _UD(context).pop("subbot_upload", None)
  _UD(context).pop("subbot_create", None)
  _UD(context).pop("subbot_link_token", None)
  await query.message.reply_text(
f"✎ <b>REPLACE CODE</b> — <code>{html.escape(meta.get('name') or sid)}</code>\n\n"
"নতুন .py ফাইল পাঠান। পুরনো সোর্স ওভাররাইট হবে।",
parse_mode=_PH,
reply_markup=_zb(),
)
  await query.answer()
  return
 if data == "svcren_menu" and is_admin(uid):
  services = _UD(context).get("admin_svc_list") or _zi() or []
  _UD(context)["svc_rename_mode"] = None
  try:
   await query.message.edit_text(
"✎ <b>RENAME SERVICE BUTTONS</b>\n\n"
"<blockquote>যে সার্ভিসের নাম বদলাতে চান তাতে ট্যাপ করুন, তারপর নতুন নাম লিখে পাঠান।\n"
"• সবুজ = কাস্টম নাম সেট করা আছে।</blockquote>",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zd5(services)))
  except Exception:
   pass
  await query.answer()
  return
 if data == "svcrenall_reset" and is_admin(uid):
  _zje()
  services = _UD(context).get("admin_svc_list") or _zi() or []
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zd5(services)))
  except Exception:
   pass
  await query.answer("• সব নাম আগের মতো হয়ে গেছে")
  return
 if data.startswith("svcren_") and is_admin(uid):
  try:
   idx = int(data.split("_", 1)[1])
  except ValueError:
   await query.answer("▲ Invalid.", show_alert=True)
   return
  services = _UD(context).get("admin_svc_list") or _zi() or []
  if idx >= len(services):
   await query.answer("▲ Service list changed — please reopen MANAGE SERVICES.", show_alert=True)
   return
  sid = services[idx].get("sid", f"Service {idx+1}")
  _UD(context)["svc_rename_mode"] = sid
  await query.message.reply_text(
f"✎ <b>{html.escape(str(sid))}</b> এর নতুন নাম লিখে পাঠান (সর্বোচ্চ {_zhx} অক্ষর, ইমোজি দিতে পারবেন)।\n\n"
"<blockquote>আগের নামে ফিরতে <code>-</code> পাঠান।</blockquote>",
parse_mode=_PH, reply_markup=_zb())
  await query.answer()
  return
 if data in ("svccnt_menu", "svccnt_back") and is_admin(uid):
  services = _UD(context).get("admin_svc_list") or _zi() or []
  try:
   if data == "svccnt_back":
    await query.message.edit_text(
"⛩️️ <b>MANAGE SERVICES</b>\n\n"
"<blockquote>• = shown to users | ▲ = hidden from users\n"
"Tap a service to enable/disable it in GET NUMBER.\n\n"
"Design: System Settings → Menu Design</blockquote>",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_z5(services)))
   else:
    await query.message.edit_text(
"✎ <b>NUMBERS PER SERVICE</b>\n\n"
"<blockquote>Tap a service, then choose how many numbers a user gets at once (1-6).\n✦ ALL = N sets every service at once.</blockquote>",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zeg(services)))
  except Exception:
   pass
  await query.answer()
  return
 if data.startswith("svccntall_") and is_admin(uid):
  try:
   n = int(data.split("_", 1)[1])
  except ValueError:
   await query.answer("▲ Invalid.", show_alert=True)
   return
  services = _UD(context).get("admin_svc_list") or _zi() or []
  _zi1([sv.get("sid", f"Service {i+1}") for i, sv in enumerate(services)], n)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zeg(services)))
  except Exception:
   pass
  await query.answer(f"• All services: {n} number(s)")
  return
 if data.startswith("svccntnav_") and is_admin(uid):
  services = _UD(context).get("admin_svc_list") or _zi() or []
  if not services:
   await query.answer("▲ No services.", show_alert=True)
   return
  try:
   idx = int(data.split("_", 1)[1]) % len(services)
  except ValueError:
   await query.answer("▲ Invalid.", show_alert=True)
   return
  sid = services[idx].get("sid", f"Service {idx+1}")
  try:
   await query.message.edit_text(
f"✎ <b>{html.escape(sid)}</b>\n\n<blockquote>How many numbers should a user get at once from this service?</blockquote>",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zcd(idx, sid)))
  except Exception:
   pass
  await query.answer()
  return
 if data.startswith("svccntset_") and is_admin(uid):
  try:
   _, i_s, n_s = data.split("_")
   idx, n = int(i_s), int(n_s)
  except ValueError:
   await query.answer("▲ Invalid.", show_alert=True)
   return
  services = _UD(context).get("admin_svc_list") or _zi() or []
  if idx >= len(services):
   await query.answer("▲ Service list changed — please reopen MANAGE SERVICES.", show_alert=True)
   return
  sid = services[idx].get("sid", f"Service {idx+1}")
  _zmx(sid, n)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zcd(idx, sid)))
  except Exception:
   pass
  await query.answer(f"• {sid}: {_za3(sid)} number(s)")
  return
 if data.startswith("svccnt_") and is_admin(uid):
  try:
   idx = int(data.replace("svccnt_", ""))
  except ValueError:
   await query.answer("▲ Invalid.", show_alert=True)
   return
  services = _UD(context).get("admin_svc_list") or _zi() or []
  if idx >= len(services):
   await query.answer("▲ Service list changed — please reopen MANAGE SERVICES.", show_alert=True)
   return
  sid = services[idx].get("sid", f"Service {idx+1}")
  try:
   await query.message.edit_text(
f"✎ <b>{html.escape(sid)}</b>\n\n<blockquote>How many numbers should a user get at once from this service?</blockquote>",
parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zcd(idx, sid)))
  except Exception:
   pass
  await query.answer()
  return
 if data.startswith("svcdesign_") and is_admin(uid):
  try:
   n = int(data.replace("svcdesign_", ""))
  except ValueError:
   n = 0
  if n not in _zbt:
   await query.answer("▲ Unknown design.", show_alert=True)
   return
  _zgc(n)
  services = _UD(context).get("admin_svc_list") or _zi() or []
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_z5(services)))
  except Exception:
   pass
  await query.answer(f"• GET NUMBER design: {_zbt[n]}")
  return
 if data.startswith("togsvc_") and is_admin(uid):
  idx = int(data.replace("togsvc_", ""))
  services = _UD(context).get("admin_svc_list") or _zi()
  if idx >= len(services):
   await query.answer("▲ Service list changed — please reopen MANAGE SERVICES.", show_alert=True)
   return
  sid = services[idx].get("sid", f"Service {idx+1}")
  currently_enabled = _zge(sid)
  _zk9(sid, not currently_enabled)
  rows = _z5(services)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
  await query.answer(f"{'• Enabled' if not currently_enabled else '▲ Disabled'}: {sid}")
  return
 if data in ("btnall_on", "btnall_off") and is_admin(uid):
  _on = data == "btnall_on"
  for _k in _zah:
   _zgd(_k, _on)
  _zgi(_on)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zba()))
  except Exception:
   pass
  await query.answer("• All buttons ON" if _on else "▲ All buttons OFF")
  return
 if data.startswith("togbtn_") and is_admin(uid):
  key = data.replace("togbtn_", "")
  if key not in _zah:
   await query.answer("▲ Unknown button.", show_alert=True)
   return
  current = _zp(key)
  _zgd(key, not current)
  rows = _zba()
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
  await query.answer(f"{'• Enabled' if not current else '▲ Disabled'}: {_zah[key]}")
  return
 if data == "togoldnum" and is_admin(uid):
  now_on = not _zdw()
  _zja(now_on)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zbl()))
  except Exception:
   pass
  await query.answer(f"{'• ON' if now_on else '▲ OFF'}: OLD NUMBER DELETE")
  return
 if data == "refctl_tog" and is_admin(uid):
  now_on = not _zbq()
  _zl("ref_commission", now_on)
  try:
   await query.message.edit_text(_zfp(), parse_mode=_PH, reply_markup=InlineKeyboardMarkup(_zc7()))
  except Exception:
   pass
  await query.answer(f"{'• ON' if now_on else '▲ OFF'}: OTP COMMISSION")
  return
 if data in ("refctl_bonus", "refctl_comm") and is_admin(uid):
  key = data.replace("refctl_", "")
  _UD(context)["ref_input"] = key
  setting, label = _zpy[key]
  cur = {"bonus": _zbg(), "comm": _zcg()}[key]
  await context.bot.send_message(
uid, f"✎ CURRENT {label}: {cur:.2f} BDT\n\n• SEND THE NEW AMOUNT (e.g. 0.50):",
reply_markup=_zb()
)
  return
 if data == "togtplv2" and is_admin(uid):
  now_on = not _z4()
  _zi0(now_on)
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(_zbl()))
  except Exception:
   pass
  await query.answer(f"{'• ON' if now_on else '▲ OFF'}: NUMBER TEMPLATE V2")
  return
 if data.startswith("togpay_") and is_admin(uid):
  key = data.replace("togpay_", "")
  if key not in _zm:
   await query.answer("▲ Unknown payment method.", show_alert=True)
   return
  current = _zam(key)
  _zf4(key, not current)
  rows = _zar()
  try:
   await query.message.edit_reply_markup(reply_markup=InlineKeyboardMarkup(rows))
  except Exception:
   pass
  await query.answer(f"{'• Enabled' if not current else '▲ Disabled'}: {_zm[key]}")
  return
 if data == "minwd_menu" and is_admin(uid):
  rows = _ze6()
  try:
   await query.message.edit_text(
"• <b>MINIMUM WITHDRAW LIMITS</b>\n\n"
"<blockquote>Tap a payment method, then send the new minimum amount for that method only.</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(rows)
)
  except Exception:
   pass
  return
 if data == "minwd_back" and is_admin(uid):
  rows = _zar()
  try:
   await query.message.edit_text(
"• <b>PAYMENT SETUP</b>\n\n"
"<blockquote>• = shown to users | ▲ = hidden from withdraw list\n"
"Tap a payment method to turn it on/off, or tap MINIMUM WITHDRAW LIMITS to set each method's own minimum.</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup(rows)
)
  except Exception:
   pass
  return
 if data.startswith("selminwd_") and is_admin(uid):
  key = data.replace("selminwd_", "")
  if key not in _zm:
   await query.answer("▲ Unknown payment method.", show_alert=True)
   return
  await _zhl(update, context, key)
  return
 if data == "lang_menu":
  await query.message.reply_text(
tr(uid, "lang_select_prompt"),
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton(tr(uid, "btn_lang_en"), callback_data="set_lang_en", style="primary"),
InlineKeyboardButton(tr(uid, "btn_lang_bn"), callback_data="set_lang_bn", style="success"),
]])
)
  return
 if data in ("set_lang_en", "set_lang_bn"):
  new_lang = "en" if data == "set_lang_en" else "bn"
  await _zp1(uid, new_lang)
  await query.message.reply_text(tr(uid, "lang_changed"), parse_mode=_PH)
  await context.bot.send_message(uid, tr(uid, "menu_prompt"), parse_mode="Markdown", reply_markup=_ze(uid))
  return
 if data == "change_country":
  _ranges = _UD(context).get("la_ranges")
  _idx = _UD(context).get("la_svc_idx")
  _sid = _UD(context).get("la_sid", "")
  if _ranges and _idx is not None and _sid:
   await query.message.edit_text(
_zrank_text(_sid),
parse_mode=_PH,
reply_markup=_zan(_ranges, _idx, _sid)
)
   _zfc(query, context, _ranges, _idx, _sid)
   return
  data = "back_services"
 if data.startswith("svc_"):
  idx = int(data.replace("svc_", ""))
  services = _UD(context).get("la_services", [])
  if not services:
   services = _zi()
   _UD(context)["la_services"] = services
  if idx >= len(services):
   await query.answer("Service not found. Please try again.", show_alert=True)
   return
  svc = services[idx]
  sid = svc.get("sid", "Service")
  ranges = svc.get("ranges", [])
  if not _zge(sid):
   await query.answer("This service is currently disabled.", show_alert=True)
   return
  if not ranges:
   await query.answer("No ranges available for this service right now.", show_alert=True)
   return
  _UD(context)["la_svc_idx"] = idx
  _UD(context)["la_sid"] = sid
  _UD(context)["la_ranges"] = ranges
  keyboard = _zan(ranges, idx, sid)
  await query.message.edit_text(
_zrank_text(sid),
parse_mode=_PH,
reply_markup=keyboard
)
  _zfc(query, context, ranges, idx, sid)
  return
 if data.startswith("rng_"):
  idx = int(data.replace("rng_", ""))
  ranges = _UD(context).get("la_ranges", [])
  if idx >= len(ranges):
   await query.answer("Range not found. Please try again.", show_alert=True)
   return
  range_text = ranges[idx]
  sid = _UD(context).get("la_sid", "")
  asyncio.create_task(_zkj(query, context, range_text, sid))
  return
 if data == "custom_range":
  _UD(context)["mode"] = "custom_range"
  await query.message.edit_text(
"✎ <b>কাস্টম রেঞ্জ</b>\n\n"
"<blockquote>⛩️️ Type your custom range.\n"
"Example: <code>234XXX</code> or <code>225XXX</code></blockquote>\n\n"
"<blockquote>⌨️ Type the range below and Send it:</blockquote>",
parse_mode=_PH,
reply_markup=InlineKeyboardMarkup([[
InlineKeyboardButton("← BACK", callback_data="back_services", style="danger")
]])
)
  return
 if data == "back_services":
  services = _zi() or _UD(context).get("la_services", [])
  disabled = _zbh()
  services = [s for s in services if s.get("sid") not in disabled]
  if not services:
   await query.message.edit_text("▲ Could not load services. Please try again later.")
   return
  _UD(context)["la_services"] = services
  keyboard = _zby(services)
  await query.message.edit_text(
_ze4(),
parse_mode=_PH,
reply_markup=keyboard
)
  return
 if data == "same_range":
  r_text = _zhi.get(uid)
  _ls = _zci.get(uid) or {}
  if r_text and _ls.get("range") == r_text and _ls.get("sid") and _za3(_ls["sid"]) > 1:
   await _zd6(query, context, r_text, _ls["sid"], _za3(_ls["sid"]))
  elif r_text:
   await process_numbers(update, context, r_text, 1, target_msg=query.message)
  else:
   try:
    await query.message.edit_text("▲ আগের রেঞ্জ পাওয়া যায়নি। আবার GET NUMBER চাপুন।")
   except Exception:
    pass
  return
 if data.startswith(("rmcc_", "addcc_")):
  strip = data.startswith("rmcc_")
  num = re.sub(r"\D", "", data.split("_", 1)[1])
  if _za6():
   await query.answer("• অ্যাডমিন কান্ট্রি কোড স্থায়ীভাবে সরিয়ে রেখেছে", show_alert=True)
   return
  _zmw(uid, strip)
  flag, _cn = _zo(num)
  sid = ""
  try:
   for _row in (query.message.reply_markup.inline_keyboard if query.message.reply_markup else []):
    for _b in _row:
     if _b.callback_data == "noop_svc":
      sid = _b.text.split(" ", 1)[1] if " " in _b.text else ""
  except Exception:
   pass
  try:
   await query.message.edit_reply_markup(reply_markup=_zbj(num, True, flag, sid, stripped=strip))
   await query.answer("▲ কান্ট্রি কোড সরানো হয়েছে — পরের নাম্বারগুলোতেও থাকবে" if strip else "↩️ কান্ট্রি কোড ফিরিয়ে দেওয়া হয়েছে")
  except Exception as e:
   print(f"country code toggle error: {e}")
  return
 if data.startswith("chk_"):
  num = re.sub(r"\D", "", data[4:])
  if not is_admin(uid):
   rec = _zcv().get(num)
   if not rec or str(rec.get("user_id")) != str(uid):
    await query.answer("▲ এই নাম্বারটি আপনার নেওয়া নয়।", show_alert=True)
    return
  found = []
  try:
   entry = active_numbers.get(num) or {}
   rid = entry.get("request_id")
   if rid is not None:
    panels = _zd1()
    for p in panels:
     try:
      obj = await _zeh(p, "otp_poll", {"request_id": rid})
      if isinstance(obj, dict) and (obj.get("status") == "success" or obj.get("otp")):
       found.append({
"number": num,
"otp": obj.get("otp"),
"message": obj.get("otp") or obj.get("message") or obj.get("sms"),
"otp_id": str(rid),
"status": obj.get("status"),
})
       break
     except Exception as e:
      print(f"[v4 otp_poll] {e}")
  except Exception as e:
   print(f"[v4 chk] {e}")
  if not found:
   try:
    all_otps = await _zeq() or []
    found = [o for o in all_otps if _zn(o.get("number", "")) == num]
   except Exception as e:
    print(f"[otp check] {e}")
    await query.answer("▲ সার্ভার এখন ব্যস্ত। একটু পরে আবার চেষ্টা করুন।", show_alert=True)
    return
  if not found:
   await query.answer("◷ এখনো OTP আসেনি। একটু পরে আবার চাপুন।", show_alert=True)
   return
  await query.answer("• OTP পাওয়া গেছে!")
  for o in found:
   full_sms = o.get("message") or o.get("otp") or o.get("sms") or "No Content Found"
   otp_code = _zlj(full_sms) if not o.get("otp") else str(o.get("otp"))
   otp_id = str(o.get("otp_id", ""))
   sms_key = otp_id if otp_id else f"{num}_{full_sms}"
   credited = await _zej(sms_key, str(uid), otp_code, number=num)
   if credited:
    try:
     await _zbn(context.bot, uid, num, otp_code)
    except Exception as e:
     print(f"[adv on_otp] error: {e}")
   pay = f"• ADD BALANCE FOR {_zj7(uid, num):.2f} BDT" if credited else "▲ ALREADY PAID"
   card_text, card_markup = _zg0(uid, num, otp_code, _ze3(o, full_sms, None, uid), credited)
   await context.bot.send_message(uid, card_text, parse_mode=_PH, reply_markup=card_markup)
  return
 if data == "withdraw_start":
  balance = _zbr(uid)['balance']
  min_withdraw = _zb6()
  if balance < min_withdraw:
   await query.message.reply_text(
f"<blockquote>• BALANCE: {_zh(balance)} BDT\n• MIN WITHDRAW: {min_withdraw:.0f} BDT</blockquote>",
parse_mode=_PH
)
   return
  _UD(context)["withdraw_mode"] = "select_method"
  await query.message.reply_text("• SELECT YOUR PAYMENT METHOD!", reply_markup=_zbu())
  return
 if data == "withdraw_confirm":
  await _zhe(update, context)
  return
 if data == "withdraw_cancel":
  await _zh3(update, context)
  return
 if data.startswith("admin_approve_"):
  await _zi3(update, context, data.replace("admin_approve_", ""))
  return
 if data.startswith("admin_reject_"):
  await _zjm(update, context, data.replace("admin_reject_", ""))
  return
 if data.startswith("copy_id_"):
  await query.answer(f"• Copied ID: {data.replace('copy_id_', '')}", show_alert=True)
  return
 if data.startswith("copy_text_"):
  await query.answer(f"• Copied: {data.replace('copy_text_', '')}", show_alert=True)
  return
 if data.startswith("my_ref_"):
  target_uid = data.replace("my_ref_", "")
  my_referrals = _zas().get(str(target_uid), {}).get("referred", [])
  content = f"• REFERRAL REPORT — {target_uid}\n━━━━━━━━━━━━\nTOTAL: {_zdx(target_uid)}\n\n"
  for i, r_ in enumerate(my_referrals, 1):
   try:
    dt_obj = datetime.fromisoformat(r_['time'])
    content += f"{i}. ID: {r_['id']} | {dt_obj.strftime('%d/%m/%Y %I:%M %p')}\n"
   except Exception:
    continue
  f = io.BytesIO(content.encode())
  f.name = f"REF_{target_uid}.txt"
  await context.bot.send_document(chat_id=uid, document=f, caption="• **REFERRAL DATA**", parse_mode="Markdown")
  return
 if data.startswith("full_logs_"):
  target_uid = data.replace("full_logs_", "")
  stats = _zc5(target_uid)
  user_db = _zc(_zk)
  user_info = user_db.get(str(target_uid), {})
  range_db = _zcv()
  user_nums = [info for info in range_db.values() if str(info.get("user_id")) == str(target_uid)]
  content = (
f"• USER DATA REPORT — {target_uid}\n"
f"• BALANCE: {float(user_info.get('balance', 0)):.2f} BDT\n"
f"━━━━━━━━━━━━━━━━━━\n"
f"TODAY NUMBERS: {stats['today_numbers']}\n"
f"TODAY OTPS: {stats['today_otps']}\n"
f"7D NUMBERS: {stats['last7d_numbers']}\n"
f"7D OTPS: {stats['last7d_otps']}\n"
f"TOTAL NUMBERS: {stats['total_numbers']}\n"
f"TOTAL OTPS: {stats['total_otps']}\n"
f"━━━━━━━━━━━━━━━━━━\n\nASSIGNED NUMBERS ({len(user_nums)}):\n"
)
  for i, info in enumerate(user_nums[-100:], 1):
   content += f"{i}. {info.get('number', 'N/A')} | {info.get('range', 'N/A')} | {info.get('country', '')}\n"
  f = io.BytesIO(content.encode())
  f.name = f"USER_{target_uid}.txt"
  await context.bot.send_document(
chat_id=uid, document=f,
caption=f"• <b>DATA FOR USER: <code>{target_uid}</code></b>",
parse_mode=_PH
)
  return
import subprocess
_PROCS = {}
_WL = threading.Lock()
def _zcw(name: str) -> str:
 name = re.sub(r"[^a-zA-Z0-9_\-\.]", "_", (name or "mod").strip())[:64]
 if not name.endswith(".py"):
  name += ".py"
 return name
def _zcq(filename: str) -> Path:
 return SUBBOTS_DIR / _zcw(filename)
def _zk1(sid: str) -> bool:
 with _WL:
  p = _PROCS.get(sid)
 if not p:
  return False
 return p.poll() is None
def _zch(sid: str, keep_alive: bool = True) -> tuple[bool, str]:
 bots = _zac()
 meta = bots.get(sid)
 if not meta:
  return False, "Sub-bot not found"
 path = _zcq(meta["filename"])
 if not path.is_file():
  return False, "File missing on disk"
 _zh0(sid, intentional=False)
 try:
  log_path = SUBBOTS_DIR / f"{sid}.log"
  logf = open(log_path, "a", buffering=1, encoding="utf-8", errors="replace")
  try:
   p = subprocess.Popen(
[sys.executable, "-u", str(path)],
cwd=str(SUBBOTS_DIR),
stdout=logf,
stderr=subprocess.STDOUT,
stdin=subprocess.DEVNULL,
start_new_session=True,
)
  finally:
   try:
    logf.close()
   except Exception:
    pass
  with _WL:
   _PROCS[sid] = p
  meta["pid"] = p.pid
  meta["status"] = "running"
  meta["keep_alive"] = bool(keep_alive)
  meta["last_start"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
  bots[sid] = meta
  _zb0(bots)
  return True, "OK"
 except Exception as e:
  return False, str(e)
def _zh0(sid: str, intentional: bool = True) -> tuple[bool, str]:
 bots = _zac()
 meta = bots.get(sid) or {}
 with _WL:
  p = _PROCS.pop(sid, None)
 if p is not None:
  try:
   if p.poll() is None:
    try:
     os.killpg(p.pid, 15)
    except Exception:
     p.terminate()
    try:
     p.wait(timeout=5)
    except Exception:
     try:
      os.killpg(p.pid, 9)
     except Exception:
      try:
       p.kill()
      except Exception:
       pass
  except Exception as e:
   print(f"[subbot] stop error {sid}: {e}")
 if meta:
  meta["status"] = "stopped"
  meta["pid"] = None
  if intentional:
   meta["keep_alive"] = False
  bots[sid] = meta
  _zb0(bots)
 return True, "OK"
def _zp7(sid: str) -> tuple[bool, str]:
 _zh0(sid, intentional=True)
 bots = _zac()
 meta = bots.pop(sid, None)
 _zb0(bots)
 if meta:
  try:
   p = _zcq(meta["filename"])
   if p.is_file():
    p.unlink()
  except Exception:
   pass
  try:
   (SUBBOTS_DIR / f"{sid}.log").unlink(missing_ok=True)
  except Exception:
   pass
 return True, "Deleted"
def _zdj() -> list:
 bots = _zac()
 out = []
 with _WL:
  for sid, meta in list(bots.items()):
   p = _PROCS.get(sid)
   alive = bool(p and p.poll() is None)
   if not alive and p is not None:
    _PROCS.pop(sid, None)
   status = "running" if alive else "stopped"
   if meta.get("status") != status or (not alive and meta.get("pid")):
    meta["status"] = status
    if not alive:
     meta["pid"] = None
    bots[sid] = meta
   out.append({
"id": sid,
"name": meta.get("name") or meta.get("filename"),
"filename": meta.get("filename"),
"status": status,
"pid": meta.get("pid") if alive else None,
"keep_alive": bool(meta.get("keep_alive")),
"uploaded_at": meta.get("uploaded_at"),
"last_start": meta.get("last_start"),
})
 _zb0(bots)
 return out
async def _zlz():
 await asyncio.sleep(3)
 try:
  bots = _zac()
  for sid, meta in list(bots.items()):
   if meta.get("keep_alive"):
    if not _zk1(sid):
     ok, msg = _zch(sid, keep_alive=True)
     print(f"[subbot] boot restart {sid}: {ok} {msg}")
 except Exception as e:
  print(f"[subbot] boot restart error: {e}")
 while True:
  try:
   _zdj()
   bots = _zac()
   for sid, meta in list(bots.items()):
    if not meta.get("keep_alive"):
     continue
    if _zk1(sid):
     continue
    ok, msg = _zch(sid, keep_alive=True)
    print(f"[subbot] auto-restart {sid}: {ok} {msg}")
  except Exception as e:
   print(f"[subbot] health loop error: {e}")
  await asyncio.sleep(20)
class _zng(BaseHTTPRequestHandler):
 def log_message(self, format, *args):
  return
 def _json(self, code, obj):
  body = json.dumps(obj, ensure_ascii=False).encode()
  self.send_response(code)
  self.send_header("Content-Type", "application/json; charset=utf-8")
  self.send_header("Content-Length", str(len(body)))
  self.end_headers()
  self.wfile.write(body)
 def _auth(self):
  qs = parse_qs(urlparse(self.path).query)
  key = (qs.get("key") or [None])[0] or self.headers.get("X-API-Key")
  if not key:
   return None
  keys = _zaq()
  for kid, meta in keys.items():
   if meta.get("key") == key and meta.get("enabled", True):
    return kid
  if key == CENTRAL_API_SECRET:
   return "master"
  return None
 def do_GET(self):
  parsed = urlparse(self.path)
  path = parsed.path.rstrip("/")
  auth = self._auth()
  if not auth:
   return self._json(401, {"ok": False, "error": "unauthorized"})
  if path == "/api/v1/health":
   return self._json(200, {"ok": True, "role": "central", "otp_rate": _zao})
  if path == "/api/v1/stock":
   try:
    services = _zi() or []
    summary = []
    for s in services[:50]:
     summary.append({
"id": s.get("id") or s.get("service") or s.get("name"),
"name": s.get("name") or s.get("service"),
"count": s.get("count") or s.get("stock") or 0,
})
    return self._json(200, {"ok": True, "services": summary})
   except Exception as e:
    return self._json(500, {"ok": False, "error": str(e)})
  if path == "/api/v1/get_number":
   qs = parse_qs(parsed.query)
   range_str = (qs.get("range") or [""])[0].strip()
   service = (qs.get("service") or [""])[0].strip()
   if not range_str and not service:
    return self._json(400, {"ok": False, "error": "range or service required"})
   try:
    num = None
    if range_str:
     num = _zfr(range_str)
    if not num:
     loop = asyncio.new_event_loop()
     try:
      num = loop.run_until_complete(api_get_number(range_str or service))
     finally:
      loop.close()
    if not num:
     return self._json(404, {"ok": False, "error": "no fresh number"})
    raw_num = num.get("number") if isinstance(num, dict) else num
    n = _zn(str(raw_num or ""))
    if not n:
     return self._json(404, {"ok": False, "error": "no fresh number"})
    if _zgx(n):
     return self._json(409, {"ok": False, "error": "number already used"})
    _zbb(n)
    return self._json(200, {
"ok": True,
"number": n,
"range": range_str or service,
"otp_rate": _zao,
})
   except Exception as e:
    return self._json(500, {"ok": False, "error": str(e)})
  return self._json(404, {"ok": False, "error": "not found"})
 def do_POST(self):
  parsed = urlparse(self.path)
  path = parsed.path.rstrip("/")
  auth = self._auth()
  if not auth:
   return self._json(401, {"ok": False, "error": "unauthorized"})
  length = int(self.headers.get("Content-Length") or 0)
  raw = self.rfile.read(length) if length else b"{}"
  try:
   body = json.loads(raw.decode() or "{}")
  except Exception:
   body = {}
  if path == "/api/v1/report_otp":
   number = str(body.get("number") or "").strip()
   otp = str(body.get("otp") or "").strip()
   sms = str(body.get("sms") or "").strip()
   if not number or not otp:
    return self._json(400, {"ok": False, "error": "number and otp required"})
   try:
    key = f"api:{_zn(number)}:{otp}"
   except Exception:
    pass
   return self._json(200, {"ok": True, "credited_rate": _zao})
  return self._json(404, {"ok": False, "error": "not found"})
def _zg1():
 def run():
  try:
   server = HTTPServer((CENTRAL_API_HOST, CENTRAL_API_PORT), _zng)
   print(f"• Central API listening on {CENTRAL_API_HOST}:{CENTRAL_API_PORT}")
   server.serve_forever()
  except Exception as e:
   print(f"▲ Central API failed: {e}")
 t = threading.Thread(target=run, daemon=True, name="central-api")
 t.start()
 return t
_zay = [
("name", "✎ <b>STEP 1/9 — BOT NAME</b>\n\nExample: <code>Future Number BD</code>"),
("token", "⚿ <b>STEP 2/9 — BOT TOKEN</b>\n\n@BotFather থেকে পাওয়া টোকেন পাঠান:"),
("admin_id", "• <b>STEP 3/9 — ADMIN TELEGRAM ID</b>\n\nশুধু সংখ্যা (যেমন: <code>7248308335</code>)"),
("support", "✎ <b>STEP 4/9 — SUPPORT LINK</b>\n\nযেমন: <code>https://t.me/YourSupport</code>"),
("channel", "• <b>STEP 5/9 — CHANNEL LINK</b>\n\nযেমন: <code>https://t.me/YourChannel</code>"),
("otp_group_link", "▲ <b>STEP 6/9 — OTP GROUP LINK</b>\n\nযেমন: <code>https://t.me/YourOtpGroup</code>"),
("otp_group_id", "🆔 <b>STEP 7/9 — OTP GROUP CHAT ID</b>\n\nনেগেটিভ আইডি (যেমন: <code>-1001234567890</code>)"),
("force_chat", "⛩️ <b>STEP 8/9 — FORCE JOIN CHAT</b>\n\n@username (যেমন: <code>@YourChannel</code>)\nছাড়তে চাইলে <code>skip</code> লিখুন"),
("force_url", "• <b>STEP 9/9 — FORCE JOIN URL</b>\n\nযেমন: <code>https://t.me/YourChannel</code>\nঅথবা <code>skip</code>"),
]
def _zc1(cfg: dict) -> str:
 name = str(cfg.get("name") or "SubBot").strip()
 token = str(cfg.get("token") or "").strip()
 admin_id = str(cfg.get("admin_id") or "0").strip()
 support = str(cfg.get("support") or "https://t.me/").strip()
 channel = str(cfg.get("channel") or "https://t.me/").strip()
 otp_link = str(cfg.get("otp_group_link") or "https://t.me/").strip()
 otp_gid = str(cfg.get("otp_group_id") or "0").strip()
 fj_chat = str(cfg.get("force_chat") or "").strip()
 fj_url = str(cfg.get("force_url") or "").strip()
 api_base = str(cfg.get("api_base") or f"http://127.0.0.1:{CENTRAL_API_PORT}").rstrip("/")
 api_key = str(cfg.get("api_key") or "").strip()
 otp_rate = float(cfg.get("otp_rate") or _zao)
 if fj_chat and fj_chat.lower() != "skip" and fj_url and fj_url.lower() != "skip":
  fj_block = f'FORCE_JOIN_CHATS = [{{"label": "▲ " + {json.dumps(name)}, "url": {json.dumps(fj_url)}, "chat": {json.dumps(fj_chat)}}}]\nFORCE_JOIN_ENABLED = True'
 else:
  fj_block = "FORCE_JOIN_CHATS = []\nFORCE_JOIN_ENABLED = False"
 src = f"""# Auto-generated sub-bot
import asyncio, html, json, re, time, httpx
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters, CallbackQueryHandler
BOT_TOKEN = {json.dumps(token)}
ADMINS = [{admin_id}]
OTP_GROUP_ID = {otp_gid}
SUPPORT_LINK = {json.dumps(support)}
CHANNEL_LINK = {json.dumps(channel)}
OTP_GROUP_LINK = {json.dumps(otp_link)}
CENTRAL_API = {json.dumps(api_base)}
API_KEY = {json.dumps(api_key)}
OTP_RATE = {otp_rate}
DB_FILE = "subbot_data.db"
{fj_block}
client = httpx.AsyncClient(timeout=12.0)
active_numbers = {{}}
def is_admin(uid): return int(uid) in ADMINS
def main_kb(uid):
    rows = [[KeyboardButton("✆ GET NUMBER")], [KeyboardButton("⌕ Search Number"), KeyboardButton("৳ BALANCE")], [KeyboardButton("♟︎ PROFILE"), KeyboardButton("☏ SUPPORT")]]
    if is_admin(uid): rows.append([KeyboardButton("⚙︎ Admin Panel")])
    return ReplyKeyboardMarkup(rows, resize_keyboard=True)
async def api_get_number(range_str=""):
    r = await client.get(f"{{CENTRAL_API}}/api/v1/get_number", params={{"range": range_str or "any", "key": API_KEY}}, headers={{"X-API-Key": API_KEY}})
    r.raise_for_status()
    return r.json()
async def fj_missing(bot, uid):
    if not FORCE_JOIN_ENABLED: return []
    missing = []
    for c in FORCE_JOIN_CHATS:
        try:
            m = await bot.get_chat_member(c["chat"], uid)
            if str(getattr(m, "status", "")) not in ("member", "administrator", "creator"): missing.append(c)
        except Exception: pass
    return missing
async def start(update, context):
    uid = update.effective_user.id
    miss = await fj_missing(context.bot, uid)
    if miss and not is_admin(uid):
        rows = [[InlineKeyboardButton(c["label"], url=c["url"])] for c in miss]
        rows.append([InlineKeyboardButton("• VERIFY", callback_data="fj_ok")])
        await update.message.reply_text("▲ Join all channels first:", reply_markup=InlineKeyboardMarkup(rows))
        return
    await update.message.reply_text("• <b>Welcome!</b> Please choose an option from the menu below.", parse_mode="HTML", reply_markup=main_kb(uid))
async def on_text(update, context):
    if not update.message: return
    uid = update.effective_user.id
    text = (update.message.text or "").strip()
    if text == "▲ CANCEL":
        context.user_data.clear()
        await update.message.reply_text("▲ CANCELLED", reply_markup=main_kb(uid))
        return
    if text == "✆ GET NUMBER":
        try:
            data = await api_get_number()
            if not data.get("ok") or not data.get("number"):
                await update.message.reply_text("▲ No number available right now.")
                return
            num = re.sub(r"\D", "", str(data["number"]))
            active_numbers[num] = {{"uid": uid, "ts": time.time()}}
            kb = InlineKeyboardMarkup([[InlineKeyboardButton(f"+{{num}}", callback_data=f"copy_{{num}}")], [InlineKeyboardButton("• NEW NUMBER", callback_data="new_num")], [InlineKeyboardButton("▲ OTP GROUP", url=OTP_GROUP_LINK)]])
            await update.message.reply_text(f"✆ <b>YOUR NUMBER</b>\n\n<code>+{{num}}</code>\n\n◷ Waiting for OTP...", parse_mode="HTML", reply_markup=kb)
        except Exception as e:
            await update.message.reply_text(f"▲ Error: {{str(e)[:120]}}")
        return
    if text == "⌕ Search Number":
        context.user_data["mode"] = "search_otp"
        await update.message.reply_text("• Enter 3 to 9 digits to search for a number:")
        return
    if context.user_data.get("mode") == "search_otp":
        context.user_data["mode"] = None
        num = re.sub(r"\D", "", text)
        await update.message.reply_text(f"◷ Searching OTP for <code>+{{num}}</code> ...", parse_mode="HTML")
        return
    if text == "৳ BALANCE":
        await update.message.reply_text("৳ BALANCE: 0.00 BDT (sub-bot)")
        return
    if text == "♟︎ PROFILE":
        u = update.effective_user
        await update.message.reply_text(f"♟︎ PROFILE\nName: {{html.escape(u.full_name or '')}}\nID: <code>{{uid}}</code>", parse_mode="HTML", reply_markup=main_kb(uid))
        return
    if text == "☏ SUPPORT":
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("☏ Contact Support", url=SUPPORT_LINK)], [InlineKeyboardButton("• CHANNEL", url=CHANNEL_LINK)]])
        await update.message.reply_text("☏ Contact support:", reply_markup=kb)
        return
    if text == "⚙︎ Admin Panel" and is_admin(uid):
        await update.message.reply_text(f"⚙︎ ADMIN PANEL\nOTP rate: {{OTP_RATE}}\nCentral: <code>{{CENTRAL_API}}</code>", parse_mode="HTML", reply_markup=main_kb(uid))
        return
    await update.message.reply_text("নিচের মেনু থেকে বেছে নিন।", reply_markup=main_kb(uid))
async def on_cb(update, context):
    q = update.callback_query
    data = q.data or ""
    uid = q.from_user.id
    try: await q.answer()
    except: pass
    if data == "fj_ok":
        miss = await fj_missing(context.bot, uid)
        if miss:
            await q.answer("Still missing channels", show_alert=True)
            return
        try: await q.message.delete()
        except: pass
        await context.bot.send_message(uid, "• Verified!", reply_markup=main_kb(uid))
        return
    if data == "new_num":
        try:
            d = await api_get_number()
            if d.get("ok") and d.get("number"):
                num = re.sub(r"\D", "", str(d["number"]))
                active_numbers[num] = {{"uid": uid, "ts": time.time()}}
                await q.message.reply_text(f"• <code>+{{num}}</code>", parse_mode="HTML")
            else: await q.answer("No number", show_alert=True)
        except Exception as e: await q.answer(str(e)[:100], show_alert=True)
def main():
    print("SUB-BOT STARTING:", repr(name))
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_cb))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
    app.run_polling(drop_pending_updates=True)
if __name__ == "__main__": main()
"""
 return src
def _zm8():
 rows = [
[InlineKeyboardButton("• CREATE READY SUB-BOT", callback_data="subbot_create", style="success")],
[InlineKeyboardButton("➤ UPLOAD .py (advanced)", callback_data="subbot_upload", style="primary")],
[InlineKeyboardButton("⚿ LINK BY TOKEN", callback_data="subbot_link_token", style="primary")],
[InlineKeyboardButton("✎ LIST / MANAGE", callback_data="subbot_list", style="primary")],
[InlineKeyboardButton("• API KEYS", callback_data="subbot_apikeys", style="primary")],
[InlineKeyboardButton("▲ CLOSE", callback_data="close_admin_menu", style="danger")],
]
 return rows
async def _zg9(update, context):
 text = (
"⛩️ <b>SUB-BOT HOSTING</b>\n\n"
"<blockquote>• <b>CREATE READY SUB-BOT</b> — কোনো ফাইল আপলোড লাগবে না।\n"
"শুধু Token, Admin ID, Channel, OTP Group, Support লিংক দিন।\n"
"মেইন বট নিজে থেকে সম্পূর্ণ সঠিক .py ফাইল বানিয়ে চালাবে।\n\n"
"⚿ <b>LINK BY TOKEN</b> — শুধু Bot Token দিন। অন্য বট সরাসরি লিংক হয়ে\n"
"ডেটা আদান-প্রদান করতে পারবে (Central API দিয়ে)।</blockquote>\n\n"
f"Central API: <code>{CENTRAL_API_HOST}:{CENTRAL_API_PORT}</code>\n"
f"OTP rate (fixed): <b>{_zao}</b> •"
)
 target = update.callback_query.message if getattr(update, "callback_query", None) else update.message
 markup = InlineKeyboardMarkup(_zm8())
 try:
  if getattr(update, "callback_query", None):
   await update.callback_query.edit_message_text(text, parse_mode=_PH, reply_markup=markup)
  else:
   await target.reply_text(text, parse_mode=_PH, reply_markup=markup)
 except Exception as e:
  print(f"[subbot] panel edit failed: {e}")
  try:
   await target.reply_text(text, parse_mode=_PH, reply_markup=markup)
  except Exception:
   pass
async def _zip(update, context):
 items = _zdj()
 if not items:
  text = "▲ No sub-bots yet.\n\nUse <b>CREATE READY SUB-BOT</b> — no file upload needed."
  rows = [[InlineKeyboardButton("▲ BACK", callback_data="subbot_panel", style="danger")]]
 else:
  lines = ["✎ <b>SUB-BOTS</b>\n"]
  rows = []
  for it in items:
   st = "•" if it["status"] == "running" else "▲"
   lines.append(f"{st} <code>{html.escape(str(it['name']))}</code> · {it['status']} · PID {it.get('pid') or '-'}")
   rows.append([
InlineKeyboardButton(f"• {str(it['name'])[:12]}", callback_data=f"subbot_act_{it['id']}", style="primary")
])
  rows.append([InlineKeyboardButton("▲ BACK", callback_data="subbot_panel", style="danger")])
  text = "\n".join(lines)
 markup = InlineKeyboardMarkup(rows)
 q = update.callback_query
 try:
  await q.edit_message_text(text, parse_mode=_PH, reply_markup=markup)
 except Exception as e:
  err = str(e).lower()
  if "not modified" in err:
   return
  print(f"[subbot] list edit failed: {e}")
  try:
   await q.message.reply_text(text, parse_mode=_PH, reply_markup=markup)
  except Exception:
   pass
async def _zdg(update, context, sid):
 bots = _zac()
 meta = bots.get(sid)
 if not meta:
  try:
   await update.callback_query.answer("Not found", show_alert=True)
  except Exception:
   pass
  return
 try:
  _zdj()
  meta = _zac().get(sid) or meta
 except Exception:
  pass
 st = meta.get("status", "?")
 ka = "ON" if meta.get("keep_alive") else "OFF"
 text = (
f"• <b>{html.escape(meta.get('name') or sid)}</b>\n"
f"Status: {st}\nPID: {meta.get('pid') or '-'}\n"
f"Auto-restart: <b>{ka}</b>\n"
f"File: <code>{html.escape(meta.get('filename',''))}</code>\n"
f"ID: <code>{sid}</code>"
)
 rows = [
[InlineKeyboardButton("• START / RESTART", callback_data=f"subbot_start_{sid}", style="success")],
[InlineKeyboardButton("▲ STOP", callback_data=f"subbot_stop_{sid}", style="danger")],
[
InlineKeyboardButton("• VIEW CODE", callback_data=f"subbot_view_{sid}", style="primary"),
InlineKeyboardButton("✎ REPLACE FILE", callback_data=f"subbot_replace_{sid}", style="primary"),
],
[InlineKeyboardButton("• DELETE", callback_data=f"subbot_del_{sid}", style="danger")],
[InlineKeyboardButton("▲ BACK", callback_data="subbot_list", style="danger")],
]
 markup = InlineKeyboardMarkup(rows)
 q = update.callback_query
 try:
  await q.edit_message_text(text, parse_mode=_PH, reply_markup=markup)
 except Exception as e:
  err = str(e).lower()
  if "not modified" in err or "message is not modified" in err:
   return
  print(f"[subbot] edit_message_text failed for {sid}: {e}")
  try:
   await q.message.reply_text(text, parse_mode=_PH, reply_markup=markup)
  except Exception as e2:
   print(f"[subbot] fallback reply also failed: {e2}")
async def _zey(update, context):
 st = _UD(context).get("subbot_create") or {}
 step = st.get("step", 0)
 if step >= len(_zay):
  return
 _, prompt = _zay[step]
 await update.effective_message.reply_text(prompt, parse_mode=_PH, reply_markup=_zb())
async def _zf5(update, context, text: str):
 st = _UD(context).get("subbot_create")
 if not isinstance(st, dict):
  return False
 step = st.get("step", 0)
 if step >= len(_zay):
  _UD(context).pop("subbot_create", None)
  return False
 key, _ = _zay[step]
 val = text.strip()
 if key == "token" and ":" not in val:
  await _RT(update,"▲ Invalid bot token. Send a valid token from @BotFather.", reply_markup=_zb())
  return True
 if key == "admin_id" and not val.lstrip("-").isdigit():
  await _RT(update,"▲ Admin ID must be numbers only.", reply_markup=_zb())
  return True
 if key == "otp_group_id" and not val.lstrip("-").isdigit():
  await _RT(update,"▲ OTP Group ID must be a number (usually starts with -100).", reply_markup=_zb())
  return True
 if key in ("support", "channel", "otp_group_link", "force_url") and val.lower() != "skip":
  if not val.startswith(("http://", "https://", "t.me/")):
   await _RT(update,"▲ Send a valid link (https://t.me/...) or type skip.", reply_markup=_zb())
   return True
  if val.startswith("t.me/"):
   val = "https://" + val
 st.setdefault("cfg", {})[key] = val
 st["step"] = step + 1
 _UD(context)["subbot_create"] = st
 if st["step"] < len(_zay):
  await _zey(update, context)
  return True
 cfg = dict(st.get("cfg") or {})
 keys = _zaq()
 kid = secrets.token_hex(4)
 api_key = secrets.token_hex(24)
 keys[kid] = {"key": api_key, "enabled": True, "created": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"), "label": cfg.get("name")}
 _zbe(keys)
 cfg["api_key"] = api_key
 cfg["api_base"] = f"http://127.0.0.1:{CENTRAL_API_PORT}"
 cfg["otp_rate"] = _zao
 if str(cfg.get("force_chat", "")).lower() == "skip":
  cfg["force_chat"] = ""
  cfg["force_url"] = ""
 try:
  source = _zc1(cfg)
  safe_name = _zcw(re.sub(r"[^a-zA-Z0-9_\-]", "_", cfg.get("name") or "subbot") + ".py")
  dest = _zcq(safe_name)
  dest.write_text(source, encoding="utf-8")
  sid = hashlib.sha1(f"{safe_name}:{time.time()}".encode()).hexdigest()[:12]
  bots = _zac()
  bots[sid] = {
"id": sid,
"name": cfg.get("name") or safe_name.replace(".py", ""),
"filename": safe_name,
"status": "stopped",
"pid": None,
"uploaded_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
"last_start": None,
"config": {k: cfg.get(k) for k in ("admin_id", "support", "channel", "otp_group_link", "otp_group_id")},
"api_key_id": kid,
}
  _zb0(bots)
  _UD(context).pop("subbot_create", None)
  ok, msg = _zch(sid)
  status = "• STARTED" if ok else f"▲ start: {msg}"
  await _RT(update,
f"• <b>READY SUB-BOT CREATED</b>\n\n"
f"Name: <b>{html.escape(str(cfg.get('name')))}</b>\n"
f"ID: <code>{sid}</code>\n"
f"File: <code>{html.escape(safe_name)}</code>\n"
f"API key id: <code>{kid}</code>\n"
f"{status}\n\n"
f"<blockquote>কোনো ফাইল আপলোড করতে হয়নি — সব কনফিগ সঠিকভাবে ফাইলে বসানো হয়েছে।</blockquote>",
parse_mode=_PH,
reply_markup=_zd(),
)
 except Exception as e:
  _UD(context).pop("subbot_create", None)
  await _RT(update,f"▲ Create failed: {e}", reply_markup=_zd())
 return True
async def _zgv(update, context, text: str):
 token = text.strip()
 if ":" not in token or len(token) < 30:
  await _RT(update,
"▲ Invalid bot token. @BotFather থেকে সঠিক টোকেন পাঠান।",
reply_markup=_zb(),
)
  return True
 bot_info = None
 try:
  async with httpx.AsyncClient(timeout=12.0) as client:
   r = await client.get(f"https://api.telegram.org/bot{token}/getMe")
   data = r.json()
   if not data.get("ok"):
    raise ValueError(data.get("description") or "invalid token")
   bot_info = data["result"]
 except Exception as e:
  await _RT(update,
f"▲ Token invalid বা Telegram থেকে উত্তর পাওয়া যায়নি।\n<code>{html.escape(str(e)[:120])}</code>",
parse_mode=_PH,
reply_markup=_zb(),
)
  return True
 name = (bot_info.get("first_name") or bot_info.get("username") or "LinkedBot").strip()
 uname = (bot_info.get("username") or "").strip()
 if uname:
  name = f"{name} (@{uname})" if name != uname else f"@{uname}"
 cfg = {
"name": name[:64],
"token": token,
"admin_id": str(update.effective_user.id),
"support": "https://t.me/",
"channel": "https://t.me/",
"otp_group_link": "https://t.me/",
"otp_group_id": "0",
"force_chat": "",
"force_url": "",
}
 keys = _zaq()
 kid = secrets.token_hex(4)
 api_key = secrets.token_hex(24)
 keys[kid] = {
"key": api_key,
"enabled": True,
"created": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
"label": cfg.get("name"),
}
 _zbe(keys)
 cfg["api_key"] = api_key
 cfg["api_base"] = f"http://127.0.0.1:{CENTRAL_API_PORT}"
 cfg["otp_rate"] = _zao
 try:
  source = _zc1(cfg)
  safe_name = _zcw(re.sub(r"[^a-zA-Z0-9_\-]", "_", cfg.get("name") or "linkedbot") + ".py")
  dest = _zcq(safe_name)
  dest.write_text(source, encoding="utf-8")
  sid = hashlib.sha1(f"{safe_name}:{time.time()}".encode()).hexdigest()[:12]
  bots = _zac()
  bots[sid] = {
"id": sid,
"name": cfg.get("name") or safe_name.replace(".py", ""),
"filename": safe_name,
"status": "stopped",
"pid": None,
"uploaded_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
"last_start": None,
"config": {k: cfg.get(k) for k in ("admin_id", "support", "channel", "otp_group_link", "otp_group_id")},
"api_key_id": kid,
"linked_by_token": True,
"bot_username": uname,
}
  _zb0(bots)
  _UD(context).pop("subbot_link_token", None)
  ok, msg = _zch(sid)
  status = "• STARTED" if ok else f"▲ start: {msg}"
  await _RT(update,
f"⚿ <b>BOT LINKED SUCCESSFULLY</b>\n\n"
f"Name: <b>{html.escape(str(cfg.get('name')))}</b>\n"
f"Username: <code>@{html.escape(uname or '—')}</code>\n"
f"ID: <code>{sid}</code>\n"
f"File: <code>{html.escape(safe_name)}</code>\n"
f"API key id: <code>{kid}</code>\n"
f"{status}\n\n"
f"<blockquote>টোকেন দিয়ে লিংক সম্পন্ন। বট এখন Central API দিয়ে "
f"নাম্বার ও OTP ডেটা আদান-প্রদান করতে পারবে।</blockquote>",
parse_mode=_PH,
reply_markup=_zd(),
)
 except Exception as e:
  _UD(context).pop("subbot_link_token", None)
  await _RT(update,
f"▲ Link failed: {html.escape(str(e)[:200])}",
parse_mode=_PH,
reply_markup=_zd(),
)
 return True
def _zqz():
 on = _zl5()
 r = flat_rate()
 t = (f"৳ <b>OTP RATE</b>\n\n<blockquote>বর্তমান রেট: <b>{r:.2f} Tk</b> প্রতি OTP\n"
f"লেভেল সিস্টেম (০.৩০ / ০.৪০ / ০.৫০ + Bronze/Silver/Golden): <b>{'ON •' if on else 'OFF •'}</b></blockquote>")
 rows = [[InlineKeyboardButton("− 0.05", callback_data="rt_dn", style="danger"),
InlineKeyboardButton(f"{r:.2f} Tk", callback_data="rt_noop", style="primary"),
InlineKeyboardButton("✚ 0.05", callback_data="rt_up", style="success")],
[InlineKeyboardButton(f"{'•' if on else '•'} LEVELS: {'ON' if on else 'OFF'}", callback_data="rt_lv", style="success" if on else "danger")]]
 return t, InlineKeyboardMarkup(rows)
async def _zp5(update, context):
 if not is_admin(update.effective_user.id):
  return
 if context.args:
  try:
   v = round(max(0.0, float(context.args[0])), 2)
   s = _zc(_za)
   s["flat_rate"] = v
   _zf(s, _za)
  except Exception:
   pass
 t, kb = _zqz()
 await _RT(update, t, parse_mode=_PH, reply_markup=kb)
async def _zpf(update, context):
 q = update.callback_query
 if not is_admin(q.from_user.id):
  await q.answer("Admin only", show_alert=True)
  return
 d = q.data
 if d in ("rt_up", "rt_dn"):
  s = _zc(_za)
  s["flat_rate"] = round(max(0.0, flat_rate() + (0.05 if d == "rt_up" else -0.05)), 2)
  _zf(s, _za)
 elif d == "rt_lv":
  _zl("levels", not _zl5())
 await q.answer()
 t, kb = _zqz()
 try:
  await q.message.edit_text(t, parse_mode=_PH, reply_markup=kb)
 except Exception:
  pass
_zlt = []
def _zqy(t):
 """Parse OTP cards from source/short groups — flexible formats."""
 if not t:
  return {}
 def g(*keys):
  for k in keys:
   m = re.search(rf"(?:{k})\s*[:=\-–—⟫»>|•]+\s*([^\n]+)", t, re.I)
   if m and m.group(1).strip():
    return m.group(1).strip()
   m = re.search(rf"(?:{k})\s+([A-Za-z0-9+@._\-]{{2,}})", t, re.I)
   if m and m.group(1).strip():
    return m.group(1).strip()
  return ""
 fl = re.search(r"([\U0001F1E6-\U0001F1FF]{2})\s*([^\n]*)", t)
 otp = g("OTP", "Code", "Kode", "কোড", "ওটিপি")
 if not otp:
  m = re.search(r"(?:^|\b)([0-9]{4,8})(?:\b|$)", t)
  if m:
   otp = m.group(1)
 if not otp:
  m = re.search(r"(?:code|otp|kode|কোড)\s*[:=\-–—⟫»>]*\s*([0-9]{4,8})", t, re.I)
  if m:
   otp = m.group(1)
 service = g("Service", "App", "Platform", "সার্ভিস")
 if not service:
  up = t.upper()
  if re.search(r"\bFACEBOOK\b|\bFB\b", up):
   service = "FACEBOOK"
  elif re.search(r"\bINSTAGRAM\b|\bINSTA\b|\bIG\b", up):
   service = "INSTAGRAM"
  elif re.search(r"\bWHATSAPP\b|\bWA\b", up):
   service = "WHATSAPP"
  elif re.search(r"\bTELEGRAM\b|\bTG\b", up):
   service = "TELEGRAM"
  elif re.search(r"\bGOOGLE\b|\bGMAIL\b", up):
   service = "GOOGLE"
 rng = g("Range", "Number", "Num", "Phone", "নাম্বার", "রেঞ্জ")
 if not rng:
  m = re.search(r"(\+?\d{3,8}[Xx*•·.]{2,6}\d{2,6})", t)
  if m:
   rng = m.group(1)
  else:
   m = re.search(r"(\+?\d{8,15})", t)
   if m:
    rng = m.group(1)
 return {"service": service, "range": rng, "otp": otp, "flag": fl.group(1) if fl else ""}
_zo7 = {"seen": 0, "bot": 0, "ok": 0, "skip": 0, "err": "", "chats": {}}
_relay_q = None
_relay_task = None
async def _relay_worker(bot):
 while True:
  t, kb = await _relay_q.get()
  for _try in range(10):
   try:
    await bot.send_message(OTP_GROUP_ID, t, parse_mode=_PH, reply_markup=kb, disable_web_page_preview=True)
    _zo7["ok"] += 1
    break
   except Exception as e:
    ra = getattr(e, "retry_after", None)
    if ra is not None:
     if hasattr(ra, "total_seconds"):
      ra = ra.total_seconds()
     try:
      ra = float(ra)
     except Exception:
      ra = 3.0
     await asyncio.sleep(ra + 0.5)
    else:
     _zo7["err"] = str(e)[:150]
     await asyncio.sleep(0.6)
  await asyncio.sleep(0.08)
def _relay_enqueue(bot, t, kb):
 global _relay_q, _relay_task
 if _relay_q is None:
  _relay_q = asyncio.Queue()
 if _relay_task is None or _relay_task.done():
  _relay_task = asyncio.create_task(_relay_worker(bot))
 _relay_q.put_nowait((t, kb))
def _is_source_otp_group(ch):
 """Match Active Range / short OTP source groups by username or title."""
 uname = (ch.username or "").lower()
 title = (ch.title or "").lower()
 if uname in ("active_range_24", "active_range", "activerange24", "activerange"):
  return True
 keys = ("active range", "active_range", "range signal", "otp range", "short range", "live range", "range otp")
 if any(k in title for k in keys):
  return True
 return False
async def _zp4(update, context):
 m = update.effective_message
 ch = update.effective_chat
 u = update.effective_user
 if not m or not ch:
  return
 st = _zo7
 st["chats"][ch.id] = (ch.title or "", ch.username or "", bool(u and u.is_bot))
 if len(st["chats"]) > 20:
  st["chats"].pop(next(iter(st["chats"])))
 if not _is_source_otp_group(ch):
  return
 st["seen"] += 1
 if u and u.is_bot:
  st["bot"] += 1
 try:
  if not _zq("relay", True):
   return
  txt = m.text or m.caption or ""
  d = _zqy(txt) if txt else {}
  key = (ch.id, m.message_id)
  if d.get("otp") and key not in _zlt:
   if not d.get("range"):
    d["range"] = "UNKNOWN"
   if not d.get("service"):
    up = (txt or "").upper()
    if re.search(r"\bFACEBOOK\b|\bFB\b", up):
     d["service"] = "FACEBOOK"
    elif re.search(r"\bINSTAGRAM\b|\bINSTA\b|\bIG\b", up):
     d["service"] = "INSTAGRAM"
    elif re.search(r"\bWHATSAPP\b|\bWA\b", up):
     d["service"] = "WHATSAPP"
   _zlt.append(key)
   del _zlt[:-800]
   _ok = _grp_allowed(d.get("service")) and not _grp_dup(d.get("service") or "", d["otp"])
   if _ok:
    t2, kb2 = _grp_card(re.sub(r"\D", "", str(d["range"])), d["service"], d["otp"], shown=d["range"])
    _relay_enqueue(context.bot, t2, kb2)
   else:
    st["skip"] += 1
    _sv = str(d.get("service") or "?")[:20]
    st.setdefault("svc_skip", {})
    st["svc_skip"][_sv] = st["svc_skip"].get(_sv, 0) + 1
  else:
   st["skip"] += 1
   if txt and "RANGE SIGNAL" not in txt.upper():
    st["nopar"] = st.get("nopar", 0) + 1
    st["sample"] = txt[:200]
 except Exception as e:
  st["err"] = str(e)[:150]
  print(f"[relay] {e}")
 raise ApplicationHandlerStop
async def _zkh(update, context):
 if not is_admin(update.effective_user.id):
  return
 st = _zo7
 L = [f"• Relay: {'ON' if _zq('relay', True) else 'OFF'}",
f"সোর্স গ্রুপ থেকে পাওয়া মেসেজ: {st['seen']} (বটের পাঠানো: {st['bot']})",
f"আপনার গ্রুপে পাঠানো: {st['ok']} · বাদ: {st['skip']}",
f"পড়তে না পারা মেসেজ: {st.get('nopar', 0)}",
f"বাদ পড়া সার্ভিস: {st.get('svc_skip', {})}"]
 if st.get("sample"):
  L.append("পড়তে না পারা শেষ মেসেজ: " + st["sample"].replace("\n", " | "))
 if st["err"]:
  L.append("ত্রুটি: " + st["err"])
 try:
  me = await context.bot.get_me()
  L.append(f"বটের প্রাইভেসি মোড বন্ধ (সব মেসেজ পড়তে পারে): {'হ্যাঁ' if getattr(me, 'can_read_all_group_messages', False) else 'না'}")
  cm = await context.bot.get_chat_member("@Active_Range_24", me.id)
  L.append(f"সোর্স গ্রুপে বটের অবস্থা: {cm.status}")
 except Exception as e:
  L.append(f"সোর্স গ্রুপ চেক ব্যর্থ: {str(e)[:100]}")
 L.append("\nসর্বশেষ যে গ্রুপ থেকে বট মেসেজ পেয়েছে:")
 for cid, (t, un, isb) in st["chats"].items():
  L.append(f"• {t or cid} {('@' + un) if un else ''} {'•' if isb else '♟︎'}")
 await _RT(update, html.escape("\n".join(L)), parse_mode=_PH)
_zrz = {}
_zr0 = {}
def _zgf():
 return _zq("range_signal", False)
async def _zsl(bot, service, rng, hits):
 if not _grp_allowed(service):
  return
 flag, cname = _zo(re.sub(r"\D", "", rng))
 t = (f"• <b>RANGE SIGNAL</b> •\n\n{flag} <b>{html.escape(str(cname))}</b>\n\n"
f"◈ <b>Service</b> ⟫ {html.escape(service)}\n◈ <b>Range</b> ⟫ <code>{html.escape(rng)}</code>\n"
f"◈ <b>Hits</b> ⟫ {hits}\n◈ <b>Time</b> ⟫ {datetime.now().strftime('%d %b %Y  •  %H:%M:%S')}")
 rows = []
 if CopyTextButton is not None:
  rows.append([InlineKeyboardButton("▦ Copy Range", copy_text=CopyTextButton(text=rng), style="success")])
 rows.extend(_rows([_zb2("✎ NUMBER", PANEL_BOT_LINK, style="primary"), _zb2("• CHANNEL", CHANNEL_LINK, style="danger")]))
 await bot.send_message(OTP_GROUP_ID, t, parse_mode=_PH, reply_markup=InlineKeyboardMarkup(rows))
async def _zm0(app):
 await asyncio.sleep(20)
 first = True
 while True:
  try:
   if _zgf():
    for p in _zei():
     if not p.get("enabled", True) or "zenexnetwork.com" not in str(p.get("base_url") or "").lower():
      continue
     obj = await _zeh(p, "services")
     items = _dig(obj, _zal(p)["services"].get("list_path") or "data.active_ranges") or []
     for x in items:
      if not isinstance(x, dict) or not x.get("range") or not x.get("service"):
       continue
      key = (str(x["service"]), str(x["range"]))
      try:
       hits = int(float(x.get("hits") or 0))
      except Exception:
       hits = 0
      prev = _zrz.get(key)
      _zrz[key] = hits
      if first or (prev is not None and hits <= prev) or time.time() - _zr0.get(key, 0) < 600:
       continue
      _zr0[key] = time.time()
      try:
       await _zsl(app.bot, key[0], key[1], hits)
      except Exception as e:
       print(f"[range_signal] post failed: {e}")
      await asyncio.sleep(3)
    first = False
  except Exception as e:
   print(f"[range_signal] {e}")
  await asyncio.sleep(60)
async def post_init(application):
 _zpl()
 for _ in range(5):
  asyncio.create_task(worker())
 asyncio.create_task(_zqr(application))
 asyncio.create_task(_zm0(application))
 asyncio.create_task(_zh5())
 asyncio.create_task(_zlz())
 asyncio.create_task(_zji(application))
 asyncio.create_task(_zjl(application))
 asyncio.create_task(_zjk(application))
 asyncio.create_task(_zkk(application))
 asyncio.create_task(_zjh(application))
 asyncio.create_task(_zjj(application))
 try:
  _zg1()
 except Exception as e:
  print(f"▲ could not start central API: {e}")
async def post_shutdown(application):
 try:
  await _zgh.aclose()
 except Exception:
  pass
_zseen = [0]
async def _zlog_update(update, context):
 _zseen[0] += 1
 if _zseen[0] <= 30 or _zseen[0] % 100 == 0:
  print(f"[update #{_zseen[0]}] received", flush=True)
async def _zlog_error(update, context):
 print(f"[error] {type(context.error).__name__}: {context.error}", flush=True)
async def _zotp_debug(update, context):
 if not is_admin(update.effective_user.id) or update.effective_chat.type != "private":
  return
 out = [f"active numbers: {len(active_numbers)}"]
 panels = [x for x in _zd1() if _zis_v4_panel(x)]
 if not panels:
  out.append("no enabled V4SMS panel")
 else:
  base = str(panels[0].get("base_url") or "").rstrip("/")
  head = {"X-API-Key": str(panels[0].get("api_key") or "").strip()}
  asks = [("feed", "?action=feed&since=0&limit=3")]
  mine = [(n, e["request_id"]) for n, e in active_numbers.items() if e.get("request_id") is not None]
  asks += [(f"otp {n}", f"?action=otp&request_id={r}") for n, r in mine[-2:]]
  if not mine:
   out.append("no number with request_id: take a new number in the bot first")
  for name, q in asks:
   try:
    r = await _zgh.get(base + q, headers=head, timeout=20)
    out.append(f"\n[{name}] HTTP {r.status_code}\n{r.text[:700]}")
   except Exception as e:
    out.append(f"\n[{name}] {_zb9(e)}")
 try:
  await context.bot.send_message(OTP_GROUP_ID, "✓ OTP group test")
  out.append("\ngroup send: OK")
 except Exception as e:
  out.append(f"\ngroup send failed: {e}")
 await update.effective_message.reply_text("\n".join(out)[:4000])
def main():
 print("• BOT STARTING...")
 app = ApplicationBuilder().token(BOT_TOKEN).concurrent_updates(16).post_init(post_init).post_shutdown(post_shutdown).build()
 app.add_handler(TypeHandler(Update, _zst), group=-1)
 app.add_handler(ChatMemberHandler(_znz, ChatMemberHandler.CHAT_MEMBER))
 app.add_handler(CommandHandler(["alert_on", "alert_off", "alert_status", "signal_on", "signal_off", "relay_on", "relay_off"], _zgz))
 app.add_handler(CommandHandler(["edit_msg", "editmsg"], _zn0))
 app.add_handler(CommandHandler(["morning_test"], _zki))
 app.add_handler(CommandHandler(["morning_pic"], _zle))
 app.add_handler(CommandHandler(["rates", "otp_rate"], _zp5))
 app.add_handler(CommandHandler(["relay_status"], _zkh))
 app.add_handler(CommandHandler("otp_debug", _zotp_debug))
 app.add_handler(CommandHandler("rec", _zrec_cmd))
 app.add_handler(TypeHandler(object, _zlog_update), group=-100)
 app.add_error_handler(_zlog_error)
 app.add_handler(CallbackQueryHandler(_zpf, pattern=r"^rt_"))
 app.add_handler(CallbackQueryHandler(_zqt, pattern=r"^ccm_"))
 app.add_handler(MessageHandler(filters.ChatType.GROUPS, _zp4), group=-2)
 app.add_handler(CallbackQueryHandler(_zqn, pattern=r"^tpl_"))
 app.add_handler(MessageHandler(filters.ChatType.GROUPS & ~filters.COMMAND, group_capture, block=False), group=7)
 app.add_handler(CommandHandler("start", start))
 app.add_handler(CommandHandler(["cc_off", "cc_on", "cc_status"], _zm5))
 app.add_handler(CommandHandler("get1number", _zl7))
 app.add_handler(CommandHandler("searchotp", _zmy))
 app.add_handler(CommandHandler("balance", _zos))
 app.add_handler(CommandHandler("profile", _zoi))
 app.add_handler(CommandHandler("refer", _zlb))
 app.add_handler(CommandHandler("leaderboard", _zgw))
 app.add_handler(CallbackQueryHandler(_zoq))
 app.add_handler(MessageHandler(filters.Document.ALL, _zoo))
 app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), _zgy))
 app.add_handler(MessageHandler(filters.Sticker.ALL | filters.PHOTO | filters.VIDEO | filters.ANIMATION | filters.AUDIO | filters.VOICE | filters.VIDEO_NOTE, _zgy))
 print("• BOT RUNNING...")
 app.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=True)
_zqj = """1:US:United States;7:RU:Russia;20:EG:Egypt;27:ZA:South Africa;30:GR:Greece;31:NL:Netherlands;32:BE:Belgium;33:FR:France;34:ES:Spain;36:HU:Hungary;39:IT:Italy;40:RO:Romania;41:CH:Switzerland;43:AT:Austria;44:GB:United Kingdom;45:DK:Denmark;46:SE:Sweden;47:NO:Norway;48:PL:Poland;49:DE:Germany;51:PE:Peru;52:MX:Mexico;53:CU:Cuba;54:AR:Argentina;55:BR:Brazil;56:CL:Chile;57:CO:Colombia;58:VE:Venezuela;60:MY:Malaysia;61:AU:Australia;62:ID:Indonesia;63:PH:Philippines;64:NZ:New Zealand;65:SG:Singapore;66:TH:Thailand;76:KZ:Kazakhstan;77:KZ:Kazakhstan;81:JP:Japan;82:KR:South Korea;84:VN:Vietnam;86:CN:China;90:TR:Turkey;91:IN:India;92:PK:Pakistan;93:AF:Afghanistan;94:LK:Sri Lanka;95:MM:Myanmar;98:IR:Iran;211:SS:South Sudan;212:MA:Morocco;213:DZ:Algeria;216:TN:Tunisia;218:LY:Libya;220:GM:Gambia;221:SN:Senegal;222:MR:Mauritania;223:ML:Mali;224:GN:Guinea;225:CI:Ivory Coast;226:BF:Burkina Faso;227:NE:Niger;228:TG:Togo;229:BJ:Benin;230:MU:Mauritius;231:LR:Liberia;232:SL:Sierra Leone;233:GH:Ghana;234:NG:Nigeria;235:TD:Chad;236:CF:Central African Republic;237:CM:Cameroon;238:CV:Cape Verde;239:ST:Sao Tome and Principe;240:GQ:Equatorial Guinea;241:GA:Gabon;242:CG:Congo;243:CD:DR Congo;244:AO:Angola;245:GW:Guinea-Bissau;247:SH:Saint Helena;248:SC:Seychelles;249:SD:Sudan;250:RW:Rwanda;251:ET:Ethiopia;252:SO:Somalia;253:DJ:Djibouti;254:KE:Kenya;255:TZ:Tanzania;256:UG:Uganda;257:BI:Burundi;258:MZ:Mozambique;260:ZM:Zambia;261:MG:Madagascar;262:RE:Reunion;263:ZW:Zimbabwe;264:NA:Namibia;265:MW:Malawi;266:LS:Lesotho;267:BW:Botswana;268:SZ:Swaziland;269:KM:Comoros;290:SH:Saint Helena;291:ER:Eritrea;297:AW:Aruba;298:FO:Faroe Islands;299:GL:Greenland;350:GI:Gibraltar;351:PT:Portugal;352:LU:Luxembourg;353:IE:Ireland;354:IS:Iceland;355:AL:Albania;356:MT:Malta;357:CY:Cyprus;358:FI:Finland;359:BG:Bulgaria;370:LT:Lithuania;371:LV:Latvia;372:EE:Estonia;373:MD:Moldova;374:AM:Armenia;375:BY:Belarus;376:AD:Andorra;377:MC:Monaco;378:SM:San Marino;379:VA:Vatican City;380:UA:Ukraine;381:RS:Serbia;382:ME:Montenegro;383:XK:Kosovo;385:HR:Croatia;386:SI:Slovenia;387:BA:Bosnia and Herzegovina;389:MK:North Macedonia;420:CZ:Czech Republic;421:SK:Slovakia;423:LI:Liechtenstein;500:FK:Falkland Islands;501:BZ:Belize;502:GT:Guatemala;503:SV:El Salvador;504:HN:Honduras;505:NI:Nicaragua;506:CR:Costa Rica;507:PA:Panama;508:PM:Saint Pierre and Miquelon;509:HT:Haiti;590:GP:Guadeloupe;591:BO:Bolivia;592:GY:Guyana;593:EC:Ecuador;594:GF:French Guiana;595:PY:Paraguay;596:MQ:Martinique;597:SR:Suriname;598:UY:Uruguay;599:CW:Curacao;670:TL:Timor-Leste;672:NF:Norfolk Island;673:BN:Brunei;674:NR:Nauru;675:PG:Papua New Guinea;676:TO:Tonga;677:SB:Solomon Islands;678:VU:Vanuatu;679:FJ:Fiji;680:PW:Palau;681:WF:Wallis and Futuna;682:CK:Cook Islands;683:NU:Niue;685:WS:Samoa;686:KI:Kiribati;687:NC:New Caledonia;688:TV:Tuvalu;689:PF:French Polynesia;690:TK:Tokelau;691:FM:Micronesia;692:MH:Marshall Islands;850:KP:North Korea;852:HK:Hong Kong;853:MO:Macau;855:KH:Cambodia;856:LA:Laos;880:BD:Bangladesh;886:TW:Taiwan;960:MV:Maldives;961:LB:Lebanon;962:JO:Jordan;963:SY:Syria;964:IQ:Iraq;965:KW:Kuwait;966:SA:Saudi Arabia;967:YE:Yemen;968:OM:Oman;970:PS:Palestine;971:AE:United Arab Emirates;972:IL:Israel;973:BH:Bahrain;974:QA:Qatar;975:BT:Bhutan;976:MN:Mongolia;977:NP:Nepal;992:TJ:Tajikistan;993:TM:Turkmenistan;994:AZ:Azerbaijan;995:GE:Georgia;996:KG:Kyrgyzstan;998:UZ:Uzbekistan;1204:CA:Canada;1226:CA:Canada;1236:CA:Canada;1242:BS:Bahamas;1246:BB:Barbados;1249:CA:Canada;1250:CA:Canada;1263:CA:Canada;1264:AI:Anguilla;1268:AG:Antigua and Barbuda;1284:VG:British Virgin Islands;1289:CA:Canada;1306:CA:Canada;1340:VI:US Virgin Islands;1343:CA:Canada;1345:KY:Cayman Islands;1365:CA:Canada;1367:CA:Canada;1403:CA:Canada;1416:CA:Canada;1418:CA:Canada;1431:CA:Canada;1437:CA:Canada;1438:CA:Canada;1441:BM:Bermuda;1450:CA:Canada;1473:GD:Grenada;1506:CA:Canada;1514:CA:Canada;1519:CA:Canada;1548:CA:Canada;1579:CA:Canada;1581:CA:Canada;1587:CA:Canada;1604:CA:Canada;1613:CA:Canada;1639:CA:Canada;1647:CA:Canada;1649:TC:Turks and Caicos;1664:MS:Montserrat;1670:MP:Northern Mariana Islands;1671:GU:Guam;1672:CA:Canada;1684:AS:American Samoa;1705:CA:Canada;1709:CA:Canada;1721:SX:Sint Maarten;1758:LC:Saint Lucia;1767:DM:Dominica;1778:CA:Canada;1780:CA:Canada;1784:VC:Saint Vincent;1787:PR:Puerto Rico;1807:CA:Canada;1809:DO:Dominican Republic;1819:CA:Canada;1825:CA:Canada;1829:DO:Dominican Republic;1849:DO:Dominican Republic;1867:CA:Canada;1868:TT:Trinidad and Tobago;1869:KN:Saint Kitts and Nevis;1873:CA:Canada;1876:JM:Jamaica;1902:CA:Canada;1905:CA:Canada;1939:PR:Puerto Rico;2250:CI:Ivory Coast;2376:CM:Cameroon;2613:MG:Madagascar;4077:RO:Romania"""
_zd9 = {}
def _zq5():
 if not _zd9:
  for part in _zqj.replace("\n", " ").split(";"):
   part = part.strip()
   if not part:
    continue
   key, iso, name = [x.strip() for x in part.split(":", 2)]
   flag = "".join(chr(0x1F1E6 + ord(c) - 65) for c in iso)
   _zd9[key] = (flag, name, iso)
 return _zd9
_zhave = {c for c, _l in _ZV4_COUNTRIES}
_ZV4_COUNTRIES += [(c, f"{v[0]} {v[1]}") for c, v in _zq5().items() if c not in _zhave]
_zuniq = {}
for _c, _l in _ZV4_COUNTRIES:
 _zuniq.setdefault(_l.split(" ", 1)[1], (_c, _l))
_ZV4_COUNTRIES[:] = [_zuniq[k] for k in sorted(_zuniq)]
if __name__ == "__main__":
 main()
