[app]
title = FutsalBook
package.name = futsalbook
package.domain = org.futsalbook

# (str) Source code where the main.py live
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,db,txt

version = 1.0.0
requirements = python3,kivy>=2.1.0,kivymd>=1.2.0,pillow,supabase
orientation = portrait
fullscreen = 0

# Android specific
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
