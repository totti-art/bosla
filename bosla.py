# ==================================================
#   بوصلة | Bosla
#   دليلك لاختيار مسار الثانوية
#   فريق سُهيل - قروب 5 - كلاس 101
# ==================================================
#
# طريقة التشغيل:
#   افتحي هذا الملف في VS Code أو IDLE وشغّليه (F5). هذا الملف لحاله يكفي.
#   أول تشغيل (يبيله إنترنت):
#     1) يثبت مكتبات النافذة بنفسه (customtkinter و pillow و numpy ...).
#     2) ينزّل صور الموقع وبياناته من رابط الموقع إلى مجلد bosla_files جنبه.
#   بعدها تطلع نافذة بوصلة بكل أقسام الموقع: الاختبار برحلة السفينة، والنتيجة،
#   والمسارات، والأطلس بالكرة الأرضية، ودفتر القبطان، وبرنامج بايثون،
#   ومراحل المشروع، ولوحة المرشدة، والموقع والمعرض، ووضع العرض.
#   وزر «افتحي الموقع» في النافذة يفتح موقع بوصلة في المتصفح.
#
# دليل التعليقات:
#   # كتبتها: <الاسم>     البنت كتبت هذا الجزء بنفسها
#   # المسؤولة: <الاسم>   البنت مسؤولة عن هذا الجزء وتشرحه في العرض
#   # [AI] ...            جزء كتبه أو عدّله الذكاء الاصطناعي (Claude)
#
# توزيع العمل:
#   تولين (القائدة): فكرة المشروع، تقسيم المهام، جمع ملفات البنات ومراجعتها،
#                   توجيه شكل الموقع والنافذة ووضع العرض، ومسؤولة عن show_welcome و main
#   لجين : سؤالين، ask_question و run_test، والمخطط الانسيابي
#   وجود : سؤالين، ومسؤولة عن add_points و find_best_track
#   الين : سؤالين، show_results و track_tips (نصوص النصائح)، والهوية البصرية والشعار
#   [AI] : كتب show_welcome و main بطلب من تولين، وكتب add_points و find_best_track
#          لأن ملف وجود وصل فاضي، ورتّب دمج ملفات البنات،
#          وكتب نافذة البرنامج بكل صفحاتها والكرة الأرضية، وتشغيل الموقع من بايثون،
#          وحساب النتيجة للموقع بدوال البنات، وسجل المعرض، وتصميم الموقع
#
# أقسام الملف:
#   0) [AI] المكتبات، وتثبيتها، وتنزيل ملفات الموقع
#   1) البيانات المشتركة: المسارات والأسئلة
#   2) برنامج بوصلة: دوال البنات الثمان
#   3) [AI] تشغيل البرنامج داخل الموقع (صفحة "برنامج بايثون")
#   4) [AI] حساب النتيجة وسجل المعرض
#   5) [AI] خادم الموقع: يرسل صفحة الموقع وصوره من جهازك
#   6) [AI] الكرة الأرضية في نافذة الأطلس
#   7) [AI] نافذة البرنامج بكل صفحات الموقع
#   8) التشغيل
# ==================================================


# ==================================================
#   0) [AI] المكتبات
# ==================================================

# ---------- مكتبات تجي مع بايثون ----------
import builtins       # فيها print و input الأصلية، نرجع لها لما البرنامج يشتغل برا الموقع
import hashlib        # تحول رمز دفتر القبطان لبصمة، فما نحفظ الرمز نفسه
import importlib      # تتأكد هل المكتبة مثبتة ولا لا
import json           # تحفظ سجل المعرض في ملف، وتقرأ بيانات الأطلس
import math           # حسابات الكرة الأرضية والحركة
import os             # توصل لملفات الموقع والخطوط وسجل المعرض
import queue          # طابور آمن بين الخيوط: إجابات طرفية الموقع، وأخبار الرحلات للنافذة
import socket         # تعرف عنوان الجهاز على الشبكة عشان رابط الجوالات في المعرض
import subprocess     # تشغّل pip عشان تثبت المكتبات أول مرة
import sys            # تعرف مكان بايثون، وتتابع الدالة اللي تشتغل في طرفية الموقع
import threading      # تخلي الموقع يشتغل في الخلفية والنافذة ما تعلّق
import time           # تعطي كل رحلة رقم مميز، وتضبط سرعة الحركة
import urllib.request  # تنزّل صور الموقع وبياناته من رابط الموقع
import webbrowser     # تفتح الموقع في المتصفح
from concurrent.futures import ThreadPoolExecutor                      # تنزّل كذا ملف مع بعض
from datetime import datetime                                         # وقت آخر رحلة
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer   # خادم الموقع
from urllib.parse import parse_qs, quote, unquote, urlparse           # تقرأ رابط كل طلب

# ---------- مكتبات نثبتها أول مرة ----------
#   customtkinter : النافذة والأزرار بشكل حديث
#   pillow (PIL)  : الصور: الشعار، والتذكرة، والكرة الأرضية، وصور المدن
#   numpy         : يحسب ألوان الكرة الأرضية لكل النقاط مرة وحدة بسرعة
#   arabic-reshaper و python-bidi : يكتبون العربي صح على الصور (التذكرة)
#   qrcode        : رمز QR لرابط الموقع
#   tzdata        : أوقات المدن في الأطلس (في ويندوز بس)
NEEDED = [("customtkinter", "customtkinter"), ("PIL", "pillow"), ("numpy", "numpy"),
          ("arabic_reshaper", "arabic-reshaper"), ("bidi", "python-bidi"), ("qrcode", "qrcode")]
if sys.platform == "win32":
    NEEDED.append(("tzdata", "tzdata"))

PIP_LINE = "python -m pip install customtkinter pillow numpy arabic-reshaper python-bidi qrcode tzdata"


def say(text):
    # نطبع رسالة، وما نوقف لو الطرفية ما تعرف العربي
    try:
        builtins.print(text)
    except Exception:
        pass


def missing_packages():
    missing = []
    for module_name, package in NEEDED:
        try:
            importlib.import_module(module_name)
        except ImportError:
            missing.append(package)
    return missing


def install_packages():
    # [AI] نثبت اللي ناقص بنفس بايثون اللي يشغّل الملف (sys.executable)
    missing = missing_packages()
    if not missing:
        return
    say("أول تشغيل: نثبت المكتبات " + " و ".join(missing) + " (دقيقة أو دقيقتين)...")
    pip = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check"]
    if subprocess.call(pip + missing) != 0:
        subprocess.call([sys.executable, "-m", "ensurepip", "--upgrade"])
        if subprocess.call(pip + missing) != 0:
            subprocess.call(pip + ["--user"] + missing)
    try:
        import site
        user_site = site.getusersitepackages()
        if user_site not in sys.path:
            sys.path.append(user_site)
    except Exception:
        pass
    importlib.invalidate_caches()


def stop_with(message):
    # نطلع رسالة واضحة ونوقف
    say("\n" + message + "\n")
    try:
        import tkinter
        from tkinter import messagebox
        box = tkinter.Tk()
        box.withdraw()
        messagebox.showerror("بوصلة", message)
        box.destroy()
    except Exception:
        pass
    sys.exit(1)


install_packages()
try:
    import customtkinter as ctk
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    stop_with("ما قدرنا نثبت المكتبات. اكتبي هذا السطر في الطرفية واضغطي Enter، وبعدها شغّلي الملف من جديد:\n"
              + PIP_LINE)

try:
    import qrcode
except ImportError:
    qrcode = None
try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None


# ==================================================
#   [AI] ملفات الموقع: الصور والخطوط وبيانات الأطلس
#   تنزل من رابط الموقع أول مرة إلى مجلد bosla_files جنب هذا الملف.
#   (ولو الملف داخل مجلد Bosla الكامل، يقرأها من المجلد على طول)
# ==================================================

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://totti-art.github.io/bosla/"

SITE_FILES = [
    'app/assets/bosla.ico',
    'app/assets/logo.png',
    'app/data/atlas.json',
    'app/data/content.json',
    'app/fonts/Amiri-Bold.ttf',
    'app/fonts/IBMPlexSansArabic-Bold.ttf',
    'app/fonts/IBMPlexSansArabic-Regular.ttf',
    'app/site_index.html',
    'clouds.webp',
    'earth.webp',
    'flowchart.jpg',
    'hill.webp',
    'ids.png',
    'logo-full.webp',
    'logo-mark.webp',
    'ph/azhar-0.webp',
    'ph/azhar-1.webp',
    'ph/azhar-2.webp',
    'ph/berkeley-0.webp',
    'ph/berkeley-1.webp',
    'ph/berkeley-2.webp',
    'ph/bocconi-0.webp',
    'ph/bocconi-1.webp',
    'ph/bocconi-2.webp',
    'ph/c_abha-0.webp',
    'ph/c_balt-0.webp',
    'ph/c_bay-0.webp',
    'ph/c_boston-0.webp',
    'ph/c_buraydah-0.webp',
    'ph/c_cairo-0.webp',
    'ph/c_cambridge-0.webp',
    'ph/c_dammam-0.webp',
    'ph/c_dhahran-0.webp',
    'ph/c_edi-0.webp',
    'ph/c_fez-0.webp',
    'ph/c_font-0.webp',
    'ph/c_jazan-0.webp',
    'ph/c_jazan-1.webp',
    'ph/c_jeddah-0.webp',
    'ph/c_london-0.webp',
    'ph/c_madinah-0.webp',
    'ph/c_makkah-0.webp',
    'ph/c_milan-0.webp',
    'ph/c_nh-0.webp',
    'ph/c_ny-0.webp',
    'ph/c_oxford-0.webp',
    'ph/c_phil-0.webp',
    'ph/c_pitt-0.webp',
    'ph/c_riyadh-0.webp',
    'ph/c_sg-0.webp',
    'ph/c_sthlm-0.webp',
    'ph/c_thuwal-0.webp',
    'ph/c_zurich-0.webp',
    'ph/cambridge-0.webp',
    'ph/cambridge-1.webp',
    'ph/cambridge-2.webp',
    'ph/cmu-0.webp',
    'ph/cmu-1.webp',
    'ph/cmu-2.webp',
    'ph/columbia-0.webp',
    'ph/columbia-1.webp',
    'ph/edinburgh-0.webp',
    'ph/edinburgh-1.webp',
    'ph/eth-0.webp',
    'ph/eth-1.webp',
    'ph/harvard-0.webp',
    'ph/harvard-1.webp',
    'ph/harvard-2.webp',
    'ph/iau-0.webp',
    'ph/iau-1.webp',
    'ph/imperial-0.webp',
    'ph/imperial-1.webp',
    'ph/imperial-2.webp',
    'ph/insead-0.webp',
    'ph/iu-0.webp',
    'ph/iu-1.webp',
    'ph/iu-2.webp',
    'ph/jhu-0.webp',
    'ph/jhu-1.webp',
    'ph/jhu-2.webp',
    'ph/kau-0.webp',
    'ph/kaust-0.webp',
    'ph/kaust-1.webp',
    'ph/kfupm-0.webp',
    'ph/kfupm-1.webp',
    'ph/kfupm-2.webp',
    'ph/ki-0.webp',
    'ph/ki-1.webp',
    'ph/ki-2.webp',
    'ph/kku-0.webp',
    'ph/ksu-0.webp',
    'ph/ksu-1.webp',
    'ph/lbs-0.webp',
    'ph/lbs-1.webp',
    'ph/lbs-2.webp',
    'ph/mit-0.webp',
    'ph/mit-1.webp',
    'ph/mit-2.webp',
    'ph/ntu-0.webp',
    'ph/ntu-1.webp',
    'ph/ntu-2.webp',
    'ph/nus-0.webp',
    'ph/nus-1.webp',
    'ph/nus-2.webp',
    'ph/nyu-0.webp',
    'ph/nyu-1.webp',
    'ph/nyu-2.webp',
    'ph/oxford-0.webp',
    'ph/oxford-1.webp',
    'ph/oxford-2.webp',
    'ph/pnu-0.webp',
    'ph/qarawiyyin-0.webp',
    'ph/qarawiyyin-1.webp',
    'ph/qarawiyyin-2.webp',
    'ph/stanford-0.webp',
    'ph/stanford-1.webp',
    'ph/stanford-2.webp',
    'ph/ucl-0.webp',
    'ph/ucl-1.webp',
    'ph/ucsf-0.webp',
    'ph/ucsf-1.webp',
    'ph/upenn-0.webp',
    'ph/upenn-1.webp',
    'ph/uqu-0.webp',
    'ph/yale-0.webp',
    'ph/yale-1.webp',
    'ph/yale-2.webp',
    'pin.webp',
    'ship.webp',
    'wave-far.webp',
    'wave-front.webp',
    'wave-mid.webp',
]


def local_path(base, name):
    # وين ينحفظ كل ملف عندك
    if name == "app/site_index.html":
        return os.path.join(base, "site", "index.html")
    if name.startswith("app/"):
        return os.path.join(base, *name[4:].split("/"))
    return os.path.join(base, "site", *name.split("/"))


def has_all_files(base):
    return all(os.path.isfile(local_path(base, name)) for name in SITE_FILES)


def download_one(base, name):
    target = local_path(base, name)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with urllib.request.urlopen(SITE_URL + quote(name), timeout=60) as reply:
        data = reply.read()
    with open(target + ".part", "wb") as f:
        f.write(data)
    os.replace(target + ".part", target)
    return name


def get_site_files():
    if has_all_files(HERE):
        return HERE
    base = os.path.join(HERE, "bosla_files")
    todo = [name for name in SITE_FILES if not os.path.isfile(local_path(base, name))]
    if not todo:
        return base
    if not SITE_URL:
        stop_with("ملفات الموقع مو موجودة. خلي هذا الملف داخل مجلد Bosla مع مجلدات site و data و fonts و assets.")
    say("ننزّل صور الموقع وبياناته من " + SITE_URL + " (" + str(len(todo)) + " ملف)...")
    done, failed = 0, []
    with ThreadPoolExecutor(6) as pool:
        jobs = {pool.submit(download_one, base, name): name for name in todo}
        for job in jobs:
            try:
                job.result()
                done += 1
                if done % 20 == 0 or done == len(todo):
                    say("  نزل " + str(done) + " من " + str(len(todo)))
            except Exception as error:
                failed.append(jobs[job] + ": " + str(error))
    if failed:
        stop_with("ما قدرنا ننزّل ملفات الموقع. تأكدي إن الإنترنت شغال وشغّلي الملف مرة ثانية.\n"
                  + "\n".join(failed[:3]))
    return base


BASE = get_site_files()


# ==================================================
#   1) البيانات المشتركة
# ==================================================

# قاموس نقاط المسارات التخصصية: كل مسار يبدأ من صفر
scores = {
    "علوم الحاسب والهندسة": 0,
    "الصحة والحياة": 0,
    "إدارة الأعمال": 0,
    "الشرعي": 0
}

# قائمة الأسئلة: كل سؤال قاموس فيه
#   text    : نص السؤال
#   options : الخيارات الأربعة
#   tracks  : المسار اللي يرجع له كل خيار (بنفس ترتيب الخيارات)
questions = [
    # --- أسئلة تولين ---  [AI] ساعد في صياغتها
    {
        "text": "وش أكثر شي يمتعك وقت الفراغ؟",
        "options": ["أصمم أو أبرمج شي جديد",
                    "أقرأ عن جسم الإنسان والصحة",
                    "أخطط لمشروع صغير أو أبيع شي",
                    "أقرأ في السيرة والتفسير"],
        "tracks": ["علوم الحاسب والهندسة", "الصحة والحياة",
                   "إدارة الأعمال", "الشرعي"]
    },
    {
        "text": "أي نادي مدرسي يناسبك أكثر؟",
        "options": ["نادي ريادة الأعمال",
                    "نادي الروبوت والبرمجة",
                    "نادي حفظ القرآن",
                    "نادي الإسعافات الأولية"],
        "tracks": ["إدارة الأعمال", "علوم الحاسب والهندسة",
                   "الشرعي", "الصحة والحياة"]
    },
    # --- أسئلة لجين ---  كتبتها: لجين
    {
        "text": "أي بيئة عمل تتخيل نفسك فيها مستقبلًا؟",
        "options": ["شركة أو مؤسسة خاصة",
                    "مركز تعليمي أو جهة تهتم بالعلوم الشرعية",
                    "شركة تقنية أو مختبر ابتكار",
                    "مستشفى أو مركز صحي"],
        "tracks": ["إدارة الأعمال", "الشرعي",
                   "علوم الحاسب والهندسة", "الصحة والحياة"]
    },
    {
        "text": "ما الإنجاز الذي يجعلك تشعر بالفخر؟",
        "options": ["تعليم الآخرين أمور دينهم ونشر المعرفة",
                    "ابتكار تطبيق أو جهاز يحل مشكلة",
                    "المساهمة في تحسين صحة الآخرين",
                    "إنشاء مشروع ناجح وتحقيق أهدافه"],
        "tracks": ["الشرعي", "علوم الحاسب والهندسة",
                   "الصحة والحياة", "إدارة الأعمال"]
    },
    # --- أسئلة وجود ---  كتبتها: وجود
    {
        "text": "لو طلبوا منك تشارك في فعالية بالمدرسة، وش تختار؟",
        "options": ["ركن التوعية الصحية",
                    "مسابقة المعلومات الدينية",
                    "تصميم لعبة أو موقع للفعالية",
                    "تنظيم الميزانية والتسويق"],
        "tracks": ["الصحة والحياة", "الشرعي",
                   "علوم الحاسب والهندسة", "إدارة الأعمال"]
    },
    {
        "text": "أي مادة تحمسك أكثر؟",
        "options": ["الفقه والحديث",
                    "الإدارة والاقتصاد",
                    "الأحياء",
                    "التقنية الرقمية"],
        "tracks": ["الشرعي", "إدارة الأعمال",
                   "الصحة والحياة", "علوم الحاسب والهندسة"]
    },
    # --- أسئلة الين ---  كتبتها: الين
    {
        "text": "أكثر موضوع تحب تقرأ أو تشوف عنه مقاطع؟",
        "options": [
            "كيف تشتغل التطبيقات والألعاب والذكاء الاصطناعي",
            "كيف نبدأ مشروع ناجح ونزيد الأرباح",
            "قصص الصحابة والأحكام الشرعية والسيرة",
            "أمراض شائعة وكيف نحافظ على صحتنا ولياقتنا"
        ],
        "tracks": [
            "علوم الحاسب والهندسة",
            "إدارة الأعمال",
            "الشرعي",
            "الصحة والحياة"
        ]
    },
    {
        "text": "لو طُلب منك تقدم فكرة في نشاط مدرسي، وش تختار؟",
        "options": [
            "فقرة توعوية عن العادات الصحية والغذاء",
            "تنظيم ميزانية فعالية وتسويقها للطلاب",
            "تصميم موقع أو أداة تخدم الطلاب",
            "إلقاء كلمة أو مسابقة عن القيم والأخلاق"
        ],
        "tracks": [
            "الصحة والحياة",
            "إدارة الأعمال",
            "علوم الحاسب والهندسة",
            "الشرعي"
        ]
    },
]


# ==================================================
#   2) برنامج بوصلة: دوال البنات الثمان
#   نفس البرنامج النصي، والموقع يستخدم هذي الدوال نفسها
# ==================================================

# ---------- دوال تولين ----------

# المسؤولة: تولين
# [AI] كتب الكود بطلب من تولين
# ترحب بالمستخدم وتطلب اسمه وترجعه
def show_welcome():
    print("=" * 45)
    print("          ★  بوصلة | Bosla  ★")
    print("      بوصلة ما تختار عنك.. تدلّك")
    print("=" * 45)

    name = input("وش اسمك؟ ")
    # إذا ضغط Enter بدون ما يكتب شي، نطلب الاسم مرة ثانية
    while name == "":
        name = input("اكتب اسمك لو سمحت: ")

    print("هلا والله يا", name)
    return name


# المسؤولة: تولين
# [AI] كتب الكود بطلب من تولين
# القائمة الرئيسية: تربط كل دوال الفريق ببعض
def main():
    user_name = show_welcome()
    running = True

    while running:
        print()
        print("-" * 45)
        print("القائمة الرئيسية:")
        print("1) ابدأ اختبار المسار")
        print("2) تعرف على المسارات")
        print("3) خروج")
        choice = input("اختر رقم: ")

        if choice == "1":
            # نرجع النقاط صفر قبل كل اختبار جديد
            for track in scores:
                scores[track] = 0

            run_test(questions, scores)
            best_track = find_best_track(scores)
            show_results(scores, user_name)
            print()
            print("المسار الأنسب لك:", best_track)
            track_tips(best_track)
            print()
            print("ملاحظة: النتيجة استرشادية، استشر المرشد الطلابي قبل ما تقرر.")

        elif choice == "2":
            # نعرض نصائح كل المسارات
            for track in scores:
                track_tips(track)
            track_tips("المسار العام")

        elif choice == "3":
            print("شكرًا لاستخدامك بوصلة، الله يوفقك يا", user_name)
            running = False

        else:
            print("اختيار غير صحيح، اكتب 1 أو 2 أو 3")


# ---------- دوال لجين ----------

# كتبتها: لجين
# [AI] بسّط حلقة ترقيم الخيارات وقت دمج الملفات
# تعرض السؤال وخياراته، وتتأكد إن الإجابة من 1 إلى 4 قبل ما تحولها لرقم
def ask_question(question):
    print()
    print(question["text"])

    # نعرض الخيارات الأربعة مرقمة من 1 إلى 4
    number = 1
    for option in question["options"]:
        print(number, "-", option)
        number += 1

    # نقرأ الإجابة كنص، ونتأكد إنها 1 أو 2 أو 3 أو 4 قبل ما نحولها لرقم
    answer = input("اختر 1 أو 2 أو 3 أو 4: ")
    while answer not in ["1", "2", "3", "4"]:
        answer = input("إجابة غير صحيحة، اكتب رقم من 1 إلى 4: ")

    # نرجع رقم الخيار من 0 إلى 3
    return int(answer) - 1


# كتبتها: لجين
# تمر على كل الأسئلة، ولكل سؤال تاخذ الإجابة وتضيف النقطة للمسار
def run_test(questions, scores):
    for question in questions:
        answer_index = ask_question(question)
        add_points(scores, question, answer_index)


# ---------- دوال وجود ----------

# المسؤولة: وجود
# [AI] كتب الكود لأن ملف وجود وصل فاضي، ووجود تشرحه في العرض
# تضيف نقطة للمسار اللي اختاره المستخدم
def add_points(scores, question, answer_index):
    # نعرف اسم المسار من قائمة tracks برقم الخيار
    track = question["tracks"][answer_index]
    scores[track] += 1


# المسؤولة: وجود
# [AI] كتب الكود لأن ملف وجود وصل فاضي، ووجود تشرحه في العرض
# تلقى أعلى مسار وثاني أعلى مسار، وإذا تقاربوا ترجع المسار العام
def find_best_track(scores):
    # الحلقة الأولى: نلقى أعلى مسار ونقاطه
    best_track = ""
    best_score = -1
    for track in scores:
        if scores[track] > best_score:
            best_score = scores[track]
            best_track = track

    # الحلقة الثانية: نلقى ثاني أعلى نقاط، ونتجاهل أعلى مسار
    second_score = -1
    for track in scores:
        if track != best_track and scores[track] > second_score:
            second_score = scores[track]

    # إذا الفرق نقطة أو أقل يعني المسارين متقاربين، فننصح بالمسار العام
    if best_score - second_score <= 1:
        return "المسار العام"
    else:
        return best_track


# ---------- دوال الين ----------

# كتبتها: الين
# [AI] رتّب طريقة الطباعة وقت دمج الملفات
# تحسب نسبة كل مسار وتطبعها مع شريط يوضح النسبة
def show_results(scores, user_name):
    # total = مجموع النقاط كلها (يساوي عدد الأسئلة اللي جاوبها المستخدم)
    total_points = 0
    for track in scores:
        total_points += scores[track]

    print()
    print("=" * 45)
    print("نتائج اختبار بوصلة لـ", user_name)
    print("=" * 45)

    for track in scores:
        points = scores[track]
        # إذا ما فيه نقاط نخلي النسبة صفر عشان ما نقسم على صفر
        if total_points > 0:
            percentage = (points / total_points) * 100
        else:
            percentage = 0.0

        # كل 10% = مربع واحد في الشريط
        bar_length = int(percentage // 10)
        bar = "█" * bar_length
        print(track, ":", percentage, "%", bar)


# كتبتها: الين
# تطبع أبرز مواد المسار وأمثلة على تخصصاته، ومعها المسار العام
def track_tips(track):
    print()
    print("-" * 45)
    if track == "علوم الحاسب والهندسة":
        print("المسار: علوم الحاسب والهندسة")
        print("أبرز المواد: البرمجة، علوم الهندسة، الرياضيات، الفيزياء، التقنية الرقمية.")
        print("أمثلة على تخصصات بعد الثانوية: علوم الحاسب، هندسة البرمجيات، الأمن السيبراني، الذكاء الاصطناعي، الهندسة.")
    elif track == "الصحة والحياة":
        print("المسار: الصحة والحياة")
        print("أبرز المواد: الأحياء، الكيمياء، العلوم الصحية، مبادئ الصحة.")
        print("أمثلة على تخصصات بعد الثانوية: الطب، طب الأسنان، الصيدلة، التمريض، المختبرات الطبية.")
    elif track == "إدارة الأعمال":
        print("المسار: إدارة الأعمال")
        print("أبرز المواد: مبادئ الإدارة، الاقتصاد، المحاسبة، المالية، الريادة.")
        print("أمثلة على تخصصات بعد الثانوية: إدارة الأعمال، المحاسبة، المالية، التسويق، نظم المعلومات الإدارية.")
    elif track == "الشرعي":
        print("المسار: الشرعي")
        print("أبرز المواد: التفسير، الحديث، الفقه، العقيدة، البلاغة والنحو.")
        print("أمثلة على تخصصات بعد الثانوية: الشريعة، أصول الدين، القضاء، الدراسات الإسلامية، القانون.")
    elif track == "المسار العام":
        print("المسار: العام")
        print("أبرز المواد: مزيج متوازن من المواد العلمية والشرعية والإنسانية والمهارية.")
        print("أمثلة على تخصصات بعد الثانوية: يتيح التقديم على مختلف التخصصات الجامعية وفق شروط كل جامعة.")
    else:
        print("المسار غير معروف.")


# ==================================================
#   3) [AI] تشغيل البرنامج داخل الموقع
#   كل هذا القسم كتبه الذكاء الاصطناعي.
#   الفكرة: لما يشتغل برنامج البنات من صفحة "برنامج بايثون"، كل print يروح
#   للطرفية اللي في الموقع، وكل input ينتظر الإجابة اللي تنكتب في الموقع.
#   وبرّا الموقع (في النافذة أو أي مكان ثاني)، print و input يشتغلون عادي.
# ==================================================

GENERAL = "المسار العام"

# أسماء دوال البنات: الموقع يلوّن الدالة اللي تشتغل الحين
TRACKED = ["show_welcome", "main", "ask_question", "run_test",
           "add_points", "find_best_track", "show_results", "track_tips"]

real_print = builtins.print
real_input = builtins.input

SESSIONS = {}          # كل تشغيل للبرنامج من الموقع له رقم
SESSION_OF_THREAD = {}  # كل تشغيل يمشي في خيط (thread) لحاله
CAPTURES = {}          # لما نبي نجمع اللي تطبعه دالة بدل ما ينطبع


class StopProgram(Exception):
    """نرفعه عشان نوقف تشغيل قديم لما يبدأ تشغيل جديد"""


def print(*values, sep=" ", end="\n", file=None, flush=False):
    # [AI] نسخة من print: داخل الموقع تكتب في الطرفية، وبرّاه تطبع عادي
    me = threading.get_ident()
    text = sep.join(str(v) for v in values) + end
    if me in CAPTURES:
        CAPTURES[me].append(text)
        return
    session = SESSION_OF_THREAD.get(me)
    if session is None or file is not None:
        real_print(*values, sep=sep, end=end, file=file, flush=flush)
        return
    if session["stop"]:
        raise StopProgram()
    write_lines(session, text)


def input(prompt=""):
    # [AI] نسخة من input: داخل الموقع تنتظر الإجابة اللي تنكتب في الطرفية
    session = SESSION_OF_THREAD.get(threading.get_ident())
    if session is None:
        return real_input(prompt)
    if session["stop"]:
        raise StopProgram()
    with session["lock"]:
        text = str(prompt)
        if session["open"]:
            text = session["lines"].pop()["t"] + text
        line = {"t": text, "k": "prompt", "a": None, "f": current_function(session)}
        session["lines"].append(line)
        session["open"] = False
        session["waiting"] = True
        session["v"] += 1
    while True:
        if session["stop"]:
            raise StopProgram()
        try:
            answer = session["answers"].get(timeout=0.25)
            break
        except queue.Empty:
            pass
    with session["lock"]:
        line["a"] = answer
        session["waiting"] = False
        session["v"] += 1
    return answer


def write_lines(session, text):
    # [AI] نقسم النص على الأسطر، والسطر اللي ما خلص (end="") يكمل بعدين
    with session["lock"]:
        parts = text.split("\n")
        for k in range(len(parts)):
            part = parts[k]
            is_last = k == len(parts) - 1
            if is_last and part == "":
                break
            if session["open"]:
                session["lines"][-1]["t"] += part
            else:
                session["lines"].append({"t": part, "k": "out", "a": None,
                                         "f": current_function(session)})
            session["open"] = is_last
        session["v"] += 1


def current_function(session):
    if session["stack"]:
        return session["stack"][-1]
    return ""


def make_tracer(session):
    # [AI] يراقب وش الدالة اللي تشتغل الحين من دوال البنات
    def inside(frame, event, arg):
        if event == "return" and session["stack"]:
            session["stack"].pop()
        return inside

    def tracer(frame, event, arg):
        if event == "call" and frame.f_code.co_name in TRACKED and frame.f_globals is globals():
            session["stack"].append(frame.f_code.co_name + "()")
            return inside
        return None
    return tracer


def run_program(session):
    # [AI] يشغّل برنامج البنات نفسه (main) داخل الموقع
    SESSION_OF_THREAD[threading.get_ident()] = session
    sys.settrace(make_tracer(session))
    try:
        main()
        print()
        print("[انتهى تشغيل البرنامج]")
    except StopProgram:
        pass
    except Exception as error:
        write_lines(session, "صار خطأ: " + str(error) + "\n")
    finally:
        sys.settrace(None)
        with session["lock"]:
            session["done"] = True
            session["v"] += 1
        SESSION_OF_THREAD.pop(threading.get_ident(), None)


def start_session():
    # [AI] نوقف أي تشغيل قديم ونبدأ واحد جديد
    for old in list(SESSIONS.values()):
        old["stop"] = True
    SESSIONS.clear()
    session_id = str(time.time_ns())
    session = {"id": session_id, "lines": [], "v": 0, "waiting": False, "done": False,
               "stop": False, "open": False, "stack": [], "answers": queue.Queue(),
               "lock": threading.Lock()}
    SESSIONS[session_id] = session
    worker = threading.Thread(target=run_program, args=(session,), daemon=True)
    worker.start()
    return session_id


def session_snapshot(session):
    with session["lock"]:
        lines = []
        for line in session["lines"]:
            lines.append(dict(line))
        return {"v": session["v"], "lines": lines,
                "waiting": session["waiting"], "done": session["done"]}


def capture(function, *args):
    # [AI] يشغّل دالة ويجمع اللي تطبعه في قائمة أسطر بدل ما ينطبع
    me = threading.get_ident()
    CAPTURES[me] = []
    try:
        function(*args)
    finally:
        printed = "".join(CAPTURES.pop(me))
    return printed.split("\n")


# ==================================================
#   4) [AI] حساب النتيجة وسجل المعرض
#   الموقع ما يحسب شي لحاله: يرسل الإجابات لبايثون، وبايثون يحسب بدوال البنات
# ==================================================

LOG_FILE = os.path.join(HERE, "bosla_log.json")
LOG_LOCK = threading.Lock()
TRIP_NEWS = queue.Queue()   # [AI] كل رحلة جديدة من الموقع توصل للنافذة من هنا


def page_data():
    # [AI] البيانات اللي يحتاجها الموقع: الأسئلة، ونصائح المسارات من دالة الين track_tips
    tips = {}
    for track in list(scores) + [GENERAL]:
        subjects = ""
        majors = ""
        for line in capture(track_tips, track):
            if line.startswith("أبرز المواد: "):
                subjects = line[len("أبرز المواد: "):]
            if line.startswith("أمثلة على تخصصات بعد الثانوية: "):
                majors = line[len("أمثلة على تخصصات بعد الثانوية: "):]
        tips[track] = [subjects, majors]
    return {"tracks": list(scores), "general": GENERAL,
            "questions": questions, "tips": tips}


def top_two(trip_scores):
    # [AI] أعلى مسار وثاني أعلى مسار مع نقاطهم، عشان شرح "كيف قررت بوصلة؟"
    top = ""
    hi = -1
    for track in trip_scores:
        if trip_scores[track] > hi:
            hi = trip_scores[track]
            top = track
    second = ""
    lo = -1
    for track in trip_scores:
        if track != top and trip_scores[track] > lo:
            lo = trip_scores[track]
            second = track
    return top, hi, second, lo


def compute_result(answers, name):
    # [AI] نحسب نتيجة رحلة الموقع بدوال البنات نفسها
    trip_scores = {}
    for track in scores:
        trip_scores[track] = 0
    for k in range(len(questions)):
        add_points(trip_scores, questions[k], answers[k])     # دالة وجود
    best = find_best_track(trip_scores)                         # دالة وجود
    percents = []
    for line in capture(show_results, trip_scores, name):      # دالة الين
        if " : " in line and " %" in line:
            track, rest = line.split(" : ", 1)
            percents.append({"t": track, "p": float(rest.split(" %")[0])})
    top, hi, second, lo = top_two(trip_scores)
    return {"scores": trip_scores, "best": best, "top": top, "hi": hi,
            "second": second, "lo": lo, "percents": percents}


def load_log():
    try:
        with open(LOG_FILE, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    data.setdefault("total", 0)
    data.setdefault("by", {})
    data.setdefault("last", None)
    data.setdefault("log", [])
    return data


def save_log(data):
    temp = LOG_FILE + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(temp, LOG_FILE)


def record_trip(name, answers, result, notify=True):
    # [AI] نسجل الرحلة في سجل المعرض: العدد، وكل مسار كم مرة، وآخر رحلة،
    # وتفاصيل كل رحلة للوحة المرشدة (الإجابات وأعلى مسارين والفرق بينهم)
    best = result["best"]
    with LOG_LOCK:
        data = load_log()
        data["total"] += 1
        data["by"][best] = data["by"].get(best, 0) + 1
        data["last"] = {"name": name, "track": best,
                        "at": datetime.now().isoformat(timespec="seconds")}
        trip_id = int(time.time() * 1000)
        data["log"].append({"n": name, "a": answers, "b": best,
                            "t": result["top"], "s": result["second"],
                            "d": result["hi"] - result["lo"],
                            "at": trip_id})
        data["log"] = data["log"][-300:]
        try:
            save_log(data)
        except OSError:
            pass
    if notify:
        TRIP_NEWS.put({"name": name, "track": best})   # نخبر النافذة برحلة الموقع الجديدة
    return trip_id


def amend_trip(trip_id, change):
    # [AI] نعدّل رحلة مسجلة: نتيجة سؤال الحسم، أو حلم الطالبة في القارورة
    with LOG_LOCK:
        data = load_log()
        for trip in data["log"]:
            if trip.get("at") != trip_id:
                continue
            new_best = change.get("b")
            if new_best in scores and new_best != trip["b"]:
                old_best = trip["b"]
                data["by"][old_best] = max(0, data["by"].get(old_best, 1) - 1)
                data["by"][new_best] = data["by"].get(new_best, 0) + 1
                trip["b"] = new_best
                trip["tb"] = 1
                if data["last"] and data["last"].get("name") == trip["n"]:
                    data["last"]["track"] = new_best
            dream = str(change.get("dr") or "").strip()
            if dream:
                trip["dr"] = dream[:80]
            break
        try:
            save_log(data)
        except OSError:
            pass


def book_key(name, code):
    # [AI] مفتاح دفتر القبطان: الاسم مع بصمة للرمز (ما نحفظ الرمز نفسه)
    name = " ".join(str(name).split())
    secret = hashlib.sha256((str(code) + "|" + name).encode("utf-8")).hexdigest()[:16]
    return name + "|" + secret


def book_action(data_in):
    # [AI] دفتر القبطان: نحفظ رحلات الطالبة باسمها ورمزها، ونرجعها لها
    name = str(data_in.get("name") or "").strip()[:30]
    code = str(data_in.get("code") or "")
    if not name or len(code) != 4 or not code.isdigit():
        return {"error": "الاسم والرمز مطلوبين"}
    key = book_key(name, code)
    with LOG_LOCK:
        data = load_log()
        book = data.setdefault("book", {})
        trips = book.get(key, [])
        if data_in.get("op") == "add":
            trip = data_in.get("trip") or {}
            clean = {}
            for field in ["at", "b", "t", "s", "d", "p", "tb"]:
                if field in trip:
                    clean[field] = trip[field]
            if clean.get("b") in scores or clean.get("b") == GENERAL:
                trips.append(clean)
                book[key] = trips[-40:]
                try:
                    save_log(data)
                except OSError:
                    pass
        return {"trips": book.get(key, [])}


def lan_address():
    # [AI] عنوان الجهاز على شبكة المعرض، عشان الجوالات تفتح الموقع
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        probe.connect(("10.255.255.255", 1))
        address = probe.getsockname()[0]
        probe.close()
        return address
    except OSError:
        try:
            return socket.gethostbyname(socket.gethostname())
        except OSError:
            return ""


LAN_URL = ""


def reset_log():
    with LOG_LOCK:
        try:
            book = load_log().get("book", {})
            save_log({"total": 0, "by": {}, "last": None, "log": [], "book": book})
        except OSError:
            pass


# ==================================================
#   5) [AI] خادم الموقع
#   بايثون يفتح "موقع صغير" على الجهاز نفسه، والمتصفح يطلب منه الصفحة والصور،
#   ويرسل له الإجابات ويستقبل النتيجة.
#   صفحة الموقع وصوره ملفات عادية في مجلد site (ينزل من رابط الموقع أول تشغيل).
# ==================================================

SITE_DIR = os.path.join(BASE, "site")

TYPES = {".html": "text/html; charset=utf-8", ".webp": "image/webp",
         ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
         ".svg": "image/svg+xml", ".ico": "image/x-icon",
         ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8"}

# حالة الموقع: شغال أو لا، ورابطه على الجهاز، ورابط الجوالات
SERVER = {"httpd": None, "local": "", "lan": "", "network": False}


def site_file(path):
    # [AI] نرجع مكان الملف المطلوب داخل مجلد site بس، وما نسمح بالطلوع برّاه
    name = os.path.normpath(unquote(path).lstrip("/"))
    if name.startswith("..") or os.path.isabs(name):
        return None
    full = os.path.abspath(os.path.join(SITE_DIR, name))
    try:
        inside = os.path.commonpath([full, os.path.abspath(SITE_DIR)]) == os.path.abspath(SITE_DIR)
    except ValueError:
        inside = False
    if inside and os.path.isfile(full):
        return full
    return None


def site_page():
    # [AI] نقرأ صفحة الموقع، ونحط فيها أسئلة البنات ونصائح الين من بايثون
    with open(os.path.join(SITE_DIR, "index.html"), encoding="utf-8") as f:
        page = f.read()
    return page.replace("__BOSLA_DATA__", json.dumps(page_data(), ensure_ascii=False))


class BoslaHandler(BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        pass  # ما نطبع كل طلب

    def send_bytes(self, body, kind, code=200, cache=False):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "max-age=3600" if cache else "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, data, code=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_bytes(body, "application/json; charset=utf-8", code)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            data = json.loads(raw.decode("utf-8") or "{}")
        except ValueError:
            data = {}
        if not isinstance(data, dict):
            data = {}
        return data

    def do_GET(self):
        url = urlparse(self.path)
        path = url.path
        if path in ["/", "/index.html"]:
            try:
                page = site_page()
            except OSError:
                self.send_bytes("ملفات الموقع ما نزلت، شغّلي البرنامج والإنترنت شغال".encode("utf-8"),
                                "text/plain; charset=utf-8", 404)
                return
            self.send_bytes(page.encode("utf-8"), "text/html; charset=utf-8")
        elif path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        elif path == "/api/stats":
            with LOG_LOCK:
                stats = load_log()
            stats.pop("book", None)
            self.send_json(stats)
        elif path == "/api/info":
            self.send_json({"lan": LAN_URL})
        elif path == "/api/sim/poll":
            session_id = parse_qs(url.query).get("id", [""])[0]
            session = SESSIONS.get(session_id)
            if session is None:
                self.send_json({"v": -2, "lines": [], "waiting": False, "done": True})
            else:
                self.send_json(session_snapshot(session))
        else:
            full = site_file(path)
            kind = TYPES.get(os.path.splitext(path)[1].lower())
            if full is None or kind is None:
                self.send_bytes("مو موجود".encode("utf-8"), "text/plain; charset=utf-8", 404)
                return
            with open(full, "rb") as f:
                self.send_bytes(f.read(), kind, cache=True)

    def do_POST(self):
        path = urlparse(self.path).path
        data = self.read_json()
        if path == "/api/result":
            answers = data.get("answers")
            ok = isinstance(answers, list) and len(answers) == len(questions)
            if ok:
                for answer in answers:
                    if answer not in [0, 1, 2, 3]:
                        ok = False
            if not ok:
                self.send_json({"error": "الإجابات لازم تكون 8 أرقام من 0 إلى 3"}, 400)
                return
            name = str(data.get("name") or "زائرة")[:30]
            result = compute_result(answers, name)
            if not data.get("demo"):
                result["id"] = record_trip(name, answers, result)
            self.send_json(result)
        elif path == "/api/amend":
            amend_trip(data.get("id"), data)
            self.send_json({"ok": True})
        elif path == "/api/book":
            self.send_json(book_action(data))
        elif path == "/api/stats/reset":
            reset_log()
            self.send_json({"ok": True})
        elif path == "/api/sim/start":
            self.send_json({"id": start_session()})
        elif path == "/api/sim/input":
            session = SESSIONS.get(str(data.get("id")))
            if session is not None:
                session["answers"].put(str(data.get("text", "")))
            self.send_json({"ok": session is not None})
        elif path == "/api/sim/stop":
            session = SESSIONS.pop(str(data.get("id")), None)
            if session is not None:
                session["stop"] = True
            self.send_json({"ok": True})
        else:
            self.send_json({"error": "مو موجود"}, 404)


def start_server(network):
    # [AI] نشغّل الموقع في خيط بالخلفية، عشان النافذة تبقى شغالة وما تعلّق
    # وضع المعرض (network=True): الجوالات على نفس الشبكة تقدر تفتح الموقع وتجاوب
    global LAN_URL
    stop_server()
    if not os.path.isfile(os.path.join(SITE_DIR, "index.html")):
        return False
    host = "0.0.0.0" if network else "127.0.0.1"
    httpd = None
    for port in [8765, 8766, 8767, 0]:
        try:
            httpd = ThreadingHTTPServer((host, port), BoslaHandler)
            break
        except OSError:
            httpd = None
    if httpd is None:
        return False
    port = str(httpd.server_port)
    LAN_URL = ""
    if network:
        address = lan_address()
        if address and not address.startswith("127."):
            LAN_URL = "http://" + address + ":" + port + "/"
    worker = threading.Thread(target=httpd.serve_forever, daemon=True)
    worker.start()
    SERVER["httpd"] = httpd
    SERVER["local"] = "http://127.0.0.1:" + port + "/"
    SERVER["lan"] = LAN_URL
    SERVER["network"] = network
    return True


def stop_server():
    # [AI] نوقف الموقع لو كان شغال
    httpd = SERVER["httpd"]
    if httpd is not None:
        httpd.shutdown()
        httpd.server_close()
    SERVER["httpd"] = None
    SERVER["local"] = ""
    SERVER["lan"] = ""
    SERVER["network"] = False


# ==================================================
#   6) [AI] الكرة الأرضية في نافذة الأطلس
#   بوصلة | Bosla: الكرة الأرضية في نافذة الأطلس
#   [AI] كل هذا الملف كتبه الذكاء الاصطناعي (Claude) بطلب تولين.
#   نرسم الكرة ببايثون نفسه: لكل نقطة في الصورة نحسب وين تلمس الكرة،
#   ونحولها لخط عرض وخط طول، ونجيب لونها من خريطة الأرض (earth.webp).
#   نفس طريقة الموقع: إضاءة الشمس، ولمعة البحر، وهالة الغلاف الجوي، والسحب،
#   وتلوين الدول اللي فيها الجامعات (من ids.png: كل دولة لها رقم).
#   المكتبات: numpy للحساب السريع على كل النقاط مرة وحدة، و PIL للصور.
# ==================================================

D2R = math.pi / 180
FOV = 40 * D2R          # زاوية الكاميرا مثل الموقع
ZMIN, ZMAX = 1.45, 5.0  # أقرب وأبعد مسافة للكاميرا (بأنصاف قطر الأرض)
LIGHT = np.array([-0.45, 0.5, 0.78]) / np.linalg.norm([-0.45, 0.5, 0.78])
SPACE = np.array([30, 43, 35], dtype=np.float32)       # لون الفضاء (أخضر غامق من الهوية)
AIR = np.array([0.45, 0.68, 0.9], dtype=np.float32)    # لون الغلاف الجوي


def rotation(lat, lon, roll):
    # مصفوفة تدوير مثل الموقع: الكاميرا تطالع خط العرض lat وخط الطول lon
    a, b, c = -lon * D2R, lat * D2R, roll * D2R
    ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return rz @ rx @ ry


def ll_to_vec(lat, lon):
    la, lo = lat * D2R, lon * D2R
    return np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])


class Globe:

    def __init__(self, folder):
        earth = Image.open(os.path.join(folder, "earth.webp")).convert("RGB")
        # ثلاث نسخ من خريطة الأرض: صغيرة للبعيد وكبيرة لما نقرّب، عشان تبقى ناعمة
        self.levels = []
        for width in [1024, 2048, earth.width]:
            img = earth if width == earth.width else earth.resize((width, width // 2), Image.LANCZOS)
            self.levels.append(np.asarray(img, dtype=np.uint8))
        self.ids = np.asarray(Image.open(os.path.join(folder, "ids.png")).convert("L"), dtype=np.uint8)
        clouds = Image.open(os.path.join(folder, "clouds.webp")).convert("L")
        self.clouds = np.asarray(clouds, dtype=np.float32) / 255
        self.lut = np.zeros((256, 4), dtype=np.float32)   # لون كل دولة مضيئة
        self.lat, self.lon, self.dist, self.roll = 22.0, 42.0, 3.3, 0.0
        self.clouds_on = True
        self.cloud_shift = 0.0
        self.size = (0, 0)
        self.stars = None

    # ---------- الكاميرا ----------

    def focal(self, height):
        return (height / 2) / math.tan(FOV / 2)

    def radius_px(self, height):
        return self.focal(height) / math.sqrt(self.dist * self.dist - 1)

    def set_highlights(self, marks):
        # marks: {رقم الدولة: قوة اللون من 0 إلى 1}، بنفس لون الموقع الذهبي
        self.lut[:] = 0
        for index, weight in marks.items():
            self.lut[index + 1] = [236 / 255, 196 / 255, 128 / 255, (80 + 175 * weight) / 255]

    def project(self, lat, lon, width, height):
        # وين تطلع النقطة على الشاشة، وهل هي على الوجه اللي نشوفه
        p = rotation(self.lat, self.lon, self.roll) @ ll_to_vec(lat, lon)
        f = self.focal(height)
        z = self.dist - p[2]
        x = width / 2 + f * p[0] / z
        y = height / 2 - f * p[1] / z
        facing = p[2] - 1 / self.dist
        return x, y, facing > 0.02

    def pick(self, x, y, width, height):
        # عكس project: أي خط عرض وطول تحت الفأرة، أو None إذا برا الكرة
        f = self.focal(height)
        d = np.array([(x - width / 2) / f, -(y - height / 2) / f, -1.0])
        d /= np.linalg.norm(d)
        b = self.dist * d[2]
        disc = b * b - (self.dist * self.dist - 1)
        if disc < 0:
            return None
        t = -b - math.sqrt(disc)
        p = np.array([0, 0, self.dist]) + t * d
        w = rotation(self.lat, self.lon, self.roll).T @ p
        return math.degrees(math.asin(max(-1, min(1, w[1])))), math.degrees(math.atan2(w[0], w[2]))

    # ---------- الرسم ----------

    def _prepare(self, width, height):
        # اتجاه شعاع كل نقطة في الصورة، نحسبه مرة وحدة لكل مقاس
        f = self.focal(height)
        xs = (np.arange(width, dtype=np.float32) + 0.5 - width / 2) / f
        ys = -(np.arange(height, dtype=np.float32) + 0.5 - height / 2) / f
        gx, gy = np.meshgrid(xs, ys)
        norm = np.sqrt(gx * gx + gy * gy + 1)
        self.rays = np.stack([gx / norm, gy / norm, -1 / norm], axis=-1).astype(np.float32)
        rng = np.random.default_rng(7)
        sky = np.empty((height, width, 3), dtype=np.float32)
        sky[:] = SPACE
        for _ in range(int(width * height / 1400)):
            sx, sy = rng.integers(0, width), rng.integers(0, height)
            glow = 120 + rng.random() * 135
            sky[sy, sx] = [glow, glow * 0.97, glow * 0.9]
        self.stars = sky
        self.size = (width, height)

    def render(self, width, height, fast=False):
        # fast: نرسم بنص الدقة وقت السحب والطيران عشان تبقى الحركة ناعمة
        if fast:
            small = self.render(max(2, width // 2), max(2, height // 2))
            return small.resize((width, height), Image.BILINEAR)
        if self.size != (width, height):
            self._prepare(width, height)
        rays = self.rays
        dist = self.dist
        b = dist * rays[..., 2]
        disc = b * b - (dist * dist - 1)
        hit = disc >= 0
        out = self.stars.copy()

        # هالة الغلاف الجوي حول الكرة
        closest = np.sqrt(np.maximum(dist * dist - b * b, 0))
        halo = np.clip(1 - (closest - 1) / 0.09, 0, 1) ** 2 * (~hit)
        out += (AIR * 255 - out) * (halo[..., None] * 0.55)

        r = rays[hit]
        t = -b[hit] - np.sqrt(disc[hit])
        p = r * t[:, None]
        p[:, 2] += dist                      # النقطة على الكرة (من جهة الكاميرا)
        n = p
        v = -r                               # من النقطة للكاميرا
        rot = rotation(self.lat, self.lon, self.roll).astype(np.float32)
        w = n @ rot                          # النقطة في إحداثيات الأرض
        lat = np.arcsin(np.clip(w[:, 1], -1, 1))
        lon = np.arctan2(w[:, 0], w[:, 2])
        u = (lon / (2 * math.pi) + 0.5) % 1.0
        vv = np.clip(0.5 - lat / math.pi, 0, 0.999999)

        # نختار دقة الخريطة حسب حجم الكرة على الشاشة
        rad = self.radius_px(height)
        level = 0 if rad < 260 else (1 if rad < 520 else 2)
        tex = self.levels[level]
        th, tw = tex.shape[:2]
        c = tex[(vv * th).astype(np.int32), (u * tw).astype(np.int32) % tw].astype(np.float32) / 255

        # البحر: لونه أزرق أكثر من أحمر وأخضر
        diff = c[:, 2] - np.maximum(c[:, 0], c[:, 1])
        sea = np.clip((diff - 0.025) / 0.05, 0, 1)
        sea = sea * sea * (3 - 2 * sea)

        # الدول المضيئة
        ih, iw = self.ids.shape
        idx = self.ids[(vv * ih).astype(np.int32), (u * iw).astype(np.int32) % iw]
        tint = self.lut[idx]
        a = tint[:, 3] * (1 - sea)
        hc = tint[:, :3]
        c = c + (hc - c) * (a * 0.2)[:, None] + hc * (a * 0.05)[:, None]

        # الإضاءة ولمعة البحر وحافة الغلاف الجوي
        d = np.maximum(n @ LIGHT.astype(np.float32), 0)
        c *= (0.42 + 0.78 * d)[:, None]
        refl = 2 * (n @ LIGHT.astype(np.float32))[:, None] * n - LIGHT.astype(np.float32)
        spec = np.maximum(np.sum(refl * v, axis=1), 0) ** 38 * 0.32 * sea
        c += np.array([0.85, 0.9, 1.0], dtype=np.float32) * spec[:, None]
        nv = np.maximum(np.sum(n * v, axis=1), 0)
        fr = np.clip(1 - nv, 0, 1) ** 2.6
        c = c + (AIR - c) * (fr * 0.62)[:, None]

        # السحب
        if self.clouds_on:
            ch, cw = self.clouds.shape
            cu = (u + self.cloud_shift) % 1.0
            cl = self.clouds[(vv * ch).astype(np.int32), (cu * cw).astype(np.int32) % cw]
            far = min(1.0, max(0.25, (dist - 1.5) / 1.2))     # السحب تخف لما نقرّب
            alpha = cl * 0.75 * (1 - fr * 0.6) * far
            white = 0.98 * (0.45 + 0.6 * d)
            c = c + (white[:, None] - c) * alpha[:, None]

        out[hit] = np.clip(c, 0, 1) * 255
        return Image.fromarray(out.astype(np.uint8), "RGB")


def smooth(t):
    # بداية ونهاية هادية للحركة
    t = max(0.0, min(1.0, t))
    return t * t * t * (t * (t * 6 - 15) + 10)


def fly_path(start, end, t, bump=0.35):
    # نقطة في نص الطريق بين وضعين للكاميرا: (lat, lon, dist, roll)
    k = smooth(t)
    lat0, lon0, d0, r0 = start
    lat1, lon1, d1, r1 = end
    dlon = (lon1 - lon0 + 540) % 360 - 180          # أقصر طريق حول الأرض
    lift = math.sin(math.pi * k) * bump * max(d0, d1)
    dist = max(ZMIN, min(ZMAX, d0 + (d1 - d0) * k + lift))
    return lat0 + (lat1 - lat0) * k, lon0 + dlon * k, dist, r0 + (r1 - r0) * k


# ==================================================
#   7) [AI] نافذة البرنامج بكل صفحات الموقع (customtkinter)
# ==================================================

SITE = os.path.join(BASE, "site")


def load_json(name):
    with open(os.path.join(BASE, "data", name), encoding="utf-8") as f:
        return json.load(f)


DATA = load_json("atlas.json")       # بيانات الأطلس: الجامعات والمدن والتكاليف والرواتب
CONTENT = load_json("content.json")  # نصوص الموقع: الخطة، يوم في حياة، سؤال الحسم...
T = list(scores)                # المسارات الأربعة التخصصية
GEN = GENERAL
ALL = T + [GEN]
SHORT = CONTENT["SHORT"]
TCOL = CONTENT["TCOL"]
PLAN = CONTENT["PLAN"]
DAY = CONTENT["DAY"]
TIEQ = CONTENT["TIEQ"]
ATLAS, UNI, CT = DATA["ATLAS"], DATA["UNI"], DATA["CT"]
MAJORS, SRC, CSRC = DATA["MAJORS"], DATA["SRC"], DATA["CSRC"]
SARX, CURN, CSYM, CRED, CN = DATA["SARX"], DATA["CURN"], DATA["CSYM"], DATA["CRED"], DATA["CN"]
SAL_AVG, SAL_MAX, HOME = DATA["SAL_AVG"], DATA["SAL_MAX"], DATA["HOME"]

# ألوان الهوية
FOREST = "#354D3D"
FOREST_DARK = "#273A2E"
OUD = "#6B2638"
OUD_DARK = "#531D2B"
BEIGE = "#E8D8C3"
SAGE = "#A7B09A"
ROSE = "#B58B78"
CREAM = "#F5EFE5"
PAPER = "#FBF8F2"
INK = "#26382C"
MUTED = "#5D6A5E"
LINE = "#DCCDB8"
NIGHT = "#1E2B23"


# ---------- أدوات صغيرة ----------

def fmt0(n):
    return "{:,}".format(int(round(n)))


def money_range(a, b):
    # نطاق مبلغ بالعربي: يبدأ بكلمة عشان يطلع صح من اليمين
    if abs(b - a) < 1:
        return "حوالي " + fmt0(a)
    return "من " + fmt0(a) + " إلى " + fmt0(b)


def thousands(a):
    # 7000 ← 7، و 5500 ← 5.5 (بالآلاف مثل صفحة المسارات)
    k = round(a / 100) / 10
    return ("%g" % k)


def k_range(pair):
    if pair[0] == pair[1]:
        return "حوالي " + thousands(pair[0]) + " ألف"
    word = " آلاف" if pair[1] <= 10000 else " ألف"
    return "من " + thousands(pair[0]) + " إلى " + thousands(pair[1]) + word


def points_text(n):
    if n == 0:
        return "صفر"
    if n == 1:
        return "نقطة وحدة"
    if n == 2:
        return "نقطتين"
    if 3 <= n <= 10:
        return str(n) + " نقاط"
    return str(n) + " نقطة"


def girls_text(n):
    if n == 0:
        return "ما أحد جرّبها للحين"
    if n == 1:
        return "جرّبتها طالبة وحدة"
    if n == 2:
        return "جرّبتها طالبتين"
    if 3 <= n <= 10:
        return "جرّبتها " + str(n) + " طالبات"
    return "جرّبتها " + str(n) + " طالبة"


def km_from_jazan(lat, lon):
    r = math.pi / 180
    a = (math.sin((lat - HOME["lat"]) * r / 2) ** 2 +
         math.cos(HOME["lat"] * r) * math.cos(lat * r) * math.sin((lon - HOME["lon"]) * r / 2) ** 2)
    return 2 * 6371 * math.asin(math.sqrt(a))


def zone_now(tz):
    # الساعة الحين في مدينة ثانية، وفرقها عن السعودية
    if ZoneInfo is None:
        return "", ""
    try:
        here = datetime.now(ZoneInfo(tz))
        riyadh = datetime.now(ZoneInfo("Asia/Riyadh"))
    except Exception:
        return "", ""
    hour = here.hour % 12 or 12
    clock = str(hour) + ":" + "%02d" % here.minute + (" ص" if here.hour < 12 else " م")
    diff = (here.utcoffset().total_seconds() - riyadh.utcoffset().total_seconds()) / 3600
    diff = round(diff * 2) / 2
    if diff == 0:
        gap = "نفس توقيت السعودية"
    else:
        size = abs(diff)
        unit = " ساعة" if size == 1 else (" ساعتين" if size == 2 else " ساعات")
        number = "" if size in (1, 2) else ("%g" % size)
        gap = ("متقدمة " if diff > 0 else "متأخرة ") + number + unit + " عن السعودية"
        gap = gap.replace("  ", " ")
    return clock, gap


def mix(color, other, k):
    # نخلط لونين: k من 0 (الأول) إلى 1 (الثاني)
    a = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def track_points(answers, track):
    # كم نقطة أخذ المسار من إجابات الطالبة (نفس فكرة add_points)
    total = 0
    for i in range(len(answers)):
        if questions[i]["tracks"][answers[i]] == track:
            total += 1
    return total


def photo(path, width, height):
    # نفتح صورة ونقصها على المقاس المطلوب بدون ما تتمطط
    img = Image.open(path).convert("RGB")
    k = max(width / img.width, height / img.height)
    img = img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)
    x = (img.width - width) // 2
    y = (img.height - height) // 2
    return img.crop((x, y, x + width, y + height))


def site_image(name):
    return os.path.join(SITE, name)


def widget_scale(widget):
    # كم تكبّر الشاشة الأشياء (مثلًا 1.25 في ويندوز)، عشان نرسم الصور بدقة الشاشة
    try:
        return float(ctk.ScalingTracker.get_widget_scaling(widget)) or 1.0
    except Exception:
        return 1.0


def qr_image(data, size):
    # رمز QR لرابط الجوالات
    made = qrcode.make(data)
    if hasattr(made, "get_image"):
        made = made.get_image()
    elif hasattr(made, "_img"):
        made = made._img
    return made.convert("RGB").resize((size, size))


# ---------- كتابة العربي على الصور (التذكرة) ----------

try:
    from PIL import features
    RAQM = features.check("raqm") and features.check("fribidi")
except Exception:
    RAQM = False


def shaped(text):
    # إذا PIL ما يعرف يوصل الحروف العربية، نوصلها نحن ونرتبها من اليمين
    if RAQM:
        return text
    try:
        import arabic_reshaper
        try:
            from bidi import get_display
        except ImportError:
            from bidi.algorithm import get_display
        return get_display(arabic_reshaper.reshape(text))
    except Exception:
        return text


def image_font(bold, size, title=False):
    name = ("Amiri-Bold.ttf" if title else
            ("IBMPlexSansArabic-Bold.ttf" if bold else "IBMPlexSansArabic-Regular.ttf"))
    path = os.path.join(BASE, "fonts", name)
    try:
        if RAQM:
            return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
        return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC)
    except Exception:
        return ImageFont.load_default()


def draw_text(draw, xy, text, font, fill, anchor="ra"):
    draw.text(xy, shaped(text), font=font, fill=fill, anchor=anchor)


def load_fonts():
    # نحمّل خطوط الهوية من مجلد fonts عشان النافذة تطلع بنفس خط الموقع
    fallback = "Segoe UI" if sys.platform == "win32" else "Arial"
    loaded = True
    for name in ["IBMPlexSansArabic-Regular.ttf", "IBMPlexSansArabic-Bold.ttf", "Amiri-Bold.ttf"]:
        path = os.path.join(BASE, "fonts", name)
        try:
            ok = os.path.isfile(path) and ctk.FontManager.load_font(path)
        except Exception:
            ok = False
        if not ok:
            loaded = False
    if loaded:
        return "IBM Plex Sans Arabic", "Amiri"
    return fallback, fallback


# ==================================================
#   النافذة الرئيسية
# ==================================================

class BoslaApp(ctk.CTk):

    def __init__(self, families):
        super().__init__(fg_color=CREAM)
        self.body_family, self.title_family = families
        self.fonts = {}
        self.images = []          # نحفظ الصور عشان ما تختفي
        self.page = None
        self.screen = ""
        self.jobs = []
        self.user_name = ""
        self.answers = []
        self.result = None
        self.trip_id = None
        self.tie = None
        self.chosen_track = T[0]
        self.atlas_track, self.atlas_mode = T[0], "study"
        self.tips = page_data()["tips"]     # نصائح المسارات من دالة الين track_tips
        self.stats_widgets = None
        self.reset_armed = False
        self.copy_button = None
        self.sim_id = None
        self.board_demo = False
        self.atlas_view = None
        self.voyage = None
        self.show = None
        self.globe = None         # الكرة الأرضية: نجهزها أول مرة نفتح الأطلس

        self.title("بوصلة | Bosla")
        self.geometry("1240x780")
        self.minsize(1080, 700)
        self.protocol("WM_DELETE_WINDOW", self.close_app)
        icon = os.path.join(BASE, "assets", "bosla.ico")
        if sys.platform == "win32":
            if os.path.isfile(icon):
                self.iconbitmap(icon)
            self.after(50, lambda: self.state("zoomed"))

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.content = ctk.CTkFrame(self, fg_color=CREAM, corner_radius=0)
        self.content.grid(row=0, column=0, sticky="nsew")
        self.build_sidebar()
        self.bind("<Key>", self.on_key)
        self.show_home()
        self.after(1500, self.poll_news)

    # ---------- أدوات التصميم ----------

    def font(self, size, bold=False, title=False):
        key = (size, bold, title)
        if key not in self.fonts:
            family = self.title_family if title else self.body_family
            self.fonts[key] = ctk.CTkFont(family=family, size=size,
                                          weight="bold" if bold else "normal")
        return self.fonts[key]

    def text(self, parent, words, size=15, color=INK, bold=False, title=False, wrap=0):
        return ctk.CTkLabel(parent, text=words, font=self.font(size, bold, title),
                            text_color=color, anchor="e", justify="right", wraplength=wrap)

    def heading(self, parent, words, size=24):
        return self.text(parent, words, size, FOREST, True, True)

    def button(self, parent, words, command, kind="main", width=0):
        colors = {"main": (OUD, OUD_DARK, CREAM, OUD),
                  "green": (FOREST, FOREST_DARK, CREAM, FOREST),
                  "soft": (PAPER, BEIGE, FOREST, LINE),
                  "ghost": ("transparent", BEIGE, FOREST, LINE)}
        fill, hover, color, border = colors[kind]
        return ctk.CTkButton(parent, text=words, command=command, height=42, corner_radius=21,
                             width=width or 140, fg_color=fill, hover_color=hover,
                             text_color=color, border_width=1, border_color=border,
                             font=self.font(14, True))

    def pill(self, parent, words, command, on):
        return ctk.CTkButton(parent, text=words, command=command, height=36, corner_radius=18,
                             width=80, border_width=1, font=self.font(13, True),
                             fg_color=FOREST if on else PAPER,
                             hover_color=FOREST_DARK if on else BEIGE,
                             text_color=CREAM if on else FOREST,
                             border_color=FOREST if on else LINE)

    def chip(self, parent, words, color=FOREST, text_color=CREAM):
        return ctk.CTkLabel(parent, text=words, fg_color=color, text_color=text_color,
                            corner_radius=12, height=26, padx=10, font=self.font(12, True))

    def card(self, parent, color=PAPER):
        return ctk.CTkFrame(parent, fg_color=color, corner_radius=20, border_width=1,
                            border_color=LINE)

    def inside(self, box, padx=30, pady=24):
        frame = ctk.CTkFrame(box, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=padx, pady=pady)
        return frame

    def row(self, parent):
        return ctk.CTkFrame(parent, fg_color="transparent")

    def picture(self, parent, img, width, height):
        # صورة PIL داخل النافذة
        image = ctk.CTkImage(light_image=img, size=(width, height))
        self.images.append(image)
        return ctk.CTkLabel(parent, image=image, text="")

    def bar(self, parent, value, color, height=12, grow=False, track_color=BEIGE):
        # شريط نسبة يتعبى من اليمين لليسار
        frame = ctk.CTkFrame(parent, fg_color=track_color, corner_radius=height // 2, height=height)
        fill = ctk.CTkFrame(frame, fg_color=color, corner_radius=height // 2, height=height)
        frame.fill = fill
        if value > 0:
            if grow:
                self.grow(fill, min(value, 1), 1)
            else:
                fill.place(relx=1, rely=0, relwidth=min(value, 1), relheight=1, anchor="ne")
        return frame

    def grow(self, fill, value, step):
        steps = 14
        try:
            fill.place(relx=1, rely=0, relwidth=max(value * step / steps, 0.001), relheight=1,
                       anchor="ne")
        except Exception:
            return
        if step < steps:
            self.later(22, self.grow, fill, value, step + 1)

    def range_bar(self, parent, parts, height=14):
        # شريط رواتب: كل جزء له بداية ونهاية من 0 إلى أعلى راتب، ومعه خط متوسط الأجر
        frame = ctk.CTkFrame(parent, fg_color=BEIGE, corner_radius=height // 2, height=height)
        for low, high, color in parts:
            start = max(low, 0) / SAL_MAX
            width = max(0.016, (min(high, SAL_MAX) - low) / SAL_MAX)
            seg = ctk.CTkFrame(frame, fg_color=color, corner_radius=height // 2, height=height)
            seg.place(relx=1 - start, rely=0, relwidth=min(width, 1 - start), relheight=1,
                      anchor="ne")
        avg = ctk.CTkFrame(frame, fg_color=INK, corner_radius=0, width=2, height=height + 6)
        avg.place(relx=1 - SAL_AVG / SAL_MAX, rely=0.5, anchor="center")
        return frame

    def later(self, ms, func, *args):
        job = self.after(ms, func, *args)
        self.jobs.append(job)
        return job

    def new_page(self, screen, nav=None, scroll=True, padx=40):
        for job in self.jobs:
            try:
                self.after_cancel(job)
            except Exception:
                pass
        self.jobs = []
        self.stats_widgets = None
        self.reset_armed = False
        self.copy_button = None
        if self.atlas_view is not None:
            self.atlas_view.stop()
            self.atlas_view = None
        if self.voyage is not None:
            self.voyage.stop()
            self.voyage = None
        if self.screen == "python" and screen != "python":
            self.stop_program()
        if self.page is not None:
            self.page.destroy()
        self.images = []
        self.screen = screen
        self.set_active(nav or screen)
        if scroll:
            self.page = ctk.CTkScrollableFrame(self.content, fg_color=CREAM, corner_radius=0,
                                               scrollbar_button_color=BEIGE,
                                               scrollbar_button_hover_color=SAGE)
        else:
            self.page = ctk.CTkFrame(self.content, fg_color=CREAM, corner_radius=0)
        self.page.pack(fill="both", expand=True)
        inner = ctk.CTkFrame(self.page, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=padx, pady=(28, 28))
        return inner

    def scroll_to(self, widget):
        # ننزل الصفحة لين يبان الجزء المطلوب
        try:
            canvas = self.page._parent_canvas
            self.update_idletasks()
            total = max(1, self.page.winfo_height())
            canvas.yview_moveto(max(0, widget.winfo_y() - 20) / total)
        except Exception:
            pass

    # ---------- القائمة الجانبية ----------

    def build_sidebar(self):
        side = ctk.CTkFrame(self, fg_color=FOREST, corner_radius=0, width=232)
        side.grid(row=0, column=1, sticky="ns")
        side.pack_propagate(False)
        logo_path = os.path.join(BASE, "assets", "logo.png")
        if os.path.isfile(logo_path):
            self.logo = ctk.CTkImage(light_image=Image.open(logo_path), size=(78, 76))
            ctk.CTkLabel(side, image=self.logo, text="").pack(pady=(20, 0))
        ctk.CTkLabel(side, text="بوصلة", font=self.font(30, True, True),
                     text_color=CREAM).pack()
        ctk.CTkLabel(side, text="ما تختار عنك.. تدلّك", font=self.font(12),
                     text_color=BEIGE).pack(pady=(0, 12))

        self.nav = {}
        items = [("home", "الرئيسية"), ("quiz", "الاختبار"), ("tracks", "المسارات"),
                 ("atlas", "الأطلس"), ("book", "دفتر القبطان"), ("-", "للفريق والمعرض"),
                 ("python", "برنامج بايثون"), ("journey", "مراحل المشروع"),
                 ("board", "لوحة المرشدة"), ("about", "عن المشروع"), ("site", "الموقع والمعرض")]
        for key, label in items:
            if key == "-":
                ctk.CTkLabel(side, text=label, font=self.font(11), text_color=SAGE,
                             anchor="e").pack(fill="x", padx=22, pady=(10, 2))
                continue
            item = ctk.CTkButton(side, text=label, anchor="e", height=36, corner_radius=12,
                                 fg_color="transparent", hover_color=FOREST_DARK,
                                 text_color=CREAM, font=self.font(14, True),
                                 command=lambda k=key: self.go(k))
            item.pack(fill="x", padx=14, pady=1)
            self.nav[key] = item

        ctk.CTkButton(side, text="خروج", height=36, corner_radius=18, fg_color="transparent",
                      hover_color=FOREST_DARK, border_width=1, border_color=SAGE,
                      text_color=CREAM, font=self.font(13, True),
                      command=self.close_app).pack(side="bottom", fill="x", padx=14, pady=(6, 14))
        ctk.CTkButton(side, text="وضع العرض", height=38, corner_radius=19,
                      fg_color=CREAM, hover_color=BEIGE, text_color=FOREST,
                      font=self.font(14, True),
                      command=self.start_show).pack(side="bottom", fill="x", padx=14, pady=(6, 0))
        ctk.CTkButton(side, text="افتحي الموقع", height=38, corner_radius=19,
                      fg_color=OUD, hover_color=OUD_DARK, text_color=CREAM,
                      font=self.font(14, True),
                      command=self.open_online).pack(side="bottom", fill="x", padx=14, pady=(6, 0))
        self.news = ctk.CTkLabel(side, text="", font=self.font(11, True), text_color=BEIGE,
                                 wraplength=190, justify="right")
        self.news.pack(side="bottom", padx=14, pady=(0, 4))

    def set_active(self, key):
        for name in self.nav:
            if name == key:
                self.nav[name].configure(fg_color=CREAM, text_color=FOREST, hover_color=BEIGE)
            else:
                self.nav[name].configure(fg_color="transparent", text_color=CREAM,
                                         hover_color=FOREST_DARK)

    def go(self, key):
        pages = {"home": self.show_home, "tracks": self.show_tracks, "atlas": self.show_atlas,
                 "book": self.show_book, "python": self.show_python,
                 "journey": self.show_journey, "board": self.show_board,
                 "about": self.show_about, "site": self.show_site}
        if key == "quiz":
            if self.screen in ["quiz", "tie"]:
                return
            self.show_quiz()
        else:
            pages[key]()

    def on_key(self, event):
        digits = {"1": 0, "2": 1, "3": 2, "4": 3, "١": 0, "٢": 1, "٣": 2, "٤": 3}
        if event.char in digits:
            if self.screen == "quiz" and self.answers is not None:
                self.choose(digits[event.char])
            elif self.screen == "tie" and digits[event.char] < 3:
                self.tie_choose(digits[event.char])

    def close_app(self):
        self.stop_program()
        stop_server()
        self.destroy()

    # ==================================================
    #   الرئيسية
    # ==================================================

    def show_home(self, message=""):
        page = self.new_page("home")

        hero = self.card(page)
        hero.pack(fill="x")
        hero.grid_columnconfigure(0, weight=2)
        hero.grid_columnconfigure(1, weight=3)
        body = ctk.CTkFrame(hero, fg_color="transparent")
        body.grid(row=0, column=1, sticky="nsew", padx=(10, 34), pady=30)
        self.text(body, "لطالبات أول ثانوي", 14, OUD, True).pack(fill="x")
        self.text(body, "اعرفي أي مسار ثانوي يناسبك، في دقيقتين", 38, FOREST, True, True,
                  wrap=560).pack(fill="x", pady=(4, 6))
        self.text(body, "ثمانية أسئلة عن اهتماماتك، وتطلع لك نسبة كل مسار مع السبب.", 16,
                  MUTED, wrap=560).pack(fill="x")
        if self.user_name:
            self.text(body, "هلا والله يا " + self.user_name, 16, FOREST, True).pack(fill="x",
                                                                                pady=(14, 0))
        line = self.row(body)
        line.pack(fill="x", pady=(16, 0))
        self.name_entry = ctk.CTkEntry(line, width=260, height=44, corner_radius=22,
                                       border_width=1, border_color=LINE, fg_color="white",
                                       text_color=INK, font=self.font(15),
                                       placeholder_text="اكتبي اسمك هنا",
                                       placeholder_text_color=SAGE, justify="right")
        self.name_entry.pack(side="right")
        if self.user_name:
            self.name_entry.insert(0, self.user_name)
        self.name_entry.bind("<Return>", lambda event: self.begin())
        self.button(line, "ابدئي الاختبار", self.begin, "main").pack(side="right", padx=(0, 10))
        self.name_error = self.text(body, message, 14, OUD, True)
        self.name_error.pack(fill="x", pady=(8, 0))
        under = self.row(body)
        under.pack(fill="x", pady=(4, 0))
        self.button(under, "تعرّفي على المسارات الخمسة", self.show_tracks,
                    "ghost").pack(side="right")
        self.text(body, "بدون تسجيل  ·  8 أسئلة  ·  نتيجة مع السبب", 13,
                  MUTED).pack(fill="x", pady=(12, 0))

        sample = self.card(hero, CREAM)
        sample.grid(row=0, column=0, sticky="nsew", padx=(28, 0), pady=28)
        inner = self.inside(sample, 24, 20)
        self.chip(inner, "مثال على النتيجة", BEIGE, FOREST).pack(anchor="e")
        self.text(inner, "رست سفينة سارة عند", 13, MUTED).pack(fill="x", pady=(8, 0))
        self.text(inner, "الصحة والحياة", 26, TCOL[T[1]], True, True).pack(fill="x")
        for track, value in [(T[1], 50), (T[0], 25), (T[2], 12.5), (T[3], 12.5)]:
            item = self.row(inner)
            item.pack(fill="x", pady=3)
            item.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(item, text=SHORT[track][0], width=120, anchor="e", font=self.font(12, True),
                         text_color=INK).grid(row=0, column=2, sticky="e")
            self.bar(item, value / 100, TCOL[track], 10, grow=True).grid(row=0, column=1,
                                                                        sticky="ew", padx=10)
            ctk.CTkLabel(item, text=("%g" % value) + "%", width=44, anchor="w",
                         font=self.font(12, True), text_color=MUTED).grid(row=0, column=0)
        self.text(inner, "لأن نص إجاباتها كانت عن الصحة وجسم الإنسان.", 12, MUTED,
                  wrap=280).pack(fill="x", pady=(10, 0))

        self.heading(page, "كيف تشتغل بوصلة؟", 26).pack(fill="x", pady=(26, 10))
        steps = self.row(page)
        steps.pack(fill="x")
        items = [("جاوبي ثمانية أسئلة", "عن وقت فراغك، والمواد اللي تحبينها، وأحلامك."),
                 ("بوصلة تحسب ميولك", "كل إجابة تعطي نقطة لمسار، ونحسب نسبة كل مسار."),
                 ("اعرفي مسارك", "مع السبب وأقوى التخصصات فيه. ولو تقاربت ميولك ننصحك بالمسار العام.")]
        for column in range(3):
            steps.grid_columnconfigure(column, weight=1, uniform="steps")
        for k in range(3):
            box = self.card(steps)
            box.grid(row=0, column=2 - k, sticky="nsew", padx=(8 if k < 2 else 0, 8 if k > 0 else 0))
            inner = self.inside(box, 22, 18)
            ctk.CTkLabel(inner, text=str(k + 1), width=36, height=36, corner_radius=18,
                         fg_color=FOREST, text_color=CREAM,
                         font=self.font(16, True)).pack(anchor="e")
            self.text(inner, items[k][0], 18, FOREST, True, True).pack(fill="x", pady=(8, 2))
            self.text(inner, items[k][1], 13, MUTED, wrap=230).pack(fill="x")

        tryit = self.card(page)
        tryit.pack(fill="x", pady=(22, 0))
        inner = self.inside(tryit)
        self.heading(inner, "جرّبي سؤال من الاختبار", 22).pack(fill="x")
        question = questions[0]
        self.text(inner, question["text"], 18, INK, True).pack(fill="x", pady=(6, 10))
        answer = self.text(inner, "اختاري إجابة، وشوفي وين تتجه البوصلة.", 14, MUTED)
        options = self.row(inner)
        options.pack(fill="x")
        for column in range(4):
            options.grid_columnconfigure(column, weight=1, uniform="try")

        def pick(k):
            track = question["tracks"][k]
            answer.configure(text="البوصلة تتجه نحو " + track + ". جاوبي الثمانية كلها وشوفي "
                                  "نتيجتك الكاملة.", text_color=TCOL[track])
        for k in range(4):
            ctk.CTkButton(options, text=question["options"][k], command=lambda k=k: pick(k),
                          height=44, corner_radius=14, fg_color="white", hover_color=BEIGE,
                          text_color=INK, border_width=1, border_color=LINE,
                          font=self.font(13, True)).grid(row=0, column=3 - k, sticky="ew",
                                                         padx=4)
        answer.pack(fill="x", pady=(12, 0))

        end = self.card(page, FOREST)
        end.pack(fill="x", pady=(22, 0))
        inner = self.inside(end, 30, 22)
        ship = site_image("ship.webp")
        if os.path.isfile(ship):
            img = Image.open(ship).convert("RGBA")
            img.thumbnail((110, 110))
            back = Image.new("RGBA", img.size, FOREST)
            back.alpha_composite(img)
            self.picture(inner, back.convert("RGB"), img.width, img.height).pack(side="left",
                                                                                 padx=(0, 10))
        self.text(inner, "جاهزة تعرفين مسارك؟", 28, CREAM, True, True).pack(fill="x")
        self.text(inner, "دقيقتين، وبدون تسجيل.", 15, BEIGE).pack(fill="x")
        self.button(inner, "ابدئي الاختبار", self.begin_from_end, "main").pack(anchor="e",
                                                                              pady=(10, 4))
        self.text(inner, "النتيجة استرشادية، واستشيري المرشدة الطلابية قبل ما تقررين.", 12,
                  SAGE).pack(fill="x")

    def begin(self):
        name = self.name_entry.get().strip()
        # نفس شرط show_welcome عند تولين: الاسم ما يكون فاضي
        if name == "":
            self.name_error.configure(text="اكتبي اسمك لو سمحتي")
            return
        self.user_name = name[:30]
        self.start_quiz()

    def begin_from_end(self):
        if self.user_name:
            self.start_quiz()
        else:
            self.show_quiz()

    # ==================================================
    #   الاختبار: رحلة السفينة (مثل run_test و ask_question)
    # ==================================================

    def show_quiz(self):
        if self.user_name:
            self.start_quiz()
            return
        page = self.new_page("start", nav="quiz")
        box = self.card(page)
        box.pack(pady=(60, 0))
        inner = self.inside(box, 60, 40)
        self.text(inner, "جاوبي، والبوصلة توجّه سفينتك", 14, OUD, True).pack(fill="x")
        self.heading(inner, "ابدئي رحلتك", 34).pack(fill="x", pady=(4, 14))
        self.name_entry = ctk.CTkEntry(inner, width=320, height=46, corner_radius=23,
                                       border_width=1, border_color=LINE, fg_color="white",
                                       text_color=INK, font=self.font(16),
                                       placeholder_text="اسمك", placeholder_text_color=SAGE,
                                       justify="right")
        self.name_entry.pack(anchor="e")
        self.name_entry.bind("<Return>", lambda event: self.begin())
        self.name_error = self.text(inner, "", 13, OUD, True)
        self.name_error.pack(fill="x", pady=(6, 0))
        self.button(inner, "يلا نبحر", self.begin, "main", 160).pack(anchor="e", pady=(10, 0))

    def start_quiz(self):
        self.answers = []
        self.result = None
        self.trip_id = None
        self.tie = None
        page = self.new_page("quiz", scroll=True)
        self.voyage = Voyage(self, page)
        self.voyage.frame.pack(fill="x")
        self.qbox = self.card(page)
        self.qbox.pack(fill="x", pady=(16, 0))
        self.qinner = None
        self.show_question()

    def clear_question(self):
        if self.qinner is not None:
            self.qinner.destroy()
        self.qinner = self.inside(self.qbox, 34, 26)
        return self.qinner

    def show_question(self):
        number = len(self.answers)
        question = questions[number]
        self.screen = "quiz"
        box = self.clear_question()
        top = self.row(box)
        top.pack(fill="x")
        self.text(top, "السؤال " + str(number + 1) + " من " + str(len(questions)), 14, OUD,
                  True).pack(side="right")
        if number > 0:
            ctk.CTkButton(top, text="السؤال السابق", command=self.previous, width=120,
                          height=32, corner_radius=16, fg_color="transparent",
                          hover_color=BEIGE, border_width=1, border_color=LINE,
                          text_color=FOREST, font=self.font(12, True)).pack(side="left")
        self.bar(box, (number + 1) / len(questions), FOREST, 8).pack(fill="x", pady=(10, 20))
        self.text(box, question["text"], 26, FOREST, True, True, wrap=760).pack(fill="x",
                                                                               pady=(0, 14))
        for index in range(4):
            self.option_row(box, index, question["options"][index],
                            lambda k=index: self.choose(k)).pack(fill="x", pady=5)
        self.text(box, "تقدرين تختارين بالضغط على رقم الخيار من الكيبورد", 12,
                  MUTED).pack(fill="x", pady=(14, 0))

    def option_row(self, parent, index, words, action):
        box = ctk.CTkFrame(parent, fg_color="white", corner_radius=16, border_width=1,
                           border_color=LINE, cursor="hand2")
        badge = ctk.CTkLabel(box, text=str(index + 1), width=32, height=32, corner_radius=16,
                             fg_color=BEIGE, text_color=FOREST, font=self.font(14, True),
                             cursor="hand2")
        badge.pack(side="right", padx=(10, 14), pady=11)
        label = ctk.CTkLabel(box, text=words, font=self.font(16), text_color=INK, anchor="e",
                             justify="right", wraplength=680, cursor="hand2")
        label.pack(side="right", fill="x", expand=True, padx=(16, 0), pady=11)

        def enter(event):
            box.configure(fg_color=PAPER, border_color=FOREST)
            badge.configure(fg_color=FOREST, text_color=CREAM)

        def leave(event):
            box.configure(fg_color="white", border_color=LINE)
            badge.configure(fg_color=BEIGE, text_color=FOREST)

        for part in [box, badge, label]:
            part.bind("<Enter>", enter)
            part.bind("<Leave>", leave)
            part.bind("<Button-1>", lambda event: action())
        return box

    def choose(self, index):
        if self.screen != "quiz":
            return
        self.answers.append(index)
        if self.voyage is not None:
            self.voyage.sail(self.answers)
        if len(self.answers) < len(questions):
            self.show_question()
        else:
            self.finish_quiz()

    def previous(self):
        if self.answers:
            self.answers.pop()
            if self.voyage is not None:
                self.voyage.sail(self.answers)
            self.show_question()

    def finish_quiz(self):
        # الحساب بدوال البنات: add_points و find_best_track و show_results
        self.result = compute_result(self.answers, self.user_name)
        self.trip_id = record_trip(self.user_name, self.answers, self.result, notify=False)
        if self.result["best"] == GEN:
            self.show_tie()
        else:
            self.arrive()

    # ---------- سؤال الحسم ----------

    def show_tie(self):
        result = self.result
        self.screen = "tie"
        box = self.clear_question()
        self.text(box, "سؤال الحسم", 14, OUD, True).pack(fill="x")
        self.bar(box, 1, OUD, 8).pack(fill="x", pady=(10, 20))
        self.text(box, "بوصلتك متقاربة بين " + SHORT[result["top"]][0] + " و" +
                  SHORT[result["second"]][0] + ". لو عشتِ يومًا كاملًا في واحد منهم، أيهم تختارين؟",
                  24, FOREST, True, True, wrap=760).pack(fill="x", pady=(0, 14))
        self.tie = [result["top"], result["second"], GEN]
        words = [TIEQ[result["top"]], TIEQ[result["second"]], "الاثنين يشدوني بنفس القدر"]
        for k in range(3):
            self.option_row(box, k, words[k], lambda k=k: self.tie_choose(k)).pack(fill="x", pady=5)

    def tie_choose(self, k):
        if self.screen != "tie":
            return
        chosen = self.tie[k]
        if chosen != GEN:
            self.result["best"] = chosen
            self.result["tb"] = chosen
            amend_trip(self.trip_id, {"b": chosen})
        self.arrive()

    def arrive(self):
        # السفينة توصل الجزيرة، وبعدها تطلع النتيجة
        self.screen = "arrive"
        box = self.clear_question()
        self.text(box, "وصلت السفينة...", 22, FOREST, True, True).pack(fill="x")
        if self.voyage is not None:
            self.voyage.dock(self.result["best"])
        self.later(1400, self.show_result)

    # ==================================================
    #   النتيجة (مثل show_results و track_tips)
    # ==================================================

    def show_result(self):
        result = self.result
        best = result["best"]
        d = result["hi"] - result["lo"]
        page = self.new_page("result", nav="quiz")

        head = self.card(page)
        head.pack(fill="x")
        inner = self.inside(head, 34, 26)
        self.text(inner, "بوصلتك", 13, MUTED, True).pack(fill="x")
        self.text(inner, "يا " + self.user_name + "، رست سفينتك عند", 17, MUTED).pack(fill="x",
                                                                                 pady=(4, 0))
        self.text(inner, best, 44, TCOL.get(best, FOREST), True, True).pack(fill="x")
        for item in result["percents"]:
            line = self.row(inner)
            line.pack(fill="x", pady=4)
            line.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(line, text=item["t"], width=180, anchor="e", font=self.font(14, True),
                         text_color=INK).grid(row=0, column=2, sticky="e")
            self.bar(line, item["p"] / 100, TCOL[item["t"]], 14, grow=True).grid(
                row=0, column=1, sticky="ew", padx=12)
            ctk.CTkLabel(line, text="%.1f%%" % item["p"], width=60, anchor="w",
                         font=self.font(14, True), text_color=MUTED).grid(row=0, column=0)

        why = self.card(page)
        why.pack(fill="x", pady=(14, 0))
        inner = self.inside(why)
        self.heading(inner, "كيف قررت بوصلة؟", 22).pack(fill="x", pady=(0, 6))
        lines = ["أعلى مسار: " + result["top"] + " (" + points_text(result["hi"]) + " من 8)",
                 "ثاني أعلى مسار: " + result["second"] + " (" + points_text(result["lo"]) + ")"]
        if result.get("tb"):
            lines.append("الفرق بينهم " + str(d) + "، يعني متقاربين، فسألناك سؤال الحسم واخترتِ " +
                         SHORT[result["tb"]][0] + ".")
        elif d <= 1:
            lines.append("الفرق بينهم " + str(d) + "، يعني متقاربين، فننصحك بالمسار العام لأنه "
                         "يخلي خياراتك مفتوحة.")
        else:
            lines.append("الفرق بينهم " + str(d) + "، يعني الفرق واضح، فالأنسب لك " +
                         result["top"] + ".")
        for k in range(3):
            self.text(inner, str(k + 1) + ".  " + lines[k], 15, INK, wrap=820).pack(fill="x",
                                                                                pady=2)

        subjects, majors = self.tips.get(best, ["", ""])
        tips = self.card(page)
        tips.pack(fill="x", pady=(14, 0))
        inner = self.inside(tips)
        self.heading(inner, "نصائح مسار " + SHORT[best][0], 22).pack(fill="x")
        self.text(inner, "أبرز المواد: " + subjects, 15, INK, wrap=820).pack(fill="x", pady=(8, 2))
        self.text(inner, "تخصصات بعد الثانوية: " + majors, 15, INK, wrap=820).pack(fill="x")

        # ثبات البوصلة، وسجل الرياح، وخطة الإبحار
        gauge = self.card(page)
        gauge.pack(fill="x", pady=(14, 0))
        inner = self.inside(gauge)
        self.heading(inner, "ثبات البوصلة", 22).pack(fill="x")
        segs = self.row(inner)
        segs.pack(anchor="e", pady=8)
        for i in range(9):
            on = i <= d
            color = (OUD if d <= 1 else FOREST) if on else BEIGE
            ctk.CTkFrame(segs, width=34, height=12, corner_radius=6,
                         fg_color=color).pack(side="right", padx=2)
        label = "بوصلتك متقاربة" if d <= 1 else ("اتجاهك واضح" if d == 2 else "اتجاهك ثابت")
        if d <= 1:
            if result.get("tb"):
                msg = ("الفرق بين أعلى جزيرتين نقطة أو أقل، وحسمتيها بسؤال الحسم. جلسة مع المرشدة "
                       "الطلابية تأكد لك اختيارك.")
            else:
                msg = ("الفرق بين أعلى جزيرتين نقطة أو أقل، فالمسار العام يبقي خياراتك مفتوحة، "
                       "وجلسة مع المرشد الطلابي تساعدك تحسم.")
        elif d == 2:
            msg = "الفرق نقطتان بين أعلى جزيرتين. جرّب أنشطة من هذا المسار قبل ما تقرر."
        else:
            msg = "الفرق " + str(d) + " نقاط بين أعلى جزيرتين، وميولك تشير بوضوح لاتجاه واحد."
        self.text(inner, label + "  ·  " + msg, 14, INK, wrap=820).pack(fill="x")

        self.heading(inner, "سجل الرياح: كل إجابة لأي جزيرة دفعتك", 18).pack(fill="x",
                                                                         pady=(18, 6))
        for i in range(len(self.answers)):
            q = questions[i]
            track = q["tracks"][self.answers[i]]
            line = self.row(inner)
            line.pack(fill="x", pady=2)
            self.chip(line, SHORT[track][0], TCOL[track]).pack(side="left")
            self.text(line, q["options"][self.answers[i]], 14, INK).pack(side="right")

        self.heading(inner, "خطة الإبحار: ثلاث خطوات تبدأ فيها الحين", 18).pack(fill="x",
                                                                            pady=(18, 6))
        for k in range(3):
            self.text(inner, str(k + 1) + ".  " + PLAN[best][k], 14, INK, wrap=820).pack(fill="x",
                                                                                     pady=2)

        self.majors_section(page, best, compact=False)
        self.button(page, "شوف أين تدرس وتعمل حول العالم", lambda: self.show_atlas(best),
                    "green", 260).pack(anchor="e", pady=(10, 0))

        self.day_section(page, best)
        self.bottle_section(page)

        self.text(page, "النتيجة استرشادية، استشر المرشد الطلابي قبل ما تقرر.", 13,
                  MUTED).pack(fill="x", pady=(16, 0))
        actions = self.row(page)
        actions.pack(fill="x", pady=(10, 0))
        self.button(actions, "جرّب من جديد", self.start_quiz, "main").pack(side="right")
        self.button(actions, "تذكرة رحلتك", self.save_ticket, "soft").pack(side="right",
                                                                         padx=(0, 10))
        self.button(actions, "احفظي في دفتر القبطان", self.book_form, "soft", 190).pack(
            side="right", padx=(0, 10))
        self.result_msg = self.text(page, "", 14, OUD, True, wrap=820)
        self.result_msg.pack(fill="x", pady=(10, 0))
        self.book_box = self.row(page)
        self.book_box.pack(fill="x")

    def majors_section(self, parent, track, compact):
        # أقوى 5 تخصصات ورواتبها (نفس أشرطة الموقع)
        box = self.card(parent)
        box.pack(fill="x", pady=(14, 0))
        inner = self.inside(box)
        place = "المسار العام" if track == GEN else "مسار " + track
        self.heading(inner, "أقوى 5 تخصصات في " + place + " ورواتبها الشهرية", 20).pack(fill="x")
        key = self.row(inner)
        key.pack(anchor="e", pady=(6, 8))
        for words, color in [("بداية المشوار", SAGE), ("بعد الخبرة", FOREST),
                             ("متوسط أو نطاق السوق", ROSE)]:
            self.chip(key, words, color, CREAM if color != SAGE else INK).pack(side="right",
                                                                               padx=3)
        self.text(key, "الخط الأسود: متوسط أجر العامل السعودي " + fmt0(SAL_AVG) + " ريال", 12,
                  MUTED).pack(side="right", padx=8)
        used = []
        for r in MAJORS[track]:
            if r["src"] not in used:
                used.append(r["src"])
            line = self.row(inner)
            line.pack(fill="x", pady=6)
            top = self.row(line)
            top.pack(fill="x")
            self.text(top, r["m"], 15, INK, True).pack(side="right")
            self.text(top, r["job"], 13, MUTED).pack(side="right", padx=10)
            if r.get("e"):
                parts = [(r["e"][0], r["e"][1], SAGE), (r["x"][0], r["x"][1], FOREST)]
                if compact:
                    value = "مبتدئ " + k_range(r["e"]) + "  ·  بخبرة " + k_range(r["x"]) + " ريال"
                else:
                    value = ("مبتدئ " + money_range(*r["e"]) + "  ·  بخبرة " + money_range(*r["x"]) +
                             " ريال شهريًا")
            else:
                parts = [(r["x"][0], r["x"][1], ROSE)]
                kind = "متوسط السوق " if r["src"] == "ng" else "نطاق السوق "
                value = kind + (k_range(r["x"]) if compact else money_range(*r["x"])) + " ريال"
            self.range_bar(line, parts).pack(fill="x", pady=4)
            self.text(line, value, 13, MUTED).pack(fill="x")
        used.append("gastat")
        if not compact:
            self.text(inner, "الأرقام تقريبية بالريال السعودي شهريًا وتختلف حسب الجهة والمدينة "
                             "والخبرة. المصادر: " + " · ".join(SRC[s] for s in used if s in SRC),
                      11, MUTED, wrap=840).pack(fill="x", pady=(8, 0))

    # ---------- يوم في حياة ----------

    def day_section(self, parent, best):
        box = self.card(parent)
        box.pack(fill="x", pady=(14, 0))
        inner = self.inside(box)
        self.heading(inner, "يوم في حياة", 22).pack(fill="x")
        self.text(inner, "30 ثانية في يوم شخص يشتغل في تخصصات جزيرتك", 13, MUTED).pack(fill="x")
        tabs = self.row(inner)
        tabs.pack(fill="x", pady=(10, 8))
        story = ctk.CTkFrame(inner, fg_color=CREAM, corner_radius=18, cursor="hand2")
        story.pack(fill="x")
        self.day = {"k": 0, "s": 0, "tabs": [], "best": best}
        for k in range(len(MAJORS[best])):
            b = self.pill(tabs, MAJORS[best][k]["m"], lambda k=k: self.day_pick(k), k == 0)
            b.pack(side="right", padx=(0, 6))
            self.day["tabs"].append(b)
        self.day["time"] = self.text(story, "", 26, OUD, True, True)
        self.day["time"].pack(fill="x", padx=26, pady=(18, 0))
        self.day["text"] = self.text(story, "", 17, INK, True, wrap=760)
        self.day["text"].pack(fill="x", padx=26, pady=(4, 0))
        self.day["job"] = self.text(story, "", 13, MUTED)
        self.day["job"].pack(fill="x", padx=26, pady=(2, 0))
        steps = self.row(story)
        steps.pack(anchor="e", padx=26, pady=10)
        self.day["steps"] = []
        for i in range(4):
            s = ctk.CTkFrame(steps, width=46, height=6, corner_radius=3, fg_color=BEIGE)
            s.pack(side="right", padx=3)
            self.day["steps"].append(s)
        link = ctk.CTkButton(story, text="شوفي مقاطع حقيقية على يوتيوب", height=30,
                             corner_radius=15, fg_color="transparent", hover_color=BEIGE,
                             text_color=OUD, font=self.font(12, True), command=self.day_youtube)
        link.pack(anchor="e", padx=20, pady=(0, 14))
        for part in [story, self.day["time"], self.day["text"], self.day["job"]]:
            part.bind("<Button-1>", lambda event: self.day_step(True))
        self.day_scene()
        self.later(7500, self.day_tick)

    def day_scene(self):
        m = MAJORS[self.day["best"]][self.day["k"]]
        scenes = DAY.get(m["m"], [])
        s = self.day["s"]
        for k in range(len(self.day["tabs"])):
            on = k == self.day["k"]
            self.day["tabs"][k].configure(fg_color=FOREST if on else PAPER,
                                          text_color=CREAM if on else FOREST,
                                          border_color=FOREST if on else LINE)
        if s < len(scenes):
            self.day["time"].configure(text=scenes[s][0])
            self.day["text"].configure(text=scenes[s][1])
        self.day["job"].configure(text=m["job"])
        for i in range(4):
            self.day["steps"][i].configure(fg_color=OUD if i == s else (SAGE if i < s else BEIGE))

    def day_pick(self, k):
        self.day["k"] = k
        self.day["s"] = 0
        self.day_scene()

    def day_step(self, by_hand):
        self.day["s"] += 1
        if self.day["s"] > 3:
            self.day["s"] = 0
            if not by_hand:
                self.day["k"] = (self.day["k"] + 1) % len(MAJORS[self.day["best"]])
        self.day_scene()

    def day_tick(self):
        self.day_step(False)
        self.later(7500, self.day_tick)

    def day_youtube(self):
        job = MAJORS[self.day["best"]][self.day["k"]]["job"]
        from urllib.parse import quote
        webbrowser.open("https://www.youtube.com/results?search_query=" + quote("يوم في حياة " + job))

    # ---------- قارورة الأحلام ----------

    def bottle_section(self, parent):
        box = self.card(parent, CREAM)
        box.pack(fill="x", pady=(14, 0))
        inner = self.inside(box)
        self.heading(inner, "قارورة الأحلام", 22).pack(fill="x")
        self.text(inner, "اكتبي حلمك وارميه في البحر، ويطفو في «بحر الأحلام» على لوحة المرشدة.",
                  14, MUTED, wrap=820).pack(fill="x", pady=(2, 10))
        line = self.row(inner)
        line.pack(fill="x")
        entry = ctk.CTkEntry(line, width=420, height=42, corner_radius=21, border_width=1,
                             border_color=LINE, fg_color="white", text_color=INK,
                             font=self.font(14), placeholder_text="مثلًا: أصير طبيبة أطفال في جازان",
                             placeholder_text_color=SAGE, justify="right")
        entry.pack(side="right")
        note = self.text(inner, "", 13, FOREST, True)

        def throw():
            dream = entry.get().strip()
            if not dream:
                note.configure(text="اكتبي حلمك أول", text_color=OUD)
                return
            amend_trip(self.trip_id, {"dr": dream})
            note.configure(text="رميتي قارورتك، وبتطفو في «بحر الأحلام» على لوحة المرشدة.",
                           text_color=FOREST)
        self.button(line, "ارمي القارورة", throw, "green").pack(side="right", padx=(0, 10))
        note.pack(fill="x", pady=(8, 0))

    # ---------- تذكرة الرحلة ----------

    def save_ticket(self):
        result = self.result
        if result is None:
            return
        name, track = self.user_name or "زائرة", result["best"]
        seed = 0
        for ch in name + track:
            seed = (seed * 31 + ord(ch)) % 1000003
        gate = "B" + str(ALL.index(track) + 1)
        seat = str(1 + seed % 28) + "ABCDEF"[seed % 6]
        flight = "BSL-" + str(2600 + seed % 100)
        percent = round(track_points(self.answers, result["top"]) / 8 * 100)

        W, H = 1400, 560
        img = Image.new("RGB", (W, H), CREAM)
        g = ImageDraw.Draw(img)
        g.rounded_rectangle([20, 20, W - 20, H - 20], 36, fill=PAPER, outline=LINE, width=3)
        g.rounded_rectangle([20, 20, W - 20, 130], 36, fill=FOREST)
        g.rectangle([20, 100, W - 20, 130], fill=FOREST)
        draw_text(g, (W - 70, 52), "تذكرة رحلة بوصلة", image_font(True, 46, True), CREAM)
        g.text((70, 62), "BOSLA  BOARDING PASS", font=image_font(True, 28), fill=BEIGE)
        stub = 450
        for y in range(150, H - 40, 22):
            g.line([stub, y, stub, y + 11], fill=LINE, width=3)
        draw_text(g, (W - 70, 170), "البحّارة", image_font(False, 26), MUTED)
        draw_text(g, (W - 70, 206), name, image_font(True, 54, True), INK)
        draw_text(g, (W - 70, 300), "الوجهة", image_font(False, 26), MUTED)
        draw_text(g, (W - 70, 336), "جزيرة " + SHORT[track][0], image_font(True, 54, True),
                  TCOL[track])
        boxes = [("البوابة", gate), ("المقعد", seat), ("الرحلة", flight),
                 ("قوة الرياح", str(percent) + "%")]
        x = W - 70
        for label, value in boxes:
            draw_text(g, (x, 440), label, image_font(False, 24), MUTED)
            g.text((x, 474), value, font=image_font(True, 38), fill=FOREST, anchor="ra")
            x -= 220
        logo = os.path.join(BASE, "assets", "logo.png")
        if os.path.isfile(logo):
            mark = Image.open(logo).convert("RGBA")
            mark.thumbnail((190, 190))
            img.paste(mark, (235 - mark.width // 2, 165), mark)
        draw_text(g, (235, 390), datetime.now().strftime("%Y-%m-%d"), image_font(True, 28), INK,
                  "ma")
        draw_text(g, (235, 436), "فريق سُهيل · قروب 5 · كلاس 101", image_font(False, 22), MUTED,
                  "ma")

        folder = os.path.join(os.path.expanduser("~"), "Downloads")
        if not os.path.isdir(folder):
            folder = HERE
        path = os.path.join(folder, "بوصلة-تذكرة-" + name + ".png")
        try:
            img.save(path)
        except OSError:
            path = os.path.join(HERE, "bosla-ticket.png")
            img.save(path)
        self.result_msg.configure(text="انحفظت التذكرة في: " + path)
        try:
            if sys.platform == "win32":
                os.startfile(path)
            else:
                webbrowser.open("file://" + path)
        except Exception:
            pass

    # ---------- الحفظ في دفتر القبطان ----------

    def book_form(self):
        for child in self.book_box.winfo_children():
            child.destroy()
        box = self.card(self.book_box)
        box.pack(fill="x", pady=(10, 0))
        inner = self.inside(box)
        self.heading(inner, "احفظي رحلتك في دفتر القبطان", 20).pack(fill="x")
        self.text(inner, "اختاري رمز من 4 أرقام وتذكريه، وارجعي لرحلاتك من صفحة «دفتر القبطان».",
                  13, MUTED).pack(fill="x", pady=(2, 10))
        line = self.row(inner)
        line.pack(fill="x")
        name = ctk.CTkEntry(line, width=220, height=42, corner_radius=21, border_width=1,
                            border_color=LINE, fg_color="white", text_color=INK,
                            font=self.font(14), justify="right")
        name.insert(0, self.user_name)
        name.pack(side="right")
        code = ctk.CTkEntry(line, width=140, height=42, corner_radius=21, border_width=1,
                            border_color=LINE, fg_color="white", text_color=INK,
                            font=self.font(14), placeholder_text="الرمز", justify="center",
                            placeholder_text_color=SAGE)
        code.pack(side="right", padx=(0, 10))
        note = self.text(inner, "", 13, FOREST, True, wrap=800)

        def save():
            n, c = name.get().strip(), code.get().strip()
            if not n or len(c) != 4 or not c.isdigit():
                note.configure(text="اكتبي اسمك ورمز من 4 أرقام", text_color=OUD)
                return
            result = self.result
            points = {}
            for t in T:
                points[t] = track_points(self.answers, t)
            trip = {"at": int(time.time() * 1000), "b": result["best"], "t": result["top"],
                    "s": result["second"], "d": result["hi"] - result["lo"], "p": points,
                    "tb": 1 if result.get("tb") else 0}
            book_action({"op": "add", "name": n, "code": c, "trip": trip})
            note.configure(text="انحفظت رحلتك في دفترك. ارجعي لها من صفحة «دفتر القبطان» بنفس "
                                "الاسم والرمز.", text_color=FOREST)
        self.button(line, "احفظي", save, "green", 110).pack(side="right", padx=(0, 10))
        note.pack(fill="x", pady=(8, 0))

    # ==================================================
    #   المسارات الخمسة
    # ==================================================

    def show_tracks(self, track=None):
        page = self.new_page("tracks")
        self.heading(page, "المسارات الخمسة", 32).pack(fill="x")
        self.text(page, "مواد كل مسار، وأقوى 5 تخصصات فيه ورواتبها الشهرية.", 15,
                  MUTED).pack(fill="x", pady=(2, 8))
        key = self.row(page)
        key.pack(anchor="e", pady=(0, 6))
        for words, color in [("بداية المشوار", SAGE), ("بعد الخبرة", FOREST),
                             ("متوسط أو نطاق السوق", ROSE)]:
            self.chip(key, words, color, CREAM if color != SAGE else INK).pack(side="right", padx=3)
        self.text(key, "الخط الأسود: متوسط أجر العامل السعودي " + fmt0(SAL_AVG) + " ريال", 12,
                  MUTED).pack(side="right", padx=8)
        target = None
        for t in ALL:
            box = self.card(page)
            box.pack(fill="x", pady=(14, 0))
            if t == track:
                target = box
            inner = self.inside(box)
            self.text(inner, t, 28, TCOL[t], True, True).pack(fill="x")
            subjects, majors = self.tips.get(t, ["", ""])
            self.text(inner, "أبرز المواد: " + subjects, 15, INK, wrap=860).pack(fill="x",
                                                                              pady=(6, 2))
            self.text(inner, "تخصصات بعد الثانوية: " + majors, 14, MUTED, wrap=860).pack(fill="x")
            self.text(inner, "أقوى 5 تخصصات وراتبها الشهري:", 15, OUD, True).pack(fill="x",
                                                                              pady=(12, 4))
            for r in MAJORS[t]:
                line = self.row(inner)
                line.pack(fill="x", pady=4)
                line.grid_columnconfigure(1, weight=1)
                head = self.row(line)
                head.grid(row=0, column=2, sticky="e")
                self.text(head, r["m"], 14, INK, True).pack(anchor="e")
                self.text(head, r["job"], 12, MUTED).pack(anchor="e")
                if r.get("e"):
                    parts = [(r["e"][0], r["e"][1], SAGE), (r["x"][0], r["x"][1], FOREST)]
                    value = "مبتدئ " + k_range(r["e"]) + "  ·  بخبرة " + k_range(r["x"]) + " ريال"
                else:
                    parts = [(r["x"][0], r["x"][1], ROSE)]
                    value = ("متوسط السوق " if r["src"] == "ng" else "نطاق السوق ") + k_range(r["x"]) + " ريال"
                self.range_bar(line, parts, 12).grid(row=0, column=1, sticky="ew", padx=14)
                ctk.CTkLabel(line, text=value, width=250, anchor="w", font=self.font(12),
                             text_color=MUTED).grid(row=0, column=0, sticky="w")
            self.button(inner, "أين تدرسه وتعمل فيه حول العالم", lambda t=t: self.show_atlas(t),
                        "green", 250).pack(anchor="e", pady=(10, 0))
        used = []
        for t in ALL:
            for r in MAJORS[t]:
                if r["src"] not in used:
                    used.append(r["src"])
        used.append("gastat")
        self.text(page, "الأرقام تقريبية بالريال شهريًا. المصادر: " +
                  " · ".join(SRC[s] for s in used if s in SRC), 11, MUTED,
                  wrap=900).pack(fill="x", pady=(14, 0))
        if target is not None:
            self.later(120, self.scroll_to, target)

    # ==================================================
    #   الأطلس
    # ==================================================

    def show_atlas(self, track=None, mode=None):
        if track in ALL:
            self.atlas_track = track
        if mode:
            self.atlas_mode = mode
        page = self.new_page("atlas")
        self.heading(page, "أطلس بوصلة", 32).pack(fill="x")
        self.text(page, "أين تدرسين وأين تشتغلين حول العالم، وجامعات المملكة. اسحبي الكرة "
                        "بالفأرة، وكبّري بالعجلة، واضغطي على أي رقم.", 14, MUTED,
                  wrap=900).pack(fill="x", pady=(2, 10))
        tabs = self.row(page)
        tabs.pack(fill="x")
        for t in ALL:
            self.pill(tabs, SHORT[t][0], lambda t=t: self.show_atlas(t),
                      t == self.atlas_track).pack(side="right", padx=(0, 6))
        modes = self.row(page)
        modes.pack(fill="x", pady=(8, 0))
        for key, words in [("study", "أين أدرس؟"), ("jobs", "أين أعمل؟"), ("saudi", "في السعودية")]:
            b = ctk.CTkButton(modes, text=words, height=34, corner_radius=17, width=110,
                              border_width=1, font=self.font(13, True),
                              fg_color=OUD if key == self.atlas_mode else "transparent",
                              hover_color=OUD_DARK if key == self.atlas_mode else BEIGE,
                              text_color=CREAM if key == self.atlas_mode else OUD,
                              border_color=OUD,
                              command=lambda key=key: self.show_atlas(None, key))
            b.pack(side="right", padx=(0, 6))
        self.atlas_view = AtlasView(self, page, self.atlas_track, self.atlas_mode)
        self.majors_section(page, self.atlas_track, compact=False)

    # ==================================================
    #   دفتر القبطان
    # ==================================================

    def show_book(self):
        page = self.new_page("book")
        self.heading(page, "دفتر القبطان", 32).pack(fill="x")
        self.text(page, "اكتبي اسمك والرمز اللي اخترتيه، وشوفي رحلاتك السابقة وكيف تغيّرت "
                        "بوصلتك.", 15, MUTED, wrap=860).pack(fill="x", pady=(2, 12))
        box = self.card(page)
        box.pack(fill="x")
        inner = self.inside(box)
        line = self.row(inner)
        line.pack(fill="x")
        name = ctk.CTkEntry(line, width=240, height=42, corner_radius=21, border_width=1,
                            border_color=LINE, fg_color="white", text_color=INK,
                            font=self.font(14), placeholder_text="الاسم",
                            placeholder_text_color=SAGE, justify="right")
        if self.user_name:
            name.insert(0, self.user_name)
        name.pack(side="right")
        code = ctk.CTkEntry(line, width=150, height=42, corner_radius=21, border_width=1,
                            border_color=LINE, fg_color="white", text_color=INK,
                            font=self.font(14), placeholder_text="الرمز (4 أرقام)",
                            placeholder_text_color=SAGE, justify="center")
        code.pack(side="right", padx=(0, 10))
        results = self.row(page)

        def open_book():
            for child in results.winfo_children():
                child.destroy()
            n, c = " ".join(name.get().split()), code.get().strip()
            if not n or len(c) != 4 or not c.isdigit():
                self.text(results, "اكتبي اسمك ورمز من 4 أرقام", 14, OUD, True).pack(fill="x",
                                                                                pady=10)
                return
            trips = book_action({"op": "get", "name": n, "code": c}).get("trips", [])
            self.book_trips(results, n, trips)
        self.button(line, "افتحي الدفتر", open_book, "green").pack(side="right", padx=(0, 10))
        code.bind("<Return>", lambda event: open_book())
        self.text(inner, "احفظي رحلتك من صفحة النتيجة بزر «احفظي في دفتر القبطان»، وارجعي هنا "
                         "بنفس الاسم والرمز.", 13, MUTED, wrap=820).pack(fill="x", pady=(10, 0))
        results.pack(fill="x", pady=(14, 0))

    def book_trips(self, parent, name, trips):
        if not trips:
            self.text(parent, "ما لقينا رحلات بهذا الاسم والرمز. تأكدي من الرمز، أو احفظي أول رحلة "
                              "من صفحة النتيجة.", 14, MUTED, wrap=820).pack(fill="x")
            return
        first, last = trips[0], trips[-1]
        if len(trips) == 1:
            summary = "هذي أول رحلة في دفترك. ارجعي بعد فترة وجرّبي مرة ثانية وشوفي هل تتغير بوصلتك."
        elif first["b"] == last["b"]:
            summary = ("بوصلتك ثابتة على جزيرة " + SHORT[last["b"]][0] + " في " + str(len(trips)) +
                       " رحلات.")
        else:
            summary = ("بوصلتك تغيّرت من جزيرة " + SHORT[first["b"]][0] + " إلى جزيرة " +
                       SHORT[last["b"]][0] + ".")
        self.text(parent, name + "، " + summary, 16, FOREST, True, wrap=860).pack(fill="x",
                                                                                pady=(0, 8))
        for trip in reversed(trips):
            box = self.card(parent)
            box.pack(fill="x", pady=4)
            inner = self.inside(box, 22, 14)
            top = self.row(inner)
            top.pack(fill="x")
            self.text(top, SHORT[trip["b"]][0], 17, TCOL.get(trip["b"], FOREST), True,
                      True).pack(side="right")
            if trip.get("tb"):
                self.chip(top, "حُسمت بسؤال الحسم", BEIGE, OUD).pack(side="right", padx=8)
            when = datetime.fromtimestamp(trip.get("at", 0) / 1000).strftime("%Y-%m-%d  %H:%M")
            self.text(top, when, 12, MUTED).pack(side="left")
            strip = ctk.CTkFrame(inner, fg_color=BEIGE, height=12, corner_radius=6)
            strip.pack(fill="x", pady=(8, 0))
            start = 0.0
            for t in T:
                share = (trip.get("p", {}).get(t, 0)) / 8
                if share > 0:
                    seg = ctk.CTkFrame(strip, fg_color=TCOL[t], corner_radius=0, height=12)
                    seg.place(relx=1 - start, rely=0, relwidth=share, relheight=1, anchor="ne")
                    start += share
        key = self.row(parent)
        key.pack(anchor="e", pady=(8, 0))
        for t in T:
            self.chip(key, SHORT[t][0], TCOL[t]).pack(side="right", padx=3)

    # ==================================================
    #   برنامج بايثون: برنامج البنات نفسه يشتغل هنا
    # ==================================================

    def show_python(self):
        page = self.new_page("python")
        self.heading(page, "برنامج بايثون مباشر", 32).pack(fill="x")
        self.text(page, "هذا برنامج بوصلة نفسه: بايثون يشغّل دوال البنات الحين، وأنتِ تكتبين "
                        "الإجابات تحت.", 15, MUTED, wrap=860).pack(fill="x", pady=(2, 12))
        body = self.row(page)
        body.pack(fill="both", expand=True)
        body.grid_columnconfigure(0, weight=1)
        term = ctk.CTkFrame(body, fg_color=NIGHT, corner_radius=18)
        term.grid(row=0, column=0, sticky="nsew")
        self.term_text = ctk.CTkTextbox(term, height=440, fg_color=NIGHT, text_color=CREAM,
                                        font=self.font(15), wrap="word", border_width=0)
        self.term_text.pack(fill="both", expand=True, padx=14, pady=(14, 6))
        self.term_text.tag_config("r", justify="right")
        self.term_text.tag_config("in", justify="right", foreground="#E3C48A")
        line = self.row(term)
        line.pack(fill="x", padx=14, pady=(0, 14))
        self.term_entry = ctk.CTkEntry(line, height=40, corner_radius=20, border_width=1,
                                       border_color=SAGE, fg_color=FOREST_DARK,
                                       text_color=CREAM, font=self.font(15), justify="right",
                                       placeholder_text="اكتبي هنا واضغطي Enter",
                                       placeholder_text_color=SAGE)
        self.term_entry.pack(side="right", fill="x", expand=True)
        self.term_entry.bind("<Return>", lambda event: self.send_program())
        ctk.CTkButton(line, text="إرسال", width=90, height=40, corner_radius=20,
                      fg_color=CREAM, hover_color=BEIGE, text_color=FOREST,
                      font=self.font(14, True), command=self.send_program).pack(side="right",
                                                                              padx=(0, 8))

        side = self.card(body)
        side.grid(row=0, column=1, sticky="ns", padx=(14, 0))
        inner = self.inside(side, 18, 18)
        self.text(inner, "الدالة اللي تشتغل الحين", 14, OUD, True).pack(fill="x", pady=(0, 6))
        owners = [("show_welcome()", "تولين"), ("main()", "تولين"), ("run_test()", "لجين"),
                  ("ask_question()", "لجين"), ("add_points()", "وجود"),
                  ("find_best_track()", "وجود"), ("show_results()", "الين"),
                  ("track_tips()", "الين")]
        self.fn_rows = {}
        for fn, who in owners:
            item = ctk.CTkFrame(inner, fg_color="transparent", corner_radius=10)
            item.pack(fill="x", pady=2)
            ctk.CTkLabel(item, text=fn, font=self.font(13, True), text_color=FOREST,
                         anchor="w").pack(side="left", padx=8, pady=4)
            ctk.CTkLabel(item, text=who, font=self.font(12), text_color=MUTED).pack(side="right",
                                                                                padx=8)
            self.fn_rows[fn] = item
        buttons = self.row(page)
        buttons.pack(fill="x", pady=(12, 0))
        self.button(buttons, "تشغيل من جديد", lambda: self.start_program([]), "green").pack(
            side="right")
        self.button(buttons, "تشغيل بإجابات مثال", self.sample_program, "soft", 170).pack(
            side="right", padx=(0, 10))
        self.start_program([])

    def sample_program(self):
        answers = ["سارة", "1"] + [str(k + 1) for k in CONTENT["SAMPLE"]] + ["3"]
        self.start_program(answers)

    def start_program(self, typed):
        self.stop_program()
        self.sim_id = start_session()
        self.sim_v = -1
        self.sim_queue = list(typed)
        self.sim_typing = False
        self.poll_program()

    def stop_program(self):
        if self.sim_id:
            session = SESSIONS.pop(self.sim_id, None)
            if session is not None:
                session["stop"] = True
        self.sim_id = None

    def send_program(self, words=None):
        session = SESSIONS.get(self.sim_id)
        if session is None:
            return
        if words is None:
            words = self.term_entry.get()
            self.term_entry.delete(0, "end")
        session["answers"].put(words)

    def poll_program(self):
        if self.screen != "python" or not self.sim_id:
            return
        session = SESSIONS.get(self.sim_id)
        if session is None:
            return
        snap = session_snapshot(session)
        if snap["v"] != self.sim_v:
            self.sim_v = snap["v"]
            self.term_text.configure(state="normal")
            self.term_text.delete("1.0", "end")
            for line in snap["lines"]:
                self.term_text.insert("end", line["t"], "r")
                if line["k"] == "prompt" and line["a"] is not None:
                    self.term_text.insert("end", " " + line["a"], "in")
                self.term_text.insert("end", "\n", "r")
            self.term_text.configure(state="disabled")
            self.term_text.see("end")
            current = snap["lines"][-1]["f"] if snap["lines"] else ""
            for fn in self.fn_rows:
                self.fn_rows[fn].configure(fg_color=BEIGE if fn == current else "transparent")
        if snap["waiting"] and self.sim_queue and not self.sim_typing:
            self.sim_typing = True
            words = self.sim_queue.pop(0)

            def type_it():
                self.sim_typing = False
                self.send_program(words)
            self.later(500, type_it)
        self.later(150, self.poll_program)

    # ==================================================
    #   مراحل المشروع
    # ==================================================

    def show_journey(self):
        page = self.new_page("journey")
        self.heading(page, "مراحل بناء المشروع", 32).pack(fill="x", pady=(0, 6))
        stages = [
            ("الفكرة والاعتماد",
             "اخترنا مشكلة حقيقية يعيشها طلاب أول ثانوي: اختيار المسار للسنة الجاية. كتبنا نموذج "
             "الفكرة بالمشكلة والمستخدمين والمميزات الثلاث والميزة الإبداعية، وأرسلناه للمدربة.",
             ["المستخدمون: طلاب أول ثانوي وأهاليهم والمرشد الطلابي",
              "الميزة الإبداعية: قاعدة المسار العام لما يتقارب أعلى مسارين"],
             "الفريق كامل، وتولين جمعت النموذج",
             "# Group 5 - Team Suhail\nProject : Bosla - Track Compass\nProblem : students are unsure\n"
             "          which track fits them\nUsers   : first-year secondary\n"
             "Features: quiz · % per track · tips"),
            ("الخوارزمية والمخطط الانسيابي",
             "قسمنا المشكلة لست أجزاء، وكتبنا خطوات الخوارزمية، ورسمنا مخطط انسيابي واحد للبرنامج "
             "كامل فيه كل القرارات والحلقات. وبعد ملاحظات المدربة عدّلنا:",
             ["نتحقق من الإجابة كنص قبل int()", "الاختيار str في كل مكان", "total = مجموع النقاط",
              "جربنا قاعدة المسار العام على 10 حالات"],
             "لجين للمخطط، ووجود للمراجعة", None),
            ("كود بايثون",
             "ثمان دوال، كل بنت كتبت دالتين وتشرحها بنفسها. البيانات في قاموس للنقاط وقائمة للأسئلة، "
             "والبرنامج يستخدم الحلقات والشروط والمدخلات والمخرجات.",
             ["تولين: show_welcome و main", "لجين: ask_question و run_test",
              "وجود: add_points و find_best_track", "الين: show_results و track_tips"], "",
             "# كتبتها: لجين\ndef ask_question(question):\n    print(question[\"text\"])\n"
             "    number = 1\n    for option in question[\"options\"]:\n"
             "        print(number, \"-\", option)\n        number += 1\n"
             "    answer = input(\"اختر 1 أو 2 أو 3 أو 4: \")\n"
             "    while answer not in [\"1\", \"2\", \"3\", \"4\"]:\n"
             "        answer = input(\"إجابة غير صحيحة، اكتب رقم من 1 إلى 4: \")\n"
             "    return int(answer) - 1"),
            ("الهوية البصرية والواجهة",
             "صممنا الشعار والألوان والخطوط، وبنينا الموقع والنافذة بنفس الهوية. النافذة تعرض نفس "
             "الأسئلة ونفس طريقة الحساب بدوال البنات.", [], "الين للهوية، ووجود للواجهة", None),
            ("الاختبار والعرض",
             "جربنا البرنامج بإجابات غلط مثل حرف أو رقم 5، وتأكدنا إنه ما يطيح. وجربنا قاعدة المسار "
             "العام على حالات مختلفة، وبعدها جهزنا البوستر والعرض.",
             ["«a» ← يرجع يسأل", "«5» ← يرجع يسأل", "5·2·1·0 ← علوم الحاسب",
              "4·3·1·0 ← المسار العام"], "الفريق كامل", None),
        ]
        for k in range(len(stages)):
            title, words, chips, by, code = stages[k]
            box = self.card(page)
            box.pack(fill="x", pady=(14, 0))
            inner = self.inside(box)
            top = self.row(inner)
            top.pack(fill="x")
            ctk.CTkLabel(top, text=str(k + 1), width=38, height=38, corner_radius=19,
                         fg_color=FOREST, text_color=CREAM,
                         font=self.font(16, True)).pack(side="right")
            self.heading(top, title, 22).pack(side="right", padx=12)
            self.text(inner, words, 15, INK, wrap=860).pack(fill="x", pady=(8, 6))
            for c in chips:
                self.text(inner, "•  " + c, 14, FOREST, True, wrap=860).pack(fill="x", pady=1)
            if k == 3:
                colors = self.row(inner)
                colors.pack(anchor="e", pady=6)
                for name, color in [("أخضر غابي", FOREST), ("عودي", OUD), ("بيج دافئ", BEIGE),
                                    ("أخضر مريمي", SAGE), ("بيج وردي", ROSE), ("كريمي", CREAM)]:
                    dark = color in [FOREST, OUD, ROSE]
                    self.chip(colors, name + "  " + color, color, CREAM if dark else INK).pack(
                        side="right", padx=3)
            if code:
                lines = code.count("\n") + 1
                block = ctk.CTkTextbox(inner, height=22 * lines + 20, fg_color=NIGHT,
                                       text_color=CREAM, font=ctk.CTkFont(family="Consolas",
                                                                          size=14),
                                       wrap="none", border_width=0, activate_scrollbars=False)
                block.insert("1.0", code)
                block.configure(state="disabled")
                block.pack(fill="x", pady=(8, 0))
            if by:
                self.text(inner, by, 13, MUTED).pack(fill="x", pady=(8, 0))
            if k == 1:
                flow = site_image("flowchart.jpg")
                if os.path.isfile(flow):
                    img = Image.open(flow).convert("RGB")
                    w = 760
                    h = int(img.height * w / img.width)
                    pic = self.picture(inner, img.resize((w, h), Image.LANCZOS), w, h)
                    pic.pack(pady=(10, 0))
                    pic.configure(cursor="hand2")
                    pic.bind("<Button-1>", lambda event: self.open_flowchart())
                    self.button(inner, "كبّري المخطط", self.open_flowchart, "soft").pack(
                        anchor="e", pady=(8, 0))

    def open_flowchart(self):
        win = ctk.CTkToplevel(self)
        win.title("المخطط الانسيابي لبرنامج بوصلة")
        win.geometry("1300x860")
        win.configure(fg_color=CREAM)
        frame = ctk.CTkScrollableFrame(win, fg_color=CREAM)
        frame.pack(fill="both", expand=True)
        img = Image.open(site_image("flowchart.jpg")).convert("RGB")
        w = 1240
        h = int(img.height * w / img.width)
        image = ctk.CTkImage(light_image=img.resize((w, h), Image.LANCZOS), size=(w, h))
        win.flow_image = image
        ctk.CTkLabel(frame, image=image, text="").pack(padx=10, pady=10)
        win.after(200, win.lift)

    # ==================================================
    #   لوحة المرشدة
    # ==================================================

    def sample_log(self):
        # عينة تجريبية مثل الموقع: 28 طالبة بإجابات تميل لمسار
        seed = [11]

        def rnd():
            seed[0] = (seed[0] * 16807) % 2147483647
            return seed[0] / 2147483647
        out, now = [], int(time.time() * 1000)
        for k in range(28):
            lean = int(rnd() * 4)
            answers = []
            for q in questions:
                if rnd() < 0.55:
                    answers.append(q["tracks"].index(T[lean]))
                else:
                    answers.append(int(rnd() * 4))
            sc = {}
            for t in T:
                sc[t] = track_points(answers, t)
            top = max(T, key=lambda t: sc[t])
            second = max([t for t in T if t != top], key=lambda t: sc[t])
            d = sc[top] - sc[second]
            item = {"n": "طالبة " + str(k + 1), "a": answers, "b": GEN if d <= 1 else top,
                    "t": top, "s": second, "d": d, "at": now - (28 - k) * 360000}
            if k < len(CONTENT["SAMPLE_DREAMS"]):
                item["dr"] = CONTENT["SAMPLE_DREAMS"][k]
            out.append(item)
        return out

    def show_board(self):
        page = self.new_page("board")
        top = self.row(page)
        top.pack(fill="x")
        self.heading(top, "لوحة المرشدة", 32).pack(side="right")
        self.board_clock = self.text(top, "", 20, OUD, True)
        self.board_clock.pack(side="left")
        self.text(page, "المغادرون من ميناء بوصلة", 15, MUTED).pack(fill="x", pady=(0, 10))
        tools = self.row(page)
        tools.pack(fill="x")
        self.button(tools, "اعرضي عينة تجريبية" if not self.board_demo else "ارجعي للسجل الحقيقي",
                    self.toggle_demo, "soft", 180).pack(side="right")
        self.button(tools, "تصفير السجل", self.board_reset, "ghost").pack(side="right",
                                                                        padx=(0, 10))
        self.board_note = self.text(page, "", 13, OUD, True)
        self.board_note.pack(fill="x", pady=(6, 0))
        self.board_body = self.row(page)
        self.board_body.pack(fill="x")
        self.board_count = -1
        self.board_tick()

    def toggle_demo(self):
        self.board_demo = not self.board_demo
        self.show_board()

    def board_reset(self):
        if not self.reset_armed:
            self.reset_armed = True
            self.board_note.configure(text="متأكدة؟ اضغطي «تصفير السجل» مرة ثانية خلال 4 ثواني.")
            self.later(4000, self.cancel_reset)
            return
        reset_log()
        self.reset_armed = False
        self.board_note.configure(text="انمسح سجل المعرض.")
        self.board_count = -1

    def cancel_reset(self):
        self.reset_armed = False
        if self.screen == "board":
            self.board_note.configure(text="")
        elif self.stats_widgets is not None:
            self.stats_widgets["reset"].configure(text="تصفير السجل", fg_color="transparent",
                                                  text_color=MUTED, hover_color=BEIGE,
                                                  border_color=LINE)

    def board_tick(self):
        if self.screen != "board":
            return
        self.board_clock.configure(text=datetime.now().strftime("%H:%M:%S"))
        if self.board_demo:
            log = self.sample_log()
        else:
            with LOG_LOCK:
                log = load_log()["log"]
        if len(log) != self.board_count:
            self.board_count = len(log)
            self.draw_board(log)
        self.later(1000, self.board_tick)

    def draw_board(self, log):
        for child in self.board_body.winfo_children():
            child.destroy()
        body = self.board_body
        n = len(log)

        # جدول المغادرين
        box = self.card(body, NIGHT)
        box.pack(fill="x", pady=(12, 0))
        inner = self.inside(box, 22, 18)
        grid = self.row(inner)
        grid.pack(fill="x")
        heads = ["الوقت", "البحّار", "الوجهة", "البوابة", "الحالة"]
        widths = [3, 2, 1, 2, 1]
        for c in range(5):
            grid.grid_columnconfigure(c, weight=widths[c])
        for k in range(5):
            ctk.CTkLabel(grid, text=heads[k], font=self.font(13, True), text_color=SAGE,
                         anchor="e").grid(row=0, column=4 - k, sticky="ew", padx=6, pady=(0, 6))
        rows = []
        for v in reversed(log[-6:]):
            when = datetime.fromtimestamp(v.get("at", 0) / 1000).strftime("%H:%M")
            rows.append([when, v["n"], "جزيرة " + SHORT[v["b"]][0], "B" + str(ALL.index(v["b"]) + 1),
                         "أبحرت"])
        while len(rows) < 6:
            rows.append(["--:--", "·····", "·····", "--", "بانتظار البحّار"])
        for r in range(6):
            for k in range(5):
                color = "#E3C48A" if k == 0 else (SAGE if rows[r][4] != "أبحرت" and k > 0 else CREAM)
                if k == 4 and rows[r][4] == "أبحرت":
                    color = "#9FD3A5"
                ctk.CTkLabel(grid, text=rows[r][k], font=self.font(15, True), text_color=color,
                             fg_color=FOREST_DARK, corner_radius=6, anchor="e", padx=8).grid(
                    row=r + 1, column=4 - k, sticky="ew", padx=3, pady=3)

        # المؤشرات
        count = {}
        for t in ALL:
            count[t] = 0
        for v in log:
            count[v["b"]] = count.get(v["b"], 0) + 1
        top = max(ALL, key=lambda t: count[t])
        close = len([v for v in log if v["d"] <= 1])
        avg = sum(v["d"] for v in log) / n if n else 0
        kpis = self.row(body)
        kpis.pack(fill="x", pady=(14, 0))
        for c in range(4):
            kpis.grid_columnconfigure(c, weight=1, uniform="kpi")
        cards = [(str(n), "رحلة" + ("  (عينة تجريبية)" if self.board_demo else "")),
                 (SHORT[top][0] if n else "—", "الجزيرة الأكثر وصولًا"),
                 (str(round(close / n * 100)) + "%" if n else "—", "بوصلتهم متقاربة"),
                 ("%.1f" % avg if n else "—", "متوسط ثبات البوصلة من 8")]
        for k in range(4):
            c = self.card(kpis)
            c.grid(row=0, column=3 - k, sticky="nsew", padx=5)
            inner = self.inside(c, 18, 14)
            self.text(inner, cards[k][0], 28, FOREST, True, True).pack(fill="x")
            self.text(inner, cards[k][1], 13, MUTED).pack(fill="x")

        # توزيع الجزر ويحتاجون جلسة إرشاد
        two = self.row(body)
        two.pack(fill="x", pady=(14, 0))
        two.grid_columnconfigure(0, weight=1, uniform="two")
        two.grid_columnconfigure(1, weight=1, uniform="two")
        dist = self.card(two)
        dist.grid(row=0, column=1, sticky="nsew", padx=(5, 0))
        inner = self.inside(dist, 22, 18)
        self.heading(inner, "توزيع الجزر", 20).pack(fill="x", pady=(0, 6))
        for t in ALL:
            p = count[t] / n * 100 if n else 0
            line = self.row(inner)
            line.pack(fill="x", pady=3)
            line.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(line, text=SHORT[t][0], width=120, anchor="e", font=self.font(13, True),
                         text_color=INK).grid(row=0, column=2, sticky="e")
            self.bar(line, p / 100, TCOL[t], 12).grid(row=0, column=1, sticky="ew", padx=10)
            ctk.CTkLabel(line, text=str(count[t]) + " · " + str(round(p)) + "%", width=70,
                         anchor="w", font=self.font(12, True), text_color=MUTED).grid(row=0,
                                                                                    column=0)
        follow = self.card(two)
        follow.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        inner = self.inside(follow, 22, 18)
        self.heading(inner, "يحتاجون جلسة إرشاد", 20).pack(fill="x")
        self.text(inner, "الطلاب اللي تقاربت عندهم أعلى جزيرتين (فرق نقطة أو أقل).", 12,
                  MUTED, wrap=380).pack(fill="x", pady=(0, 6))
        need = [v for v in log if v["d"] <= 1][-12:]
        if not need:
            self.text(inner, "ما فيه أحد يحتاج جلسة إرشاد للحين.", 14, INK).pack(fill="x")
        for v in reversed(need):
            line = self.row(inner)
            line.pack(fill="x", pady=2)
            self.text(line, v["n"], 14, INK, True).pack(side="right")
            self.text(line, "بين " + SHORT[v["t"]][0] + " و" + SHORT[v["s"]][0], 13, MUTED).pack(
                side="right", padx=10)
            self.text(line, datetime.fromtimestamp(v.get("at", 0) / 1000).strftime("%H:%M"), 12,
                      MUTED).pack(side="left")

        # خريطة الإجابات لكل سؤال
        heat = self.card(body)
        heat.pack(fill="x", pady=(14, 0))
        inner = self.inside(heat, 22, 18)
        self.heading(inner, "خريطة الإجابات لكل سؤال", 20).pack(fill="x")
        self.text(inner, "كل خانة نسبة من اختار هذا الخيار، ولونها لون الجزيرة اللي يقود لها.", 12,
                  MUTED).pack(fill="x", pady=(0, 8))
        grid = self.row(inner)
        grid.pack(fill="x")
        grid.grid_columnconfigure(4, weight=3)
        for c in range(4):
            grid.grid_columnconfigure(c, weight=2, uniform="heat")
        for i in range(len(questions)):
            q = questions[i]
            ctk.CTkLabel(grid, text=str(i + 1) + ". " + q["text"], font=self.font(12, True),
                         text_color=INK, anchor="e", justify="right", wraplength=260).grid(
                row=i, column=4, sticky="e", padx=(8, 0), pady=3)
            for k in range(4):
                chosen = len([v for v in log if len(v.get("a", [])) > i and v["a"][i] == k])
                p = chosen / n if n else 0
                color = mix(PAPER, TCOL[q["tracks"][k]], 0.12 + p * 0.88 if n else 0.08)
                dark = p > 0.45
                label = q["options"][k]
                if len(label) > 24:
                    label = label[:24] + "…"
                ctk.CTkLabel(grid, text=str(round(p * 100)) + "%\n" + label, fg_color=color,
                             corner_radius=8, text_color=CREAM if dark else INK,
                             font=self.font(11, True), height=46, wraplength=170).grid(
                    row=i, column=3 - k, sticky="nsew", padx=2, pady=2)

        # بحر الأحلام ورمز الجوالات
        two = self.row(body)
        two.pack(fill="x", pady=(14, 0))
        two.grid_columnconfigure(0, weight=1)
        sea = self.card(two, FOREST)
        sea.grid(row=0, column=0, sticky="nsew")
        inner = self.inside(sea, 22, 18)
        self.text(inner, "بحر الأحلام", 22, CREAM, True, True).pack(fill="x")
        dreams = [v for v in log if v.get("dr")][-12:]
        if not dreams:
            self.text(inner, "لما تكتب الطالبات أحلامهن في صفحة النتيجة، تطفو قواريرهن هنا.", 13,
                      BEIGE, wrap=520).pack(fill="x", pady=(6, 0))
        flow = self.row(inner)
        flow.pack(fill="x", pady=(8, 0))
        for k in range(len(dreams)):
            v = dreams[k]
            ctk.CTkLabel(flow, text=v["dr"] + "  ·  " + v["n"], fg_color=FOREST_DARK,
                         text_color=CREAM, corner_radius=14, font=self.font(13, True), padx=12,
                         height=32).grid(row=k // 2, column=1 - k % 2, sticky="e", padx=4, pady=4)
        qr = self.card(two)
        qr.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        inner = self.inside(qr, 22, 18)
        self.text(inner, "جوالات المعرض", 18, FOREST, True, True).pack(fill="x")
        if SERVER["lan"] and qrcode is not None:
            self.picture(inner, qr_image(SERVER["lan"], 180), 180, 180).pack(pady=6)
            self.text(inner, SERVER["lan"], 13, FOREST, True).pack(fill="x")
        else:
            self.text(inner, "شغّلي وضع المعرض، ويطلع هنا رمز QR تمسحه الجوالات.", 13, MUTED,
                      wrap=220).pack(fill="x", pady=(6, 8))
            self.button(inner, "شغّلي وضع المعرض", lambda: self.run_site(True), "green", 170).pack(
                anchor="e")

    # ==================================================
    #   عن المشروع
    # ==================================================

    def show_about(self):
        page = self.new_page("about")
        self.heading(page, "عن المشروع", 32).pack(fill="x")
        self.text(page, "مشروع التخرج لمادة بايثون: برنامج يساعد طلاب أول ثانوي يختارون مسارهم "
                        "للسنة الجاية من بين المسار العام وعلوم الحاسب والهندسة والصحة والحياة "
                        "وإدارة الأعمال والشرعي.", 15, MUTED, wrap=880).pack(fill="x", pady=(4, 12))
        team = self.card(page)
        team.pack(fill="x")
        inner = self.inside(team)
        self.heading(inner, "فريق سُهيل · قروب 5 · كلاس 101", 20).pack(fill="x", pady=(0, 6))
        for name, role, fns in [("تولين ملكدي (القائدة)", "القائدة", "show_welcome() · main()"),
                                ("لجين معافا", "الملّاحة", "ask_question() · run_test()"),
                                ("وجود القاضي", "حارسة البوصلة", "add_points() · find_best_track()"),
                                ("الين فاسخ", "راسمة الخرائط", "show_results() · track_tips()")]:
            line = self.row(inner)
            line.pack(fill="x", pady=3)
            self.text(line, name, 15, OUD, True).pack(side="right")
            self.text(line, role, 13, MUTED).pack(side="right", padx=10)
            ctk.CTkLabel(line, text=fns, font=self.font(13, True), text_color=FOREST).pack(
                side="left")

        built = self.card(page)
        built.pack(fill="x", pady=(14, 0))
        inner = self.inside(built)
        self.heading(inner, "وش المبني ببايثون", 20).pack(fill="x", pady=(0, 6))
        rows = [("الأسئلة الثمانية والتحقق من الإجابة", "Built in Python"),
                ("حساب النقاط والنسب وقاعدة المسار العام", "Built in Python"),
                ("نصائح المسارات الخمسة والقائمة الرئيسية", "Built in Python"),
                ("نافذة البرنامج بكل صفحاتها (customtkinter)", "Built in Python"),
                ("الكرة الأرضية في الأطلس (numpy و PIL)", "Built in Python"),
                ("سجل المعرض ودفتر القبطان وقارورة الأحلام (bosla_log.json)", "Built in Python"),
                ("خادم الموقع للمتصفح والجوالات (http.server)", "Built in Python"),
                ("الموقع في المتصفح (رابط GitHub Pages)", "HTML · CSS · JS")]
        for words, kind in rows:
            line = self.row(inner)
            line.pack(fill="x", pady=2)
            self.text(line, words, 14, INK).pack(side="right")
            self.chip(line, kind, FOREST if kind.startswith("Built") else ROSE).pack(side="left")

        ai = self.card(page)
        ai.pack(fill="x", pady=(14, 0))
        inner = self.inside(ai)
        self.heading(inner, "أدوات الذكاء الاصطناعي", 20).pack(fill="x")
        self.text(inner, "كود بايثون الأساسي كتبته البنات، وكل وحدة تشرح دالتها. وبطلب من تولين كتب "
                         "Claude نافذة البرنامج وكل صفحاتها، والكرة الأرضية، وخادم الموقع، وتصميم "
                         "الموقع، وأضاف: الأطلس، وأقوى التخصصات ورواتبها، وتذكرة الرحلة، ولوحة "
                         "المرشدة، وصور الجامعات وبطاقات المدن وحاسبة البعثة، وجامعات المملكة، وسؤال "
                         "الحسم، ودفتر القبطان، ويوم في حياة، وبحر الأحلام. وكل رقم مكتوب مصدره، "
                         "والصور من ويكيميديا كومنز برخص حرة ومعها اسم المصوّر. وفي الكود مكتوب فوق "
                         "كل جزء مين كتبه.", 14, INK, wrap=880).pack(fill="x", pady=(6, 0))

        libs = self.card(page)
        libs.pack(fill="x", pady=(14, 0))
        inner = self.inside(libs)
        self.heading(inner, "مكتبات بايثون في البرنامج", 20).pack(fill="x", pady=(0, 6))
        for name, use in LIBRARIES:
            line = self.row(inner)
            line.pack(fill="x", pady=1)
            self.text(line, use, 13, INK).pack(side="right")
            ctk.CTkLabel(line, text=name, font=self.font(13, True), text_color=FOREST).pack(
                side="left")

        expo = self.card(page)
        expo.pack(fill="x", pady=(14, 0))
        inner = self.inside(expo)
        self.heading(inner, "المعرض على هذا الجهاز", 20).pack(fill="x")
        with LOG_LOCK:
            total = load_log()["total"]
        self.text(inner, girls_text(total), 16, INK, True).pack(fill="x", pady=(4, 0))

    # ==================================================
    #   الموقع والمعرض
    # ==================================================

    def show_site(self, message=""):
        page = self.new_page("site")
        self.heading(page, "الموقع والمعرض", 32).pack(fill="x")
        self.text(page, "بايثون يشغّل موقع بوصلة من جهازك عشان يفتح في المتصفح، وفي وضع المعرض "
                        "تفتحه الجوالات على نفس الواي فاي وتوصل نتائجها للوحة المرشدة.", 15, MUTED,
                  wrap=880).pack(fill="x", pady=(4, 14))
        if SITE_URL:
            online = self.card(page, FOREST)
            online.pack(fill="x", pady=(0, 14))
            self.site_online_card(online)

        self.heading(page, "تشغيل الموقع من جهازك (للمعرض)", 22).pack(fill="x", pady=(0, 6))
        status = self.card(page)
        status.pack(fill="x")
        inner = self.inside(status)
        if SERVER["httpd"] is None:
            self.heading(inner, "الموقع مطفي الحين", 22).pack(fill="x")
            line = self.row(inner)
            line.pack(fill="x", pady=(12, 0))
            self.button(line, "شغّلي الموقع على هذا الجهاز", lambda: self.run_site(False),
                        "green", 230).pack(side="right")
            self.button(line, "شغّلي وضع المعرض للجوالات", lambda: self.run_site(True),
                        "soft", 230).pack(side="right", padx=(0, 10))
        else:
            state = "وضع المعرض شغال" if SERVER["network"] else "الموقع شغال على هذا الجهاز"
            self.heading(inner, state, 22).pack(fill="x")
            self.text(inner, "رابط الموقع: " + SERVER["local"], 14, MUTED).pack(fill="x",
                                                                                  pady=(4, 12))
            line = self.row(inner)
            line.pack(fill="x")
            self.button(line, "افتحي الموقع", lambda: self.open_site("home"), "green").pack(
                side="right")
            self.button(line, "لوحة المرشدة في الموقع", lambda: self.open_site("board"), "soft",
                        190).pack(side="right", padx=(0, 10))
            if not SERVER["network"]:
                self.button(line, "حوّليه لوضع المعرض", lambda: self.run_site(True), "soft",
                            170).pack(side="right", padx=(0, 10))
            if SERVER["network"]:
                phone = ctk.CTkFrame(inner, fg_color=CREAM, corner_radius=16)
                phone.pack(fill="x", pady=(16, 0))
                box = self.inside(phone, 22, 16)
                if SERVER["lan"]:
                    row = self.row(box)
                    row.pack(fill="x")
                    if qrcode is not None:
                        self.picture(row, qr_image(SERVER["lan"], 150), 150, 150).pack(
                            side="left")
                    words = self.row(row)
                    words.pack(side="right", fill="x", expand=True)
                    self.text(words, "رابط الجوالات (لازم تكون على نفس الواي فاي)", 14, OUD,
                              True).pack(fill="x")
                    ctk.CTkLabel(words, text=SERVER["lan"], font=self.font(24, True),
                                 text_color=FOREST, anchor="e").pack(fill="x", pady=(2, 8))
                    self.copy_button = self.button(words, "انسخي الرابط", self.copy_link, "soft")
                    self.copy_button.pack(anchor="e")
                    self.text(words, "وإذا طلع تنبيه جدار الحماية في ويندوز، اختاري سماح.", 12,
                              MUTED).pack(fill="x", pady=(8, 0))
                else:
                    self.text(box, "ما لقينا شبكة، فالجوالات ما تقدر توصل. اتصلي بالواي فاي "
                                   "وشغّلي وضع المعرض من جديد.", 14, OUD, wrap=760).pack(fill="x")
            ctk.CTkButton(inner, text="إيقاف الموقع", command=self.stop_site, width=140,
                          height=36, corner_radius=18, fg_color="transparent",
                          hover_color=BEIGE, border_width=1, border_color=OUD,
                          text_color=OUD, font=self.font(13, True)).pack(anchor="e", pady=(16, 0))
        if message:
            self.text(inner, message, 14, OUD, True).pack(fill="x", pady=(10, 0))

        stats = self.card(page)
        stats.pack(fill="x", pady=(14, 0))
        inner = self.inside(stats)
        self.heading(inner, "سجل المعرض", 22).pack(fill="x")
        total = self.text(inner, "", 16, INK, True)
        total.pack(fill="x", pady=(4, 10))
        rows = {}
        for name in ALL:
            line = self.row(inner)
            line.pack(fill="x", pady=3)
            line.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(line, text=name, width=180, anchor="e", font=self.font(13, True),
                         text_color=INK).grid(row=0, column=2, sticky="e")
            strip = self.bar(line, 0, TCOL[name], 12)
            strip.grid(row=0, column=1, sticky="ew", padx=12)
            count = ctk.CTkLabel(line, text="0", width=40, anchor="w", font=self.font(13, True),
                                 text_color=MUTED)
            count.grid(row=0, column=0, sticky="w")
            rows[name] = (strip.fill, count)
        last = self.text(inner, "", 13, MUTED)
        last.pack(fill="x", pady=(10, 0))
        reset = ctk.CTkButton(inner, text="تصفير السجل", command=self.reset_stats, width=130,
                              height=32, corner_radius=16, fg_color="transparent",
                              hover_color=BEIGE, border_width=1, border_color=LINE,
                              text_color=MUTED, font=self.font(12, True))
        reset.pack(anchor="e", pady=(12, 0))
        self.stats_widgets = {"total": total, "rows": rows, "last": last, "reset": reset}
        self.refresh_stats()

    def refresh_stats(self):
        widgets = self.stats_widgets
        if widgets is None:
            return
        with LOG_LOCK:
            data = load_log()
        total = data["total"]
        widgets["total"].configure(text=girls_text(total))
        for name in widgets["rows"]:
            fill, count = widgets["rows"][name]
            number = data["by"].get(name, 0)
            count.configure(text=str(number))
            if total > 0 and number > 0:
                fill.place(relx=1, rely=0, relwidth=number / total, relheight=1, anchor="ne")
            else:
                fill.place_forget()
        if data["last"]:
            widgets["last"].configure(text="آخر رحلة: " + str(data["last"]["name"]) +
                                           "، ونتيجتها " + str(data["last"]["track"]))
        else:
            widgets["last"].configure(text="")

    def reset_stats(self):
        if not self.reset_armed:
            self.reset_armed = True
            self.stats_widgets["reset"].configure(text="متأكدة؟ اضغطي مرة ثانية للمسح",
                                                  fg_color=OUD, text_color=CREAM,
                                                  hover_color=OUD_DARK, border_color=OUD)
            self.later(4000, self.cancel_reset)
            return
        reset_log()
        self.show_site("انمسح سجل المعرض")

    def run_site(self, network):
        if start_server(network):
            webbrowser.open(SERVER["local"] + ("#board" if network else "#home"))
            self.show_site()
        else:
            self.show_site("ما قدرنا نشغّل الموقع. تأكدي إن ملفات الموقع نزلت (يبيلها إنترنت أول مرة) وجربي مرة ثانية.")

    def open_site(self, view):
        if SERVER["httpd"] is None and not start_server(False):
            self.show_site("ما قدرنا نشغّل الموقع. تأكدي إن ملفات الموقع نزلت (يبيلها إنترنت أول مرة) وجربي مرة ثانية.")
            return
        webbrowser.open(SERVER["local"] + "#" + view)
        if self.screen == "site":
            self.show_site()

    def site_online_card(self, online):
        # [AI] بطاقة رابط الموقع على الإنترنت، مع رمز QR
        box = self.inside(online, 26, 20)
        line = self.row(box)
        line.pack(fill="x")
        if qrcode is not None:
            self.picture(line, qr_image(SITE_URL, 150), 150, 150).pack(side="left")
        words = self.row(line)
        words.pack(side="right", fill="x", expand=True)
        self.text(words, "موقع بوصلة على الإنترنت", 24, CREAM, True, True).pack(fill="x")
        self.text(words, "يفتح لأي أحد من الجوال أو الكمبيوتر، بدون تسجيل دخول", 14,
                  BEIGE).pack(fill="x")
        ctk.CTkLabel(words, text=SITE_URL, font=self.font(20, True), text_color=CREAM,
                     anchor="e").pack(fill="x", pady=(6, 10))
        buttons = self.row(words)
        buttons.pack(anchor="e")
        self.button(buttons, "افتحي الموقع", self.open_online, "main").pack(side="right")
        self.online_copy = self.button(buttons, "انسخي الرابط", self.copy_online, "soft")
        self.online_copy.pack(side="right", padx=(0, 10))

    def open_online(self, view="home"):
        # [AI] يفتح موقع بوصلة على الإنترنت، ولو ما عندنا رابط يشغّله من الجهاز
        if SITE_URL:
            webbrowser.open(SITE_URL + "#" + view)
        else:
            self.open_site(view)

    def copy_online(self):
        self.clipboard_clear()
        self.clipboard_append(SITE_URL)
        self.online_copy.configure(text="انتسخ الرابط")

    def stop_site(self):
        stop_server()
        self.show_site("وقف الموقع")

    def copy_link(self):
        self.clipboard_clear()
        self.clipboard_append(SERVER["lan"])
        if self.copy_button is not None:
            self.copy_button.configure(text="انتسخ الرابط")

    def poll_news(self):
        # كل رحلة جديدة من جوال أو متصفح توصل هنا من الطابور TRIP_NEWS
        news = None
        try:
            while True:
                news = TRIP_NEWS.get_nowait()
        except queue.Empty:
            pass
        if news is not None:
            self.news.configure(text="رحلة جديدة من الموقع: " + news["name"] + "، ونتيجتها " +
                                     news["track"])
            self.after(8000, lambda: self.news.configure(text=""))
        if self.screen == "site":
            self.refresh_stats()
        self.after(1500, self.poll_news)

    def start_show(self):
        if self.show is not None:
            try:
                self.show.destroy()
            except Exception:
                pass
        self.show = Presentation(self)



# ==================================================
#   [AI] المكتبات وفايدة كل وحدة (تطلع في صفحة «عن المشروع»)
# ==================================================

LIBRARIES = [
    ("customtkinter", "النافذة وأزرارها وشكلها الحديث"),
    ("PIL", "الصور: الشعار، صور الجامعات، التذكرة، ورسم الكرة"),
    ("numpy", "يحسب ألوان الكرة الأرضية لكل النقاط مرة وحدة"),
    ("arabic_reshaper و bidi", "يوصل الحروف العربية على التذكرة"),
    ("qrcode", "رمز QR لرابط الجوالات في المعرض"),
    ("zoneinfo", "الساعة الحين في مدن الجامعات"),
    ("http.server", "تشغّل موقع بوصلة من الجهاز نفسه"),
    ("threading", "الموقع وبرنامج بايثون يشتغلون بالخلفية والنافذة ما تعلّق"),
    ("queue", "توصل الإجابات والأخبار بين الخيوط"),
    ("json", "تحفظ سجل المعرض وبيانات الأطلس"),
    ("socket", "تعرف رابط الجهاز على الشبكة عشان الجوالات"),
    ("webbrowser", "تفتح الموقع ومواقع الجامعات في المتصفح"),
    ("urllib.parse", "تقرأ رابط كل طلب يوصل للموقع"),
    ("hashlib", "تحول رمز دفتر القبطان لبصمة بدل ما نحفظه"),
    ("datetime و time", "وقت الرحلات وأرقامها المميزة"),
    ("math", "حسابات الكرة والمسافة عن جازان"),
    ("os و sys", "توصل للملفات، وتتابع الدالة اللي تشتغل"),
    ("builtins", "فيها print و input الأصلية"),
    ("subprocess", "تثبت المكتبات أول مرة بس"),
]


# ==================================================
#   [AI] رحلة السفينة في الاختبار
#   السفينة تتحرك مع كل إجابة نحو الجزيرة اللي تتقدم، مثل الموقع
# ==================================================

class Voyage:

    W, H = 900, 210

    def __init__(self, app, parent, width=None):
        self.app = app
        if width:
            self.W = width
        self.frame = ctk.CTkFrame(parent, fg_color=CREAM, corner_radius=20, border_width=1,
                                  border_color=LINE)
        self.scale = widget_scale(app)
        self.w, self.h = int(self.W * self.scale), int(self.H * self.scale)
        self.label = ctk.CTkLabel(self.frame, text="")
        self.label.pack(padx=6, pady=6)
        self.islands = {}
        gap = self.w / 5
        for k in range(4):
            self.islands[T[k]] = (self.w - gap * (k + 1), int(self.h * 0.44))
        self.islands[GEN] = (self.w / 2, int(self.h * 0.46))
        self.background = self.paint_background()
        ship = Image.open(site_image("ship.webp")).convert("RGBA")
        size = int(70 * self.scale)
        self.ship = ship.resize((size, int(size * ship.height / ship.width)), Image.LANCZOS)
        self.start = (self.w / 2, self.h * 0.88)
        self.pos = self.start
        self.target = self.start
        self.job = None
        self.alive = True
        for k in range(4):
            x, y = self.islands[T[k]]
            ctk.CTkLabel(self.frame, text=SHORT[T[k]][0], font=app.font(12, True),
                         fg_color=PAPER, corner_radius=10, text_color=TCOL[T[k]], height=22,
                         padx=8).place(x=x / self.scale + 6, y=y / self.scale + 22, anchor="center")
        self.draw()

    def paint_background(self):
        img = Image.new("RGBA", (self.w, self.h), CREAM)
        g = ImageDraw.Draw(img)
        sea_top = int(self.h * 0.42)
        for y in range(sea_top, self.h):
            k = (y - sea_top) / max(1, self.h - sea_top)
            g.line([0, y, self.w, y], fill=mix(SAGE, FOREST, k * 0.8))
        for name, top in [("wave-far.webp", 0.42), ("wave-mid.webp", 0.56), ("wave-front.webp", 0.72)]:
            path = site_image(name)
            if not os.path.isfile(path):
                continue
            wave = Image.open(path).convert("RGBA")
            wh = int(self.h * 0.32)
            wave = wave.resize((max(1, int(wave.width * wh / wave.height)), wh), Image.LANCZOS)
            x = 0
            while x < self.w:
                img.alpha_composite(wave, (x, int(self.h * top)))
                x += wave.width
        for k in range(4):
            x, y = self.islands[T[k]]
            r = 50 * self.scale
            g.ellipse([x - r * 1.15, y - r * 0.16, x + r * 1.15, y + r * 0.2],
                      fill=mix(BEIGE, ROSE, 0.25))
            hill = []
            for j in range(21):
                t = j / 20
                rise = (math.sin(math.pi * t) ** 1.3) * r * 0.85 + math.sin(t * math.pi * 3 + k) * r * 0.05
                hill.append((x - r + 2 * r * t, y - rise))
            g.polygon(hill + [(x + r, y), (x - r, y)], fill=TCOL[T[k]])
            shade = [(px, py + (y - py) * 0.45) for px, py in hill[10:]] + [(x + r, y), (x, y)]
            g.polygon(shade, fill=mix(TCOL[T[k]], INK, 0.18))
            fx, top = x - r * 0.1, y - r * 0.85 - 24 * self.scale
            g.line([fx, y - r * 0.8, fx, top], fill=INK, width=max(2, int(2 * self.scale)))
            g.polygon([(fx, top), (fx - 20 * self.scale, top + 6 * self.scale),
                       (fx, top + 12 * self.scale)], fill=OUD)
        return img

    def place_for(self, answers):
        # موقع السفينة: كل ما زادت الإجابات قربت من الجزيرة اللي تتقدم
        if not answers:
            return self.start
        points = {}
        for t in T:
            points[t] = track_points(answers, t)
        lead = max(T, key=lambda t: points[t])
        k = len(answers) / len(questions)
        ix, iy = self.islands[lead]
        x = self.start[0] + (ix - self.start[0]) * k * 0.85
        y = self.start[1] + (iy + self.h * 0.26 - self.start[1]) * k
        return (x, y)

    def draw(self, bob=0.0):
        img = self.background.copy()
        x, y = self.pos
        img.alpha_composite(self.ship, (int(x - self.ship.width / 2),
                                        int(y - self.ship.height * 0.8 + bob)))
        image = ctk.CTkImage(light_image=img.convert("RGB"), size=(self.W, self.H))
        self.image = image
        self.label.configure(image=image)

    def sail(self, answers):
        self.move_to(self.place_for(answers))

    def dock(self, track):
        x, y = self.islands.get(track, self.islands[GEN])
        self.move_to((x, y + self.h * 0.24))

    def move_to(self, target):
        self.from_pos = self.pos
        self.target = target
        self.t0 = time.time()
        if self.job is None:
            self.step()

    def step(self):
        if not self.alive:
            return
        t = min(1.0, (time.time() - self.t0) / 0.7)
        k = smooth(t)
        self.pos = (self.from_pos[0] + (self.target[0] - self.from_pos[0]) * k,
                    self.from_pos[1] + (self.target[1] - self.from_pos[1]) * k)
        try:
            self.draw(math.sin(t * math.pi) * 3)
        except Exception:
            self.alive = False
            return
        if t < 1:
            self.job = self.app.after(40, self.step)
        else:
            self.job = None

    def stop(self):
        self.alive = False
        if self.job is not None:
            try:
                self.app.after_cancel(self.job)
            except Exception:
                pass
            self.job = None


# ==================================================
#   [AI] الأطلس: الكرة، وقائمة الأماكن، وبطاقة المكان، وتفاصيل المدينة
# ==================================================

class AtlasView:

    def __init__(self, app, parent, track, mode, compact=False, size=(720, 520)):
        self.app = app
        self.track, self.mode = track, mode
        self.layer = ATLAS[track][mode]
        self.compact = compact
        if app.globe is None:
            app.globe = Globe(SITE)
        self.g = app.globe
        self.scale = widget_scale(app)
        self.W, self.H = size
        self.w, self.h = int(self.W * self.scale), int(self.H * self.scale)
        self.sel = -1
        self.anim = None
        self.job = None
        self.render_job = None
        self.drag = None
        self.tour_on = False
        self.tour_job = None
        self.alive = True
        self.cal = {"lvl": 1, "yrs": 4, "mon": 9}
        self.photo_index = 0

        self.frame = ctk.CTkFrame(parent, fg_color="transparent")
        self.frame.pack(fill="x", pady=(12, 0))
        self.frame.grid_columnconfigure(0, weight=0)
        self.frame.grid_columnconfigure(1, weight=1)
        self.space = ctk.CTkFrame(self.frame, fg_color=NIGHT, corner_radius=20)
        self.space.grid(row=0, column=0, sticky="n")
        self.label = ctk.CTkLabel(self.space, text="", cursor="fleur")
        self.label.pack(padx=8, pady=8)
        for seq, func in [("<ButtonPress-1>", self.press), ("<B1-Motion>", self.motion),
                          ("<ButtonRelease-1>", self.release), ("<MouseWheel>", self.wheel),
                          ("<Button-4>", self.wheel), ("<Button-5>", self.wheel)]:
            self.label.bind(seq, func)

        self.home_label = ctk.CTkLabel(self.space, text="جازان", font=app.font(11, True),
                                       fg_color=CREAM, text_color=FOREST, corner_radius=8,
                                       height=20, padx=6)
        self.caption = ctk.CTkLabel(self.space, text="", font=app.font(13, True),
                                    fg_color=FOREST, text_color=CREAM, corner_radius=12,
                                    wraplength=int(self.W * 0.8), justify="right", padx=12)
        self.card = None

        tools = ctk.CTkFrame(self.space, fg_color="transparent")
        tools.place(x=18, y=18)
        for words, func in [("+", lambda: self.zoom(0.8)), ("−", lambda: self.zoom(1.25)),
                            ("جازان", self.go_home), ("السحب", self.toggle_clouds),
                            ("الإدريسي", self.toggle_idrisi)]:
            ctk.CTkButton(tools, text=words, width=46 if len(words) == 1 else 76, height=30,
                          corner_radius=15, fg_color=FOREST_DARK, hover_color=FOREST,
                          text_color=CREAM, border_width=1, border_color=SAGE,
                          font=app.font(12, True), command=func).pack(side="left", padx=2)
        self.tour_button = ctk.CTkButton(self.space, text="ابدأ الجولة", width=110, height=32,
                                         corner_radius=16, fg_color=CREAM, hover_color=BEIGE,
                                         text_color=FOREST, font=app.font(13, True),
                                         command=self.toggle_tour)
        self.tour_button.place(relx=1, x=-18, y=18, anchor="ne")

        # تلوين الدول ونقاط الأماكن
        marks = {}
        for name, weight in self.layer["hl"]:
            if name in CN:
                marks[CN.index(name)] = weight
        self.g.set_highlights(marks)
        self.marks = []
        for i in range(len(self.layer["list"])):
            d = self.layer["list"][i]
            k = d["k"].replace("↑", "")
            self.marks.append((d["lat"], d["lon"], k if len(k) <= 2 else str(i + 1)))
        self.home_hidden = any(abs(d["lat"] - HOME["lat"]) < 0.25 and abs(d["lon"] - HOME["lon"]) < 0.25
                               for d in self.layer["list"])
        self.mark_font = image_font(True, int(13 * self.scale))

        if not compact:
            self.build_list()
            self.detail = ctk.CTkFrame(parent, fg_color="transparent")
            self.detail.pack(fill="x")
        lat, lon = self.centroid()
        self.fly(lat, lon, 3.2, 0, 1.5)

    # ---------- قائمة الأماكن ----------

    def build_list(self):
        app = self.app
        panel = app.card(self.frame)
        panel.grid(row=0, column=1, sticky="nsew", padx=(14, 0))
        inner = app.inside(panel, 20, 18)
        app.heading(inner, self.layer["title"], 20).pack(fill="x")
        app.text(inner, self.layer["sub"], 12, MUTED, wrap=320).pack(fill="x", pady=(2, 8))
        if self.layer.get("note"):
            app.text(inner, self.layer["note"], 11, OUD, wrap=320).pack(fill="x", pady=(0, 6))
        self.rows = []
        for i in range(len(self.layer["list"])):
            d = self.layer["list"][i]
            row = ctk.CTkFrame(inner, fg_color="transparent", corner_radius=12, cursor="hand2")
            row.pack(fill="x", pady=1)
            k = ctk.CTkLabel(row, text=d["k"], width=44, height=28, corner_radius=14,
                             fg_color=BEIGE, text_color=FOREST, font=app.font(12, True),
                             cursor="hand2")
            k.pack(side="right", padx=(4, 8), pady=4)
            words = ctk.CTkFrame(row, fg_color="transparent")
            words.pack(side="right", fill="x", expand=True)
            a = ctk.CTkLabel(words, text=d["n"], font=app.font(13, True), text_color=INK,
                             anchor="e", justify="right", wraplength=250, cursor="hand2")
            a.pack(fill="x")
            b = ctk.CTkLabel(words, text=d["en"], font=app.font(10), text_color=MUTED,
                             anchor="e", cursor="hand2")
            b.pack(fill="x")
            for part in [row, k, words, a, b]:
                part.bind("<Button-1>", lambda event, i=i: self.user_go(i))
            self.rows.append((row, k))
        app.text(inner, "المصدر: " + self.layer["src"], 10, MUTED, wrap=320).pack(fill="x",
                                                                              pady=(8, 0))

    def mark_row(self):
        if self.compact:
            return
        for i in range(len(self.rows)):
            row, k = self.rows[i]
            on = i == self.sel
            row.configure(fg_color=BEIGE if on else "transparent")
            k.configure(fg_color=OUD if on else BEIGE, text_color=CREAM if on else FOREST)

    # ---------- الرسم ----------

    def render(self, fast=False):
        if not self.alive:
            return
        img = self.g.render(self.w, self.h, fast=fast)
        g = ImageDraw.Draw(img)
        r = int(12 * self.scale)
        pin_at = None
        for i in range(len(self.marks)):
            lat, lon, k = self.marks[i]
            x, y, vis = self.g.project(lat, lon, self.w, self.h)
            if not vis:
                continue
            color = OUD if i == self.sel else FOREST
            g.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=CREAM, width=max(2, r // 5))
            g.text((x, y), k, font=self.mark_font, fill=CREAM, anchor="mm")
            if i == self.sel:
                pin_at = (x, y)
        hx, hy, hvis = self.g.project(HOME["lat"], HOME["lon"], self.w, self.h)
        if hvis and not self.home_hidden:
            s = int(6 * self.scale)
            g.polygon([(hx, hy - s), (hx + s, hy), (hx, hy + s), (hx - s, hy)], fill=CREAM,
                      outline=FOREST)
            self.home_label.place(x=hx / self.scale + 10, y=hy / self.scale + 8, anchor="w")
        else:
            self.home_label.place_forget()
        if pin_at is not None:
            if getattr(self, "pin_img", None) is None:
                pin = Image.open(site_image("pin.webp")).convert("RGBA")
                ph = int(40 * self.scale)
                self.pin_img = pin.resize((int(ph * pin.width / pin.height), ph), Image.LANCZOS)
            pin, ph = self.pin_img, self.pin_img.height
            base = img.convert("RGBA")
            base.alpha_composite(pin, (int(pin_at[0] - pin.width / 2), max(0, int(pin_at[1] - r - ph + 4))))
            img = base.convert("RGB")
        self.image = ctk.CTkImage(light_image=img, size=(self.W, self.H))
        self.label.configure(image=self.image)
        if self.card is not None:
            if pin_at is None:
                self.card.place_forget()
            else:
                y = pin_at[1] / self.scale - 54
                self.card.place(x=pin_at[0] / self.scale + 8, y=max(150, y), anchor="s")

    def later_render(self, fast=False, ms=16):
        if self.render_job is not None:
            return
        def go():
            self.render_job = None
            self.render(fast)
        self.render_job = self.app.after(ms, go)

    # ---------- الحركة ----------

    def fly(self, lat, lon, dist, roll=None, duration=1.4, then=None):
        g = self.g
        start = (g.lat, g.lon, g.dist, g.roll)
        end = (lat, lon, dist, g.roll if roll is None else roll)
        self.anim = (start, end, time.time(), duration, then)
        if self.job is None:
            self.tick()

    def tick(self):
        self.job = None
        if not self.alive or self.anim is None:
            return
        start, end, t0, duration, then = self.anim
        t = (time.time() - t0) / duration
        lat, lon, dist, roll = fly_path(start, end, min(1.0, t))
        self.g.lat, self.g.lon, self.g.dist, self.g.roll = lat, lon, dist, roll
        if t < 1:
            self.render(fast=True)
            self.job = self.app.after(30, self.tick)
        else:
            self.anim = None
            self.render()
            if then is not None:
                then()

    def zoom(self, factor):
        self.stop_tour()
        g = self.g
        dist = max(ZMIN, min(ZMAX, g.dist * factor))
        self.fly(g.lat, g.lon, dist, None, 0.5)

    def go_home(self):
        self.stop_tour()
        self.close_card()
        self.fly(HOME["lat"], HOME["lon"], 3.1, None, 1.4)

    def toggle_clouds(self):
        self.g.clouds_on = not self.g.clouds_on
        self.render()

    def toggle_idrisi(self):
        self.stop_tour()
        on = abs(self.g.roll) < 90
        self.fly(self.g.lat, self.g.lon, self.g.dist, 180 if on else 0, 1.4)
        if on:
            self.say("كما رسمها الإدريسي سنة 1154م: رسم خريطة العالم لملك صقلية روجر الثاني، "
                     "والجنوب في أعلاها ومكة في وسطها.", 7000)

    def say(self, words, ms):
        self.caption.configure(text=words)
        self.caption.place(relx=0.5, rely=1, y=-18, anchor="s")
        self.app.after(ms, self.hide_caption)

    def hide_caption(self):
        try:
            self.caption.place_forget()
        except Exception:
            pass

    def centroid(self):
        x = y = z = 0.0
        for d in self.layer["list"]:
            a, b = math.radians(d["lat"]), math.radians(d["lon"])
            x += math.cos(a) * math.sin(b)
            y += math.sin(a)
            z += math.cos(a) * math.cos(b)
        lat = math.degrees(math.atan2(y, math.hypot(x, z))) * 0.8
        return lat, math.degrees(math.atan2(x, z))

    # ---------- الفأرة ----------

    def local(self, event):
        return (event.x_root - self.label.winfo_rootx(), event.y_root - self.label.winfo_rooty())

    def press(self, event):
        self.stop_tour()
        x, y = self.local(event)
        self.drag = (x, y, self.g.lat, self.g.lon, False)

    def motion(self, event):
        if self.drag is None:
            return
        x0, y0, lat0, lon0, moved = self.drag
        x, y = self.local(event)
        if abs(x - x0) + abs(y - y0) > 4:
            moved = True
        per = 180 / (math.pi * max(40, self.g.radius_px(self.h)))
        flip = -1 if abs(self.g.roll) > 90 else 1
        self.g.lon = lon0 - (x - x0) * per * flip
        self.g.lat = max(-85, min(85, lat0 + (y - y0) * per * flip))
        self.drag = (x0, y0, lat0, lon0, moved)
        self.anim = None
        self.later_render(fast=True)

    def release(self, event):
        if self.drag is None:
            return
        moved = self.drag[4]
        self.drag = None
        if moved:
            self.render()
            return
        x, y = self.local(event)
        best, best_d = -1, 18 * self.scale
        for i in range(len(self.marks)):
            lat, lon, k = self.marks[i]
            px, py, vis = self.g.project(lat, lon, self.w, self.h)
            dist = math.hypot(px - x, py - y)
            if vis and dist < best_d:
                best, best_d = i, dist
        if best >= 0:
            self.user_go(best)
        elif self.sel >= 0:
            self.close_card()

    def wheel(self, event):
        self.stop_tour()
        up = getattr(event, "delta", 0) > 0 or getattr(event, "num", 0) == 4
        g = self.g
        g.dist = max(ZMIN, min(ZMAX, g.dist * (0.9 if up else 1.11)))
        self.anim = None
        self.render(fast=True)
        if self.render_job is not None:
            try:
                self.app.after_cancel(self.render_job)
            except Exception:
                pass
            self.render_job = None
        self.later_render(False, 260)
        return "break"

    # ---------- الجولة ----------

    def toggle_tour(self):
        if self.tour_on:
            self.stop_tour()
        else:
            self.tour_on = True
            self.tour_button.configure(text="أوقف الجولة")
            self.tour_next(0)

    def tour_next(self, i):
        if not self.tour_on or not self.alive:
            return
        self.go(i % len(self.layer["list"]))
        self.tour_job = self.app.after(6500, self.tour_next, i + 1)

    def stop_tour(self):
        if self.tour_job is not None:
            try:
                self.app.after_cancel(self.tour_job)
            except Exception:
                pass
            self.tour_job = None
        if self.tour_on:
            self.tour_on = False
            try:
                self.tour_button.configure(text="ابدأ الجولة")
            except Exception:
                pass

    # ---------- المكان المختار ----------

    def user_go(self, i):
        self.stop_tour()
        self.go(i)

    def go(self, i):
        d = self.layer["list"][i]
        self.sel = i
        self.mark_row()
        self.close_card(keep_sel=True)
        # نخلي الدبوس تحت نص الكرة، عشان البطاقة تطلع فوقه
        f = (self.h / 2) / math.tan(FOV / 2)
        radius = f / math.sqrt(1.9 * 1.9 - 1)
        lift = math.degrees(math.asin(min(0.85, 0.26 * self.h / radius)))
        if abs(self.g.roll) > 90:
            lift = -lift          # خريطة الإدريسي مقلوبة: الجنوب فوق
        self.fly(max(-80, min(80, d["lat"] + lift)), d["lon"], 1.9, None, 1.5,
                 lambda: self.open_card(i))

    def close_card(self, keep_sel=False):
        if self.card is not None:
            try:
                self.card.destroy()
            except Exception:
                pass
            self.card = None
        if not keep_sel:
            self.sel = -1
            self.mark_row()
            if not self.compact:
                for child in self.detail.winfo_children():
                    child.destroy()
            self.render()

    def open_card(self, i):
        if i != self.sel or not self.alive:
            return
        app = self.app
        d = self.layer["list"][i]
        card = ctk.CTkFrame(self.space, fg_color=PAPER, corner_radius=16, border_width=1,
                            border_color=LINE, width=280)
        key = None
        if d.get("u") and UNI.get(d["u"], {}).get("ph"):
            key = d["u"] + "-" + str(UNI[d["u"]]["ph"][0])
        elif d.get("ck") and ("c_" + d["ck"] + "-0") in CRED:
            key = "c_" + d["ck"] + "-0"
        if key and os.path.isfile(site_image("ph/" + key + ".webp")):
            pic = photo(site_image("ph/" + key + ".webp"), int(280 * self.scale), int(130 * self.scale))
            image = ctk.CTkImage(light_image=pic, size=(280, 130))
            card.image = image
            ctk.CTkLabel(card, image=image, text="").pack(padx=1, pady=(1, 0))
        body = ctk.CTkFrame(card, fg_color="transparent")
        body.pack(fill="x", padx=14, pady=(8, 12))
        top = ctk.CTkFrame(body, fg_color="transparent")
        top.pack(fill="x")
        app.chip(top, d["k"], OUD).pack(side="right")
        ctk.CTkButton(top, text="×", width=28, height=28, corner_radius=14, fg_color="transparent",
                      hover_color=BEIGE, text_color=MUTED, font=app.font(16, True),
                      command=lambda: self.close_card()).pack(side="left")
        app.text(body, d["n"], 15, INK, True, wrap=250).pack(fill="x", pady=(6, 0))
        app.text(body, d["en"], 11, MUTED, wrap=250).pack(fill="x")
        if d.get("f"):
            app.text(body, d["f"], 12, INK, wrap=250).pack(fill="x", pady=(4, 0))
        if (d.get("u") or d.get("ck")) and not self.compact:
            ctk.CTkButton(body, text="تفاصيل المدينة والتكلفة", height=30, corner_radius=15,
                          fg_color=FOREST, hover_color=FOREST_DARK, text_color=CREAM,
                          font=app.font(12, True),
                          command=lambda: app.scroll_to(self.detail)).pack(anchor="e", pady=(8, 0))
        self.card = card
        self.render()
        if not self.compact:
            self.photo_index = 0
            self.show_detail(d)

    # ---------- تفاصيل المدينة والجامعة ----------

    def show_detail(self, d):
        for child in self.detail.winfo_children():
            child.destroy()
        u = d.get("u")
        ck = UNI[u]["c"] if u else d.get("ck")
        if not ck or ck not in CT:
            return
        app = self.app
        uni = UNI.get(u) if u else None
        ct = CT[ck]
        box = app.card(self.detail)
        box.pack(fill="x", pady=(14, 0))
        inner = app.inside(box)
        if uni:
            head = app.row(inner)
            head.pack(fill="x")
            words = app.row(head)
            words.pack(side="right", fill="x", expand=True)
            app.text(words, ct["n"] + " · " + ct["cc"], 12, OUD, True).pack(fill="x")
            app.heading(words, uni["n"], 24).pack(fill="x")
            app.text(words, uni["en"], 13, MUTED).pack(fill="x")
            badges = app.row(words)
            badges.pack(anchor="e", pady=(4, 0))
            if uni.get("pr"):
                app.chip(badges, "مسار الرواد", FOREST).pack(side="right", padx=2)
            if uni.get("grad"):
                app.chip(badges, "دراسات عليا فقط", ROSE).pack(side="right", padx=2)
            if uni.get("sa"):
                app.chip(badges, "داخل المملكة", OUD).pack(side="right", padx=2)
            app.button(head, "موقع الجامعة الرسمي", lambda: webbrowser.open(uni["web"]), "soft",
                       180).pack(side="left", anchor="n")
            keys = [u + "-" + str(i) for i in uni.get("ph", [])]
            keys = [k for k in keys if os.path.isfile(site_image("ph/" + k + ".webp"))]
            if keys:
                self.gallery(inner, keys, uni["n"])
            else:
                app.text(inner, "ما لقينا صورة حرة الاستخدام لهذي الجامعة، فتصفحي صورها من موقعها "
                                "الرسمي.", 13, MUTED).pack(fill="x", pady=(10, 0))
            if uni.get("note"):
                app.text(inner, uni["note"], 13, MUTED, wrap=860).pack(fill="x", pady=(6, 0))

        # بطاقة المدينة
        city = ctk.CTkFrame(inner, fg_color=FOREST, corner_radius=18)
        city.pack(fill="x", pady=(16, 0))
        cp = "c_" + ck + "-0"
        if cp in CRED and os.path.isfile(site_image("ph/" + cp + ".webp")):
            w = 880
            pic = photo(site_image("ph/" + cp + ".webp"), int(w * self.scale), int(190 * self.scale))
            image = ctk.CTkImage(light_image=pic, size=(w, 190))
            city.image = image
            ctk.CTkLabel(city, image=image, text="").pack(padx=1, pady=(1, 0))
        cbody = app.inside(city, 24, 16)
        app.text(cbody, "المدينة", 12, SAGE, True).pack(fill="x")
        app.text(cbody, ct["n"], 26, CREAM, True, True).pack(fill="x")
        app.text(cbody, ct["cc"], 13, BEIGE).pack(fill="x")
        meta = app.row(cbody)
        meta.pack(anchor="e", pady=(8, 0))
        clock, gap = zone_now(ct["tz"])
        km = round(km_from_jazan(ct["lat"], ct["lon"]) / 10) * 10
        chips = []
        if clock:
            chips.append("الساعة هناك الحين " + clock)
        if gap:
            chips.append(gap)
        chips.append("تبعد عن جازان " + fmt0(km) + " كم" if km > 30 else "هنا بيتك")
        chips.append(ct["lang"])
        if not ct.get("sa"):
            chips.append("العملة: " + CURN[ct["cur"]])
        for words in chips:
            app.chip(meta, words, FOREST_DARK, CREAM).pack(side="right", padx=3)
        if cp in CRED:
            self.credit(cbody, cp, BEIGE)

        grid = app.row(inner)
        grid.pack(fill="x", pady=(14, 0))
        if ct.get("sa"):
            sec = app.card(grid, CREAM)
            sec.pack(fill="x")
            si = app.inside(sec, 22, 16)
            app.heading(si, "الدراسة والمكافأة", 18).pack(fill="x")
            self.scholarship(si, uni, ct)
            app.text(si, "المكافأة تنصرف يوم 27 من كل شهر ميلادي، والمبلغ يختلف حسب التخصص.", 12,
                     MUTED).pack(fill="x", pady=(6, 0))
        else:
            cost = app.card(grid, CREAM)
            cost.pack(fill="x")
            si = app.inside(cost, 22, 16)
            app.heading(si, "كم تكلف المعيشة؟", 18).pack(fill="x")
            self.cost(si, ct)
            calc = app.card(grid, CREAM)
            calc.pack(fill="x", pady=(10, 0))
            si = app.inside(calc, 22, 16)
            app.heading(si, "حاسبة البعثة", 18).pack(fill="x")
            self.calc_box = app.row(si)
            self.calc_box.pack(fill="x")
            self.calc_args = (uni, ct)
            self.calculator()
            scho = app.card(grid, CREAM)
            scho.pack(fill="x", pady=(10, 0))
            si = app.inside(scho, 22, 16)
            app.heading(si, "البعثة والدعم", 18).pack(fill="x")
            self.scholarship(si, uni, ct)

        sci = app.card(inner, CREAM)
        sci.pack(fill="x", pady=(10, 0))
        si = app.inside(sci, 22, 16)
        app.heading(si, "أبرز أماكن العلم", 18).pack(fill="x", pady=(0, 4))
        for en, ar, what in ct.get("sci", []):
            line = app.row(si)
            line.pack(fill="x", pady=2)
            app.text(line, ar, 14, INK, True).pack(side="right")
            app.text(line, what, 13, MUTED, wrap=460).pack(side="right", padx=10)
            ctk.CTkLabel(line, text=en, font=app.font(11), text_color=MUTED).pack(side="left")
        if ct.get("use"):
            app.heading(si, "تفيدك تعرفين", 16).pack(fill="x", pady=(10, 2))
            for words in ct["use"]:
                app.text(si, "•  " + words, 13, INK, wrap=820).pack(fill="x")

        ids = []
        if ct.get("cost"):
            ids.append(ct["cost"]["s"])
        ids.append("fx")
        if uni and uni.get("fee"):
            ids.append(uni["fee"][2])
        if uni and uni.get("pr"):
            ids += ["rw", "rwl", "rwa"]
        if uni and not uni.get("pr") and not uni.get("sa"):
            ids.append("moe")
        if ct.get("sa"):
            ids.append("rew")
        titles = []
        for s in ids:
            if s in CSRC and CSRC[s][0] not in titles:
                titles.append(CSRC[s][0])
        app.text(inner, "المصادر: " + " · ".join(titles) + " · الصور من ويكيميديا كومنز برخص حرة.",
                 11, MUTED, wrap=880).pack(fill="x", pady=(10, 0))

    def credit(self, parent, key, color):
        c = CRED.get(key)
        if not c:
            return
        b = ctk.CTkButton(parent, text="تصوير " + c[0] + " · " + c[1] + " · ويكيميديا", height=22,
                          fg_color="transparent", hover_color=FOREST_DARK if color == BEIGE else BEIGE,
                          text_color=color, font=self.app.font(10), anchor="e",
                          command=lambda: webbrowser.open(c[2]))
        b.pack(anchor="e", pady=(4, 0))

    def gallery(self, parent, keys, name):
        app = self.app
        box = app.row(parent)
        box.pack(fill="x", pady=(12, 0))
        w, h = 640, 380
        holder = app.row(box)
        holder.pack()

        def draw():
            for child in holder.winfo_children():
                child.destroy()
            key = keys[self.photo_index % len(keys)]
            pic = photo(site_image("ph/" + key + ".webp"), int(w * self.scale), int(h * self.scale))
            image = ctk.CTkImage(light_image=pic, size=(w, h))
            holder.image = image
            ctk.CTkLabel(holder, image=image, text="", corner_radius=16).pack()
            nav = app.row(holder)
            nav.pack(fill="x", pady=(4, 0))
            if len(keys) > 1:
                ctk.CTkButton(nav, text="الصورة التالية", width=110, height=30, corner_radius=15,
                              fg_color=PAPER, hover_color=BEIGE, text_color=FOREST, border_width=1,
                              border_color=LINE, font=app.font(12, True),
                              command=lambda: turn(1)).pack(side="left")
                ctk.CTkButton(nav, text="السابقة", width=80, height=30, corner_radius=15,
                              fg_color=PAPER, hover_color=BEIGE, text_color=FOREST, border_width=1,
                              border_color=LINE, font=app.font(12, True),
                              command=lambda: turn(-1)).pack(side="left", padx=6)
                app.text(nav, str(self.photo_index % len(keys) + 1) + " من " + str(len(keys)), 12,
                         MUTED).pack(side="left", padx=6)
            self.credit(nav, key, MUTED)

        def turn(step):
            self.photo_index += step
            draw()
        draw()

    def cost_rows(self, c):
        if not c:
            return None
        k = 1 / 9 if c.get("y") else 1
        if c.get("parts"):
            rows = [(p[0], p[1] * k, (p[2] if len(p) > 2 else p[1]) * k) for p in c["parts"]]
            return {"rows": rows, "lo": sum(r[1] for r in rows), "hi": sum(r[2] for r in rows)}
        return {"rows": [], "lo": c["m"][0], "hi": c["m"][1]}

    def cost(self, parent, ct):
        app = self.app
        rows = self.cost_rows(ct.get("cost"))
        if rows is None:
            app.text(parent, "ما لقينا تقديرًا رسميًا حديثًا لتكلفة المعيشة هنا، فالأفضل تسألين "
                             "الجامعة مباشرة.", 13, MUTED, wrap=820).pack(fill="x")
            return
        x, sym = SARX[ct["cur"]], CSYM[ct["cur"]].strip()
        top = max([r[2] for r in rows["rows"]] + [1])

        def money(a, b):
            if abs(b - a) < 1:
                return sym + " " + fmt0(a)
            return sym + " " + fmt0(a) + " إلى " + fmt0(b)
        for name, lo, hi in rows["rows"]:
            line = app.row(parent)
            line.pack(fill="x", pady=3)
            line.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(line, text=name, width=150, anchor="e", font=app.font(13, True),
                         text_color=INK).grid(row=0, column=2, sticky="e")
            app.bar(line, hi / top, ROSE, 10, grow=True).grid(row=0, column=1, sticky="ew", padx=10)
            ctk.CTkLabel(line, text=money(lo, hi), width=160, anchor="w", font=app.font(12, True),
                         text_color=MUTED).grid(row=0, column=0, sticky="w")
        lo, hi = rows["lo"], rows["hi"]
        total = ("المجموع شهريًا " + money(lo, hi) + " " + CURN[ct["cur"]] + " = " +
                 (fmt0(lo * x) if abs(hi - lo) < 1 else "من " + fmt0(lo * x) + " إلى " + fmt0(hi * x)) +
                 " ريال")
        app.text(parent, total, 15, FOREST, True, wrap=820).pack(fill="x", pady=(8, 2))
        app.text(parent, ct["cost"]["basis"], 12, MUTED, wrap=820).pack(fill="x")

    def calculator(self):
        app = self.app
        for child in self.calc_box.winfo_children():
            child.destroy()
        uni, ct = self.calc_args
        rows = self.cost_rows(ct.get("cost"))
        box = self.calc_box
        if rows is None:
            app.text(box, "تحتاج الحاسبة تقديرًا رسميًا للمعيشة، وما توفر لهذي المدينة.", 13,
                     MUTED).pack(fill="x")
            return
        cal = self.cal
        lo, hi = rows["lo"], rows["hi"]
        per = lo if cal["lvl"] == 0 else (hi if cal["lvl"] == 2 else (lo + hi) / 2)
        x = SARX[ct["cur"]]
        fee = uni["fee"][0] * SARX[uni["fee"][1]] if uni and uni.get("fee") else 0
        living = per * x * cal["mon"] * cal["yrs"]
        total = living + fee * cal["yrs"]

        def setter(key, value):
            def do():
                if key == "yrs":
                    cal["yrs"] = min(7, max(1, cal["yrs"] + value))
                else:
                    cal[key] = value
                self.calculator()
            return do
        if hi - lo > 1:
            line = app.row(box)
            line.pack(fill="x", pady=3)
            app.text(line, "مستوى المعيشة", 13, INK, True).pack(side="right")
            for k, words in enumerate(["اقتصادي", "متوسط", "مرتاح"]):
                app.pill(line, words, setter("lvl", k), cal["lvl"] == k).pack(side="right", padx=3)
        line = app.row(box)
        line.pack(fill="x", pady=3)
        app.text(line, "سنوات الدراسة", 13, INK, True).pack(side="right")
        ctk.CTkButton(line, text="+", width=34, height=30, corner_radius=15, fg_color=PAPER,
                      hover_color=BEIGE, text_color=FOREST, border_width=1, border_color=LINE,
                      font=app.font(14, True), command=setter("yrs", 1)).pack(side="right", padx=(10, 4))
        app.text(line, str(cal["yrs"]), 16, FOREST, True).pack(side="right", padx=4)
        ctk.CTkButton(line, text="−", width=34, height=30, corner_radius=15, fg_color=PAPER,
                      hover_color=BEIGE, text_color=FOREST, border_width=1, border_color=LINE,
                      font=app.font(14, True), command=setter("yrs", -1)).pack(side="right", padx=4)
        line = app.row(box)
        line.pack(fill="x", pady=3)
        app.text(line, "أشهر السكن في السنة", 13, INK, True).pack(side="right")
        for m in [9, 12]:
            app.pill(line, str(m), setter("mon", m), cal["mon"] == m).pack(side="right", padx=3)
        res = app.row(box)
        res.pack(fill="x", pady=(8, 0))
        items = [("المعيشة شهريًا", fmt0(per * x) + " ريال"),
                 ("المعيشة لكل الدراسة", fmt0(living) + " ريال")]
        if fee:
            items.append(("الرسوم لكل الدراسة", fmt0(fee * cal["yrs"]) + " ريال"))
            items.append(("لو تدرسين على حسابك", fmt0(total) + " ريال"))
        else:
            items.append(("تحتاجين للمعيشة طول الدراسة", fmt0(living) + " ريال"))
        for k in range(len(items)):
            res.grid_columnconfigure(k, weight=1, uniform="res")
            big = k == len(items) - 1
            cell = ctk.CTkFrame(res, fg_color=FOREST if big else PAPER, corner_radius=14)
            cell.grid(row=0, column=len(items) - 1 - k, sticky="nsew", padx=3)
            ctk.CTkLabel(cell, text=items[k][0], font=app.font(11), anchor="e",
                         text_color=BEIGE if big else MUTED).pack(fill="x", padx=12, pady=(8, 0))
            ctk.CTkLabel(cell, text=items[k][1], font=app.font(15, True), anchor="e",
                         text_color=CREAM if big else FOREST).pack(fill="x", padx=12, pady=(0, 8))
        if uni and uni.get("pr") and fee:
            app.text(box, "مع مسار الرواد تدفع البعثة الرسوم كاملة، يعني توفرين " +
                     fmt0(fee * cal["yrs"]) + " ريال، وتساعدك المكافأة الشهرية في المعيشة.", 13,
                     FOREST, True, wrap=820).pack(fill="x", pady=(8, 0))

    def scholarship(self, parent, uni, ct):
        app = self.app
        if (uni and uni.get("sa")) or ct.get("sa"):
            lines = ["الدراسة في الجامعات الحكومية بدون رسوم للسعوديين",
                     "مكافأة شهرية من 850 إلى 1,000 ريال حسب التخصص",
                     "القبول عبر منصة «قبول» الموحدة أو موقع الجامعة"]
        elif uni and uni.get("grad"):
            app.text(parent, "هذي الجامعة للدراسات العليا فقط، فتجيها بعد البكالوريوس. ومسارات "
                             "الابتعاث للدراسات العليا تلقينها في موقع وزارة التعليم.", 13, INK,
                     wrap=820).pack(fill="x")
            return
        elif uni and uni.get("pr"):
            app.chip(parent, "ضمن جامعات مسار الرواد الـ30", FOREST).pack(anchor="e", pady=(4, 4))
            lines = ["البعثة تغطي الرسوم الدراسية كاملة، ومعها مكافأة شهرية وتأمين طبي وتذاكر سفر",
                     "الشرط الأساسي: قبول نهائي غير مشروط من الجامعة في تخصص من القائمة المعتمدة",
                     "ما يُشترط سن محدد، ولا درجة القدرات والتحصيلي",
                     "دورة 2026 كان التقديم فيها من 26 أغسطس إلى 15 نوفمبر عبر منصة «قبول»، فراقبي "
                     "الدورة الجاية"]
        else:
            app.chip(parent, "مو ضمن قائمة مسار الرواد الـ30", ROSE).pack(anchor="e", pady=(4, 4))
            app.text(parent, "تأكدي من قوائم مسارات الابتعاث الأخرى في موقع وزارة التعليم قبل ما "
                             "تقدمين.", 13, INK, wrap=820).pack(fill="x")
            return
        for words in lines:
            app.text(parent, "•  " + words, 13, INK, wrap=820).pack(fill="x", pady=1)

    def stop(self):
        self.alive = False
        self.stop_tour()
        for job in [self.job, self.render_job]:
            if job is not None:
                try:
                    self.app.after_cancel(job)
                except Exception:
                    pass
        self.job = self.render_job = None


# ==================================================
#   [AI] وضع العرض: شرائح بملء الشاشة مثل الباوربوينت
# ==================================================

class Presentation(ctk.CTkToplevel):

    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.configure(fg_color=FOREST)
        self.title("بوصلة · وضع العرض")
        self.attributes("-fullscreen", True)
        self.bind("<Escape>", lambda event: self.close())
        self.bind("<Right>", lambda event: self.move(-1))
        self.bind("<Left>", lambda event: self.move(1))
        self.bind("<space>", lambda event: self.move(1))
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.slides = [(self.cover, 7), (self.problem, 9), (self.solution, 10), (self.quiz, 16),
                       (self.result, 10), (self.atlas, 34), (self.built, 13), (self.python, 26),
                       (self.team, 10)]
        self.index = -1
        self.slide = None
        self.jobs = []
        self.extra = None
        self.curtain = ctk.CTkFrame(self, fg_color=OUD, corner_radius=0)
        self.bottom = ctk.CTkFrame(self, fg_color=FOREST_DARK, corner_radius=0, height=6)
        self.bottom.place(relx=0, rely=1, relwidth=1, anchor="sw")
        self.progress = ctk.CTkFrame(self.bottom, fg_color=ROSE, corner_radius=0, height=6)
        self.hint = ctk.CTkLabel(self, text="Esc للخروج  ·  الأسهم للتنقل", font=app.font(11),
                                 text_color=SAGE)
        self.hint.place(relx=0.02, rely=0.985, anchor="sw")
        self.after(150, lambda: self.move(1))
        self.after(200, self.focus_force)

    def later(self, ms, func, *args):
        job = self.after(ms, func, *args)
        self.jobs.append(job)

    def clear(self):
        for job in self.jobs:
            try:
                self.after_cancel(job)
            except Exception:
                pass
        self.jobs = []
        if self.extra is not None:
            try:
                self.extra.stop()
            except Exception:
                pass
            self.extra = None
        self.app.stop_program()
        if self.slide is not None:
            self.slide.destroy()

    def move(self, step):
        nxt = self.index + step
        if nxt >= len(self.slides):
            nxt = 0
        if nxt < 0:
            return
        self.wipe(0, nxt)

    def wipe(self, k, nxt):
        # ستارة عودية تغطي الشريحة وتنكشف عن الشريحة الجديدة
        steps = 8
        if k <= steps:
            self.curtain.place(relx=1 - k / steps, rely=0, relwidth=1, relheight=1)
            self.curtain.lift()
            self.after(18, self.wipe, k + 1, nxt)
            return
        if k == steps + 1:
            self.show_slide(nxt)
            self.curtain.lift()
        j = k - steps - 1
        if j <= steps:
            self.curtain.place(relx=-j / steps, rely=0, relwidth=1, relheight=1)
            self.after(18, self.wipe, k + 1, nxt)
        else:
            self.curtain.place_forget()

    def show_slide(self, i):
        self.clear()
        self.index = i
        self.slide = ctk.CTkFrame(self, fg_color=CREAM, corner_radius=0)
        self.slide.place(relx=0, rely=0, relwidth=1, relheight=1)
        build, seconds = self.slides[i]
        build(self.slide)
        self.bottom.lift()
        self.hint.lift()
        self.t0 = time.time()
        self.duration = seconds
        self.tick()

    def tick(self):
        k = min(1.0, (time.time() - self.t0) / self.duration)
        self.progress.place(relx=1, rely=0, relwidth=max(k, 0.001), relheight=1, anchor="ne")
        if k >= 1:
            self.move(1)
        else:
            self.later(200, self.tick)

    def close(self):
        self.clear()
        self.app.show = None
        self.destroy()

    # ---------- الشرائح ----------

    def big(self, parent, words, size, color=FOREST, title=True):
        return ctk.CTkLabel(parent, text=words, font=self.app.font(size, True, title),
                            text_color=color, justify="center", wraplength=1100)

    def cover(self, s):
        s.configure(fg_color=FOREST)
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.47, anchor="center")
        logo = os.path.join(BASE, "assets", "logo.png")
        if os.path.isfile(logo):
            image = ctk.CTkImage(light_image=Image.open(logo), size=(220, 213))
            s.image = image
            ctk.CTkLabel(box, image=image, text="").pack()
        self.big(box, "بوصلة", 96, CREAM).pack()
        self.big(box, "ما تختار عنك.. تدلّك", 30, BEIGE, False).pack()
        self.big(box, "فريق سُهيل · قروب 5 · كلاس 101", 20, SAGE, False).pack(pady=(18, 0))

    def problem(self, s):
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.45, anchor="center")
        self.big(box, "المشكلة", 26, OUD, False).pack()
        self.big(box, "أي مسار أختار؟", 80).pack()
        self.big(box, "طلاب أول ثانوي لازم يختارون مسار السنة الجاية من بين خمسة مسارات، وكثير منهم "
                      "محتار وما يعرف وش يناسبه.", 26, INK, False).pack(pady=(10, 26))
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack()
        for t in ALL:
            ctk.CTkLabel(row, text=t, fg_color=TCOL[t], text_color=CREAM, corner_radius=22,
                         height=46, padx=20, font=self.app.font(20, True)).pack(side="right", padx=6)

    def solution(self, s):
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.45, anchor="center")
        self.big(box, "الحل", 26, OUD, False).pack()
        self.big(box, "بوصلة تدلّك", 72).pack(pady=(0, 24))
        steps = [("تجاوب ثمانية أسئلة", "عن ميولك، كل خيار يرجع لمسار"),
                 ("نحسب", "كل إجابة نقطة لمسارها، ونحسب نسبة كل مسار"),
                 ("تعرف مسارك", "لو تقارب أعلى مسارين ننصحك بالمسار العام")]
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack()
        for k in range(3):
            c = ctk.CTkFrame(row, fg_color=PAPER, corner_radius=24, border_width=1,
                             border_color=LINE, width=340, height=220)
            c.pack(side="right", padx=12)
            c.pack_propagate(False)
            ctk.CTkLabel(c, text=str(k + 1), width=56, height=56, corner_radius=28,
                         fg_color=FOREST, text_color=CREAM,
                         font=self.app.font(26, True)).pack(pady=(24, 8))
            self.big(c, steps[k][0], 28).pack()
            ctk.CTkLabel(c, text=steps[k][1], font=self.app.font(17), text_color=MUTED,
                         wraplength=290, justify="center").pack(pady=(4, 0))

    def quiz(self, s):
        self.big(s, "مباشر · رحلة الاختبار: السفينة تتبع البوصلة", 26, OUD, False).pack(pady=(50, 16))
        voyage = Voyage(self.app, s, 1100)
        voyage.frame.pack()
        self.extra = voyage
        question = self.big(s, "", 34)
        question.pack(pady=(30, 8))
        answer = ctk.CTkLabel(s, text="", font=self.app.font(24, True), text_color=CREAM,
                              fg_color=FOREST, corner_radius=20, height=50, padx=24)
        sample = CONTENT["SAMPLE"]

        def step(i):
            if i >= len(sample):
                voyage.dock(find_best_track(self.sample_scores()))
                question.configure(text="وصلت السفينة!")
                answer.pack_forget()
                return
            q = questions[i]
            question.configure(text=str(i + 1) + ". " + q["text"])
            answer.configure(text=q["options"][sample[i]])
            answer.pack(pady=8)
            voyage.sail(sample[:i + 1])
            self.later(1700, step, i + 1)
        step(0)

    def sample_scores(self):
        scores = {}
        for t in T:
            scores[t] = 0
        for i in range(len(questions)):
            add_points(scores, questions[i], CONTENT["SAMPLE"][i])
        return scores

    def result(self, s):
        result = compute_result(CONTENT["SAMPLE"], "سارة")
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.46, anchor="center")
        self.big(box, "النتيجة: نسبة كل مسار ونصائحه", 24, OUD, False).pack()
        self.big(box, "يا سارة، رست سفينتك عند", 30, MUTED, False).pack(pady=(10, 0))
        self.big(box, result["best"], 70, TCOL[result["best"]]).pack()
        for item in result["percents"]:
            line = ctk.CTkFrame(box, fg_color="transparent", width=900, height=46)
            line.pack(pady=4)
            line.pack_propagate(False)
            ctk.CTkLabel(line, text=item["t"], font=self.app.font(20, True), text_color=INK,
                         width=260, anchor="e").pack(side="right")
            self.app.bar(line, item["p"] / 100, TCOL[item["t"]], 18, grow=True).pack(
                side="right", fill="x", expand=True, padx=14)
            ctk.CTkLabel(line, text="%.1f%%" % item["p"], font=self.app.font(20, True),
                         text_color=MUTED, width=90).pack(side="right")

    def atlas(self, s):
        s.configure(fg_color=NIGHT)
        self.big(s, "مباشر · أطلس بوصلة: أين تدرس وأين تعمل حول العالم", 24, BEIGE,
                 False).pack(pady=(30, 10))
        track = compute_result(CONTENT["SAMPLE"], "سارة")["best"]
        view = AtlasView(self.app, s, track, "study", compact=True, size=(1100, 720))
        view.frame.pack_configure(anchor="center")
        self.extra = view
        self.later(2200, view.toggle_tour)

    def built(self, s):
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.5, anchor="center")
        self.big(box, "كيف بنيناه: المخطط الانسيابي", 40).pack(pady=(0, 16))
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack()
        flow = site_image("flowchart.jpg")
        if os.path.isfile(flow):
            img = Image.open(flow).convert("RGB")
            w = 900
            h = int(img.height * w / img.width)
            image = ctk.CTkImage(light_image=img.resize((w, h), Image.LANCZOS), size=(w, h))
            s.image = image
            ctk.CTkLabel(row, image=image, text="").pack(side="left", padx=20)
        checks = ctk.CTkFrame(row, fg_color="transparent")
        checks.pack(side="right", padx=20)
        for words in ["نتحقق من الإجابة كنص قبل int()", "الاختيار يُقارن كنص str",
                      "total = مجموع النقاط", "قاعدة المسار العام مجربة على 10 حالات"]:
            ctk.CTkLabel(checks, text="✓  " + words, font=self.app.font(22, True),
                         text_color=FOREST, anchor="e").pack(fill="x", pady=10)

    def python(self, s):
        s.configure(fg_color=NIGHT)
        self.big(s, "مباشر · البرنامج ببايثون: ثمان دوال", 26, BEIGE, False).pack(pady=(40, 16))
        text = ctk.CTkTextbox(s, width=1100, height=640, fg_color=NIGHT, text_color=CREAM,
                              font=self.app.font(20), border_width=0)
        text.pack()
        text.tag_config("r", justify="right")
        text.tag_config("in", justify="right", foreground="#E3C48A")
        typed = ["سارة", "1"] + [str(k + 1) for k in CONTENT["SAMPLE"]] + ["3"]
        self.app.stop_program()
        sim = start_session()
        self.app.sim_id = sim
        state = {"v": -1, "busy": False}

        def poll():
            session = SESSIONS.get(sim)
            if session is None:
                return
            snap = session_snapshot(session)
            if snap["v"] != state["v"]:
                state["v"] = snap["v"]
                text.configure(state="normal")
                text.delete("1.0", "end")
                for line in snap["lines"]:
                    text.insert("end", line["t"], "r")
                    if line["k"] == "prompt" and line["a"] is not None:
                        text.insert("end", " " + line["a"], "in")
                    text.insert("end", "\n", "r")
                text.configure(state="disabled")
                text.see("end")
            if snap["waiting"] and typed and not state["busy"]:
                state["busy"] = True
                words = typed.pop(0)

                def send():
                    state["busy"] = False
                    session["answers"].put(words)
                self.later(1100, send)
            self.later(150, poll)
        poll()

    def team(self, s):
        s.configure(fg_color=FOREST)
        box = ctk.CTkFrame(s, fg_color="transparent")
        box.place(relx=0.5, rely=0.46, anchor="center")
        self.big(box, "فريق سُهيل", 26, BEIGE, False).pack()
        self.big(box, "طاقم السفينة", 64, CREAM).pack(pady=(0, 20))
        row = ctk.CTkFrame(box, fg_color="transparent")
        row.pack()
        for name, role, fns in CONTENT["BADGES"]:
            c = ctk.CTkFrame(row, fg_color=CREAM, corner_radius=26, width=260, height=230)
            c.pack(side="right", padx=10)
            c.pack_propagate(False)
            self.big(c, name, 40).pack(pady=(30, 0))
            ctk.CTkLabel(c, text=role, font=self.app.font(18, True), text_color=OUD).pack()
            ctk.CTkLabel(c, text=fns, font=self.app.font(14), text_color=MUTED).pack(pady=(14, 0))
        self.big(box, "شكرًا لكم", 54, CREAM).pack(pady=(30, 0))
        self.big(box, "جرّبوا بوصلة بأنفسكم · ما تختار عنك.. تدلّك", 20, BEIGE, False).pack()


# ==================================================
#   8) التشغيل
# ==================================================

def run():
    ctk.set_appearance_mode("light")
    app = BoslaApp(load_fonts())
    app.mainloop()


if __name__ == "__main__":
    run()
