[app]
title = Dream KeyLogger
package.name = dreamkeylogger
domain = com.b1t0nese
source.dir = src/main/python
version = 1.0
requirements = python3,kivy,plyer,requests,android
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
p4a.bootstrap = sdl2
p4a.archs = arm64-v8a,armeabi-v7a
android.permissions = INTERNET,VIBRATE,AUDIO_RECORD,CAMERA
android.accessibility_service_config = @xml/accessibility_service_config

[buildozer]
log_level = 2
warn_on_root = 0
