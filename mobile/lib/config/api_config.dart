import 'package:flutter/foundation.dart';

class ApiConfig {
  static const String _configuredBaseUrl = String.fromEnvironment(
    'API_BASE_URL',
  );

  static String get baseUrl {
    if (_configuredBaseUrl.isNotEmpty) return _configuredBaseUrl;
    if (kIsWeb) return 'http://localhost:8000';
    if (defaultTargetPlatform == TargetPlatform.android) {
      return 'http://10.0.2.2:8000';
    }
    return 'http://127.0.0.1:8000';
  }

  // Products
  static String get products => '$baseUrl/products';
  static String productById(int id) => '$baseUrl/products/$id';
  static String get addProduct => '$baseUrl/products/add';
  static String updateProduct(int id) => '$baseUrl/products/$id';
  static String deleteProduct(int id) => '$baseUrl/products/$id';

  // Authentication
  static String get register => '$baseUrl/auth/register';
  static String get login => '$baseUrl/auth/login';

  // Cart
  static String getCart(int userId) => '$baseUrl/cart/$userId';
  static String get addToCart => '$baseUrl/cart/add';
  static String get updateCart => '$baseUrl/cart/update';
  static String removeCartItem(int itemId) => '$baseUrl/cart/remove/$itemId';

  // Orders
  static String get checkout => '$baseUrl/orders/checkout';
}
