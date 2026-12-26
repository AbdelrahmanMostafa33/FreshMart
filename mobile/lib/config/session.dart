/// Keeps the selected sample user for local demo flows.
class Session {
  static int currentUserId = 1;
  static String currentRole = 'customer';

  static void loginAsCustomer() {
    currentUserId = 1;
    currentRole = 'customer';
  }

  static void loginAsVendor() {
    currentUserId = 2;
    currentRole = 'vendor';
  }

  static void loginAsAdmin() {
    currentUserId = 5;
    currentRole = 'admin';
  }

  static void loginAsDelivery() {
    currentUserId = 6;
    currentRole = 'delivery';
  }
}
