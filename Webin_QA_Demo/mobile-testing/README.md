# Mobile Testing

The demo is a responsive web storefront. Mobile QA includes real-device browser checks (Android Chrome and iOS Safari), viewport/rotation/touch/accessibility checks, plus an optional Appium 2 Android session smoke starter. No native app binary is included.

## Device matrix template

| Platform | Device / OS | Browser | Viewports / orientation | Status |
|---|---|---|---|---|
| Android | Record actual model and OS | Chrome | Small/large, portrait/landscape | Not run |
| iOS | Record actual model and OS | Safari | Standard/large, portrait/landscape | Not run |

## Manual focus

- responsive layout at 360px, 390px and tablet width
- touch target and scrolling behaviour
- orientation change and browser chrome
- virtual keyboard does not obscure form controls when forms are introduced
- VoiceOver / TalkBack labels and focus order
- network interruption, reload and back navigation
- Android Chrome and iOS Safari compatibility

## Appium Android starter

Install Appium 2, the UiAutomator2 driver, Android Studio and an emulator. Start Appium with `appium`, boot an emulator, then run `mvn test` in `appium-android`. Set APPIUM_URL and optionally ANDROID_APP_PATH to an installed APK. Without an app path it uses the emulator's Settings app only to verify an automation session and UI hierarchy. This is not application-specific mobile test coverage.

## iOS

Manual checklist only. Automated iOS execution requires macOS, Xcode, an iOS simulator/device and the Appium XCUITest driver. No iOS automation run is claimed.
