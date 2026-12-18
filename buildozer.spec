[app]
title = Calculadora SB7
package.name = calculadorasb7
package.domain = com.sb7digital
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,txt
version = 2.0
requirements = python3,kivy==2.3.0
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/presplash.png
android.presplash_color = #FFFFFF
android.permissions = WRITE_EXTERNAL_STORAGE
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
