[app]
title = Calculadora SB7
package.name = calculadorasb7
package.domain = org.sb7
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,sqlite
source.exclude_dirs = bin,.git,.github,.venv
version = 1.8
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/logo.png
android.permissions = WRITE_EXTERNAL_STORAGE
android.api = 34
android.minapi = 21
android.archs = arm64-v8a,armeabi-v7a
android.allow_backup = True
android.entrypoint = org.kivy.android.PythonActivity

[buildozer]
log_level = 2
