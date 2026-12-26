package com.webin.demo;
import io.restassured.RestAssured;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.*;
class ProductsApiTest {
 @BeforeAll static void base(){ RestAssured.baseURI=System.getenv().getOrDefault("BASE_URL","http://127.0.0.1:3100"); }
 @Test void health(){ given().get("/health").then().statusCode(200).body("status",equalTo("UP")); }
 @Test void listProducts(){ given().get("/api/products").then().statusCode(200).body("size()",greaterThanOrEqualTo(3)); }
 @Test void getKnownProduct(){ given().get("/api/products/101").then().statusCode(200).body("name",equalTo("Demo Wireless Headphones")); }
 @Test void createProduct(){ given().contentType("application/json").body("{\"name\":\"API Test Product\",\"price\":99.5,\"stock\":3}").post("/api/products").then().statusCode(201).body("id",notNullValue()); }
 @Test void rejectInvalidPrice(){ given().contentType("application/json").body("{\"name\":\"Invalid\",\"price\":0,\"stock\":1}").post("/api/products").then().statusCode(400); }
 @Test void unknownProductReturns404(){ given().get("/api/products/999999").then().statusCode(404); }
}
