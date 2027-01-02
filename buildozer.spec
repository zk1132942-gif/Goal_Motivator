[app]

# App ka naam aur package details
title = Goal Motivator
package.name = goalmotivator
package.domain = org.goalmotivator

# Source code ki location (root folder)
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# App ka version
version = 0.1

# Zaroori libraries (Sirf pure Kivy taake koi build error na aaye)
requirements = python3,kivy

# Screen orientation (portrait ya all)
orientation = portrait

# Fullscreen mode (0 = status bar nazar aaye ga, 1 = full screen)
fullscreen = 0

# Android specific settings
android.archs = arm64-v8a
android.api = 33
android.minapi = 21
android.accept_sdk_license = True

# Buildozer log level (2 = detailed logs taake error aasani se dikhe)
[buildozer]
log_level = 2
warn_on_root = 0
