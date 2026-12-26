package com.webin.demo;
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
class StoreTest {
 WebDriver driver;
 @BeforeEach void start(){ChromeOptions o=new ChromeOptions();o.addArguments("--headless=new","--no-sandbox","--disable-dev-shm-usage");driver=new ChromeDriver(o);driver.get(System.getProperty("baseUrl","http://127.0.0.1:3000"));}
 @AfterEach void stop(){if(driver!=null)driver.quit();}
 @Test void seededProductIsVisible(){assertEquals("Webin Demo Store",driver.getTitle());assertTrue(driver.findElement(By.id("products")).getText().contains("Demo Keyboard"));}
 @Test void addProductFlow(){driver.findElement(By.id("name")).sendKeys("Selenium Sample Item");driver.findElement(By.id("price")).sendKeys("29.50");driver.findElement(By.cssSelector("button[type=submit]")).click();assertTrue(driver.findElement(By.id("status")).getText().contains("Product added"));assertTrue(driver.findElement(By.id("products")).getText().contains("Selenium Sample Item"));}
}
