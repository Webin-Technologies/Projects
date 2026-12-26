package com.webin.demo;
import static io.restassured.RestAssured.*;
import static org.hamcrest.Matchers.*;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
class ProductsApiTest {
 @BeforeAll static void setup(){baseURI=System.getProperty("baseUrl","http://127.0.0.1:3000");}
 @Test void healthIsOk(){when().get("/health").then().statusCode(200).body("status",equalTo("ok"));}
 @Test void listProducts(){when().get("/api/products").then().statusCode(200).body("size()",greaterThanOrEqualTo(3)).body("[0].name",not(blankOrNullString()));}
 @Test void createProduct(){given().contentType("application/json").body("{\"name\":\"API Demo Item\",\"price\":17.25}").when().post("/api/products").then().statusCode(201).body("name",equalTo("API Demo Item")).body("price",equalTo(17.25f));}
 @Test void rejectInvalidProduct(){given().contentType("application/json").body("{\"name\":\"X\",\"price\":0}").when().post("/api/products").then().statusCode(400).body("error",not(blankOrNullString()));}
 @Test void missingProductIs404(){when().get("/api/products/999999").then().statusCode(404);}
}
