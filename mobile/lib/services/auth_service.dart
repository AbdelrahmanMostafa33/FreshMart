import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;

import '../config/api_config.dart';
import '../models/user.dart';

class AuthException implements Exception {
  const AuthException(this.message);

  final String message;

  @override
  String toString() => message;
}

class AuthService {
  static const _requestTimeout = Duration(seconds: 15);

  static Future<User> signIn({
    required String email,
    required String password,
  }) {
    return _send(ApiConfig.login, {
      'email': email.trim().toLowerCase(),
      'password': password,
    });
  }

  static Future<User> signUp({
    required String name,
    required String email,
    required String password,
    String? phone,
    String? address,
  }) {
    return _send(ApiConfig.register, {
      'name': name.trim(),
      'email': email.trim().toLowerCase(),
      'password': password,
      'phone': phone?.trim(),
      'address': address?.trim(),
    });
  }

  static Future<User> _send(String endpoint, Map<String, dynamic> body) async {
    final response = await http
        .post(
          Uri.parse(endpoint),
          headers: const {'Content-Type': 'application/json'},
          body: jsonEncode(body),
        )
        .timeout(_requestTimeout);

    final Object? decoded;
    try {
      decoded = jsonDecode(response.body);
    } on FormatException {
      throw const AuthException('The server returned an invalid response.');
    }

    if (response.statusCode < 200 || response.statusCode >= 300) {
      throw AuthException(_messageFrom(decoded, response.statusCode));
    }
    if (decoded is! Map<String, dynamic>) {
      throw const AuthException('The server returned an invalid response.');
    }

    return User.fromJson(decoded);
  }

  static String _messageFrom(Object? decoded, int statusCode) {
    if (decoded is Map<String, dynamic>) {
      final detail = decoded['detail'];
      if (detail is String && detail.isNotEmpty) return detail;
      if (detail is List) {
        final messages = detail
            .whereType<Map<String, dynamic>>()
            .map((item) => item['msg'])
            .whereType<String>()
            .toList();
        if (messages.isNotEmpty) return messages.join('\n');
      }
    }
    if (statusCode >= 500) {
      return 'Something went wrong. Please try again.';
    }
    return 'Unable to complete the request. Please check your details.';
  }
}
