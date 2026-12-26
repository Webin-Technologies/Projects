package com.webin.demo;
import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import java.time.Duration;
import static org.junit.jupiter.api.Assertions.*;
class StoreTest {
  WebDriver driver;
  @BeforeEach void setup(){ ChromeOptions options=new ChromeOptions(); options.addArguments("--headless=new","--no-sandbox","--disable-dev-shm-usage"); driver=new ChromeDriver(options); driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(5)); driver.get(System.getenv().getOrDefault("BASE_URL","http://127.0.0.1:3100")); }
  @Test void seededProductIsVisible(){ assertTrue(driver.getPageSource().contains("Demo Wireless Headphones")); }
  @Test void addToCartShowsConfirmation(){ driver.findElement(By.cssSelector("[data-testid='product-101'] button")).click(); assertTrue(driver.findElement(By.id("message")).getText().contains("Added 101")); }
  @AfterEach void close(){ if(driver!=null) driver.quit(); }
}
