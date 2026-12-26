package com.webin.demo;

import io.appium.java_client.android.AndroidDriver;
import io.appium.java_client.android.options.UiAutomator2Options;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import java.net.URL;
import java.time.Duration;
import static org.junit.jupiter.api.Assertions.assertNotNull;

class AndroidSessionSmokeTest {
    private AndroidDriver driver;

    @Test
    void androidAutomationSessionCanReadUiHierarchy() throws Exception {
        String server = System.getenv().getOrDefault("APPIUM_URL", "http://127.0.0.1:4723");
        UiAutomator2Options options = new UiAutomator2Options()
            .setDeviceName(System.getenv().getOrDefault("ANDROID_DEVICE_NAME", "Android Emulator"))
            .setAutomationName("UiAutomator2");
        String app = System.getenv("ANDROID_APP_PATH");
        if (app != null && !app.isBlank()) options.setApp(app);
        else options.setCapability("appPackage", System.getenv().getOrDefault("ANDROID_APP_PACKAGE", "com.android.settings"))
                    .setCapability("appActivity", System.getenv().getOrDefault("ANDROID_APP_ACTIVITY", ".Settings"));
        driver = new AndroidDriver(new URL(server), options);
        driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(5));
        assertNotNull(driver.getPageSource(), "Android UI hierarchy should be available");
    }

    @AfterEach
    void tearDown() { if (driver != null) driver.quit(); }
}
