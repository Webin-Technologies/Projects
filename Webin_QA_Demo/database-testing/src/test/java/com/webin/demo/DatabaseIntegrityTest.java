package com.webin.demo;
import org.junit.jupiter.api.*;
import java.sql.*;
import static org.junit.jupiter.api.Assertions.*;
class DatabaseIntegrityTest {
  static Connection connection;
  @BeforeAll static void connect() throws Exception {
    String url=System.getenv().getOrDefault("DB_URL","jdbc:postgresql://localhost:5432/webin_demo");
    String user=System.getenv().getOrDefault("DB_USER","postgres");
    String password=System.getenv().getOrDefault("DB_PASSWORD","");
    connection=DriverManager.getConnection(url,user,password);
  }
  @Test void canInsertAndReadProduct() throws Exception {
    long id;
    try(PreparedStatement ps=connection.prepareStatement("INSERT INTO products(name,price,stock) VALUES (?,?,?) RETURNING id")) {
      ps.setString(1,"JDBC automation product"); ps.setBigDecimal(2,new java.math.BigDecimal("19.95")); ps.setInt(3,2);
      try(ResultSet rs=ps.executeQuery()){ assertTrue(rs.next()); id=rs.getLong(1); }
    }
    try(PreparedStatement ps=connection.prepareStatement("SELECT name,price,stock FROM products WHERE id=?")) {
      ps.setLong(1,id); try(ResultSet rs=ps.executeQuery()){ assertTrue(rs.next()); assertEquals("JDBC automation product",rs.getString("name")); assertEquals(2,rs.getInt("stock")); }
    }
    try(PreparedStatement ps=connection.prepareStatement("DELETE FROM products WHERE id=?")){ ps.setLong(1,id); assertEquals(1,ps.executeUpdate()); }
  }
  @Test void negativeStockIsRejected() throws Exception {
    assertThrows(SQLException.class,()->{ try(PreparedStatement ps=connection.prepareStatement("INSERT INTO products(name,price,stock) VALUES (?,?,?)")){ ps.setString(1,"Invalid stock"); ps.setBigDecimal(2,new java.math.BigDecimal("10.00")); ps.setInt(3,-1); ps.executeUpdate(); } });
    connection.rollback();
  }
  @AfterAll static void close() throws Exception { if(connection!=null) connection.close(); }
}
