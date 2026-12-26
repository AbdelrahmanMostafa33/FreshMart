import '../models/user.dart';

class Session {
  static int currentUserId = 0;
  static String currentRole = '';
  static String currentName = '';
  static String currentEmail = '';

  static bool get isSignedIn => currentUserId > 0;

  static void signIn(User user) {
    currentUserId = user.id;
    currentRole = user.role.toLowerCase();
    currentName = user.name;
    currentEmail = user.email;
  }

  static void signOut() {
    currentUserId = 0;
    currentRole = '';
    currentName = '';
    currentEmail = '';
  }

  static String get homeRoute {
    switch (currentRole) {
      case 'vendor':
        return '/vendor/products';
      case 'admin':
        return '/admin/dashboard';
      case 'delivery':
        return '/delivery/dashboard';
      case 'customer':
      default:
        return '/home';
    }
  }
}
