# Android Build Guide for CreaGucin.aiX

This guide will help you build the CreaGucin.aiX app for Android using Buildozer.

## Prerequisites

### On Windows (Your Current System)
Building Android apps with Buildozer on Windows is **not directly supported**. You have two options:

#### Option 1: Use WSL2 (Windows Subsystem for Linux) - Recommended
1. Install WSL2 with Ubuntu:
   ```powershell
   wsl --install
   ```

2. Inside WSL2, install dependencies:
   ```bash
   sudo apt update
   sudo apt install -y python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
   ```

3. Install Buildozer:
   ```bash
   pip3 install buildozer
   pip3 install cython
   ```

4. Navigate to your project (accessible via `/mnt/c/Users/USER/Desktop/CreaGucin.aiX`):
   ```bash
   cd /mnt/c/Users/USER/Desktop/CreaGucin.aiX
   ```

#### Option 2: Use a Linux Virtual Machine
- Install VirtualBox or VMware
- Set up Ubuntu 20.04 or 22.04
- Share your project folder with the VM

#### Option 3: Use GitHub Actions (Cloud Build)
- Push your code to GitHub
- Set up GitHub Actions workflow for automated Android builds
- Download the built APK from GitHub releases

### On Linux (Native or WSL2)
Install Buildozer and dependencies:
```bash
sudo apt update
sudo apt install -y python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
pip3 install buildozer
pip3 install cython
```

## Building Your APK

### 1. Initialize Buildozer (First Time Only)
The `buildozer.spec` file has already been created for you. If you need to regenerate it:
```bash
buildozer init
```

### 2. Build Debug APK
```bash
buildozer -v android debug
```

This will:
- Download Android SDK and NDK (first time only, ~2-3 GB)
- Download python-for-android
- Compile your app
- Create an APK in `bin/` directory

**Note**: The first build can take 30-60 minutes as it downloads and compiles everything.

### 3. Build Release APK (For Production)
```bash
buildozer android release
```

You'll need to sign the APK before distributing it. See the signing section below.

## Installing on Your Android Device

### Method 1: USB Connection
1. Enable Developer Options on your Android device:
   - Go to Settings → About Phone
   - Tap "Build Number" 7 times

2. Enable USB Debugging:
   - Settings → Developer Options → USB Debugging

3. Connect your device via USB

4. Deploy the app:
   ```bash
   buildozer android deploy run
   ```

### Method 2: Manual Installation
1. Build the APK:
   ```bash
   buildozer android debug
   ```

2. Transfer the APK from `bin/` to your Android device

3. Install the APK on your device (may need to allow installation from unknown sources)

## Permissions Configured

The app requests the following Android permissions (already configured in `buildozer.spec`):

- `INTERNET` - For cloud sync and network features
- `CAMERA` - For photo and video capture
- `WRITE_EXTERNAL_STORAGE` - For saving media files
- `READ_EXTERNAL_STORAGE` - For accessing gallery
- `ACCESS_NETWORK_STATE` - For checking network connectivity
- `WAKE_LOCK` - For keeping screen on during processing

## App Configuration

Key settings in `buildozer.spec`:

- **Package Name**: `com.roychuks.creagucin_aix`
- **Version**: 0.1
- **Min Android API**: 21 (Android 5.0)
- **Target Android API**: 33 (Android 13)
- **Orientation**: Portrait
- **Architectures**: arm64-v8a, armeabi-v7a (covers most devices)

## Troubleshooting

### Build Fails
1. **Clean build directory**:
   ```bash
   buildozer android clean
   ```

2. **Update buildozer**:
   ```bash
   pip3 install --upgrade buildozer
   ```

3. **Check logs**:
   ```bash
   buildozer -v android debug
   ```

### App Crashes on Android
1. Check logcat:
   ```bash
   buildozer android logcat
   ```

2. Or use adb:
   ```bash
   adb logcat | grep python
   ```

### Common Issues

**Issue**: `Command failed: <some command>`
- **Solution**: Make sure all dependencies are installed

**Issue**: `NDK not found`
- **Solution**: Let buildozer download it automatically or set `android.ndk_path`

**Issue**: `SDK license not accepted`
- **Solution**: Set `android.accept_sdk_license = True` in buildozer.spec (already done)

## Optimizing for TensorFlow

Since the app uses TensorFlow, consider using **TensorFlow Lite** for mobile:

1. Convert your models to TFLite format
2. Replace the `tensorflow` requirement with `tensorflow-lite` in `buildozer.spec`:
   ```
   requirements = python3,kivy==2.1.0,kivymd==1.1.1,pillow,numpy,opencv-python,requests,cryptography,sqlite3,pyjnius,android
   ```

3. Use smaller, quantized models for better performance

## Signing Your APK (For Release)

### Generate a keystore:
```bash
keytool -genkey -v -keystore my-release-key.keystore -alias my-key-alias -keyalg RSA -keysize 2048 -validity 10000
```

### Sign the APK:
```bash
jarsigner -verbose -sigalg SHA1withRSA -digestalg SHA1 -keystore my-release-key.keystore bin/creagucin_aix-0.1-release-unsigned.apk my-key-alias
```

### Align the APK:
```bash
~/.buildozer/android/platform/android-sdk/build-tools/*/zipalign -v 4 bin/creagucin_aix-0.1-release-unsigned.apk bin/creagucin_aix-0.1-release.apk
```

## Next Steps

1. **Test on real device**: Always test on actual Android hardware
2. **Optimize app size**: Remove unused dependencies
3. **Add app icon**: Create icon and update `icon.filename` in buildozer.spec
4. **Add splash screen**: Create presplash image and update `presplash.filename`
5. **Test permissions**: Verify camera, storage permissions work correctly
6. **Publish to Play Store**: Follow Google Play Console guidelines

## Resources

- [Buildozer Documentation](https://buildozer.readthedocs.io/)
- [Python-for-Android](https://python-for-android.readthedocs.io/)
- [Kivy for Android](https://kivy.org/doc/stable/guide/packaging-android.html)
