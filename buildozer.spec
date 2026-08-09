[app]

title = Scientific Calculator
package.name = scientificcalculator
package.domain = org.scientificcalculator

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy

icon.filename = %(source.dir)s/icon.png

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a

android.api = 36
android.ndk = 28c

android.permissions =

log_level = 2


[buildozer]

log_level = 2
warn_on_root = 1
