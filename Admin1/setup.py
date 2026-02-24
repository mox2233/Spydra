import os
from setuptools import setup, Extension

# 1. تحديد المسارات بدقة
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NPCAP_SDK_DIR = os.path.join(BASE_DIR, "npcap-sdk")

# 2. التأكد من استهداف مكتبات 64-بت فقط
LIB_DIR = os.path.join(NPCAP_SDK_DIR, "Lib", "x64")

# إعدادات إضافية للمترجم لتحسين الأداء
extra_compile_args = ["/O2", "/EHsc"]

fast_sniffer_module = Extension(
    name="fast_sniffer",
    sources=["fast_sniffer.cpp"],
    include_dirs=[
        os.path.join(NPCAP_SDK_DIR, "Include")
    ],
    library_dirs=[
        LIB_DIR
    ],
    libraries=["wpcap", "Packet", "ws2_32", "Advapi32"],
    define_macros=[
        ("WIN32", None),
        ("WPCAP", None),
        ("HAVE_REMOTE", None),
        ("_CRT_SECURE_NO_WARNINGS", None)
    ],
    extra_compile_args=extra_compile_args
)

setup(
    name="FastSniffer",
    version="1.0.0",
    description="High-performance C++ Packet Sniffer Extension",
    ext_modules=[fast_sniffer_module],
    zip_safe=False
)