[app]

# App name
title = Scientific Calculator

# Package
package.name = scientificcalculator
package.domain = org.scientificcalculator

# Source
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Version
version = 1.0

# Requirements
requirements = python3,kivy

# Application icon
icon.filename = %(source.dir)s/icon.png

# Orientation
orientation = portrait

# Fullscreen
fullscreen = 0

# Android
android.archs = arm64-v8a

# Android permissions
android.permissions =

# Android minimum API
android.minapi = 21

# Android API
android.api = 35

# Android NDK
android.ndk = 27c

# Android entry point
android.entrypoint = org.kivy.android.PythonActivity

# Log level
log_level = 2


[buildozer]

# Build directory
log_level = 2

# Warn about root user
warn_on_root = 1
